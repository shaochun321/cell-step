import sys
import os
import numpy as np
import matplotlib.pyplot as plt

# 绝对路径注入
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
if src_dir not in sys.path:
    sys.path.append(src_dir)

from scnd_sphere.core.clock import SimulationClock
from scnd_sphere.core.frames import ReferenceFrameManager
from scnd_sphere.bulk.mesh import ViscoelasticVolume
from scnd_sphere.shells.shell_geometry import ConcentricShells
from scnd_sphere.fields.project import ProjectionLayer
from scnd_sphere.neural.lif import LIFNeuronLayer
from scnd_sphere.neural.plasticity import STDPSynapses # <--- 【新增引入】

def run_v3_learning_simulation():
    print("="*60)
    print(" SCND 工业级引擎 V3.0 - STDP 突触创世纪")
    print("="*60)
    
    # 1. 物理时空与几何观测网
    clock = SimulationClock(dt_phys=0.01)
    frames = ReferenceFrameManager()
    bulk = ViscoelasticVolume(radius=0.1, num_particles=1000, k_spring=500.0)
    shells = ConcentricShells(radii=[0.04, 0.07, 0.10], points_per_shell=[200, 500, 800])
    projector = ProjectionLayer(influence_radius=0.03)
    
    # 注意：shells_nodes 的顺序是按 radii 从小到大排的：
    # [0] 是内壳 (200), [1] 是中壳 (500), [2] 是外壳 (800)
    
    # 2. 实例化三个独立的 LIF 神经层
    layer_inner = LIFNeuronLayer(num_neurons=200)
    layer_middle = LIFNeuronLayer(num_neurons=500)
    layer_outer = LIFNeuronLayer(num_neurons=800)
    
    # 3. 实例化 STDP 突触连接 (前馈：外 -> 中 -> 内)
    print("\n[突触生发] 正在连接 800x500 外至中突触，与 500x200 中至内突触...")
    syn_outer_to_middle = STDPSynapses(num_pre=800, num_post=500, w_init=0.2)
    syn_middle_to_inner = STDPSynapses(num_pre=500, num_post=200, w_init=0.2)
    
    # 记录数据用于可视化
    spike_counts_outer = np.zeros(800)
    spike_counts_middle = np.zeros(500)
    spike_counts_inner = np.zeros(200)
    
    # --- 实验开始：持续的旋转离心力刺激 ---
    print("\n[环境控制] 遭遇持续 Z 轴角速度 (30.0 rad/s)... 神经网络开始在线学习！")
    a_world = [0.0, 0.0, 0.0]  
    omega_body = [0.0, 0.0, 30.0] 
    alpha_body = [0.0, 0.0, 0.0]  
    
    # 我们跑 150 帧，给突触足够的时间去改变权重！
    for step in range(150):
        clock.tick()
        
        # 物理层形变计算
        f_body = frames.get_specific_force_body(a_world)
        bulk.step(dt=clock.dt, specific_force_body=f_body, omega_body=omega_body, alpha_body=alpha_body)
        
        # 投影形变到三层球面
        bulk_strain = bulk.get_displacement_field()
        shell_inputs = projector.project_strain_to_shells(
            shell_nodes_list=shells.shell_nodes, 
            bulk_positions=bulk.positions, 
            bulk_strain=bulk_strain
        )
        
        # 提取各层的纯物理感受电流 (放大约 150 倍)
        I_mech_inner = shell_inputs[0] * 150.0
        I_mech_middle = shell_inputs[1] * 150.0
        I_mech_outer = shell_inputs[2] * 150.0
        
        # --- 核心因果链：层级计算与 STDP 学习 ---
        
        # A. 外壳 (Primary Sensor)：直接感受环境，不接收突触
        spikes_outer, _ = layer_outer.step(I_in=I_mech_outer, dt_sec=clock.dt)
        spike_counts_outer += spikes_outer
        
        # B. 外壳 -> 中壳的突触电流计算
        # 电流 = 突触前脉冲 * 权重矩阵 (乘以放大系数 50.0 使其能有效触发动作电位)
        I_syn_o2m = np.dot(spikes_outer.astype(float), syn_outer_to_middle.W) * 50.0
        
        # C. 中壳 (Feature Extractor)：感受环境 + 外壳传来的突触信号
        spikes_middle, _ = layer_middle.step(I_in=(I_mech_middle + I_syn_o2m), dt_sec=clock.dt)
        spike_counts_middle += spikes_middle
        
        # D. STDP 在线学习！更新 外->中 权重
        syn_outer_to_middle.step(pre_spikes=spikes_outer, post_spikes=spikes_middle, dt_sec=clock.dt)
        
        # E. 中壳 -> 内壳的突触电流计算
        I_syn_m2i = np.dot(spikes_middle.astype(float), syn_middle_to_inner.W) * 50.0
        
        # F. 内壳 (Abstract Concept)：感受环境 + 中壳传来的突触信号
        spikes_inner, _ = layer_inner.step(I_in=(I_mech_inner + I_syn_m2i), dt_sec=clock.dt)
        spike_counts_inner += spikes_inner
        
        # G. STDP 在线学习！更新 中->内 权重
        syn_middle_to_inner.step(pre_spikes=spikes_middle, post_spikes=spikes_inner, dt_sec=clock.dt)
        
        if step % 30 == 0:
            print(f"[{clock.t_sim:.2f}s] 外壳激活率: {np.mean(spikes_outer)*100:.1f}% | 中壳权重均值: {np.mean(syn_outer_to_middle.W):.3f}")

    print("\n[学习结算] 离心力试炼结束。准备渲染突触权重矩阵！")

    # --- 数据可视化：见证学习的痕迹 ---
    fig = plt.figure(figsize=(15, 5))
    
    # 1. 物理肉体形变
    ax1 = fig.add_subplot(131, projection='3d')
    scatter1 = ax1.scatter(bulk.positions[:,0], bulk.positions[:,1], bulk.positions[:,2], 
                           c=bulk_strain, cmap='hot', s=10, alpha=0.8)
    ax1.set_title("1. Physical Bulk (Deformation)")
    ax1.set_xlim([-0.1, 0.1]); ax1.set_ylim([-0.1, 0.1]); ax1.set_zlim([-0.1, 0.1])
    ax1.set_box_aspect([1,1,1])
    
    # 2. 神经放电总览 (三层放电叠加)
    ax2 = fig.add_subplot(132, projection='3d')
    all_nodes = np.vstack(shells.shell_nodes)
    all_spikes = np.concatenate([spike_counts_inner, spike_counts_middle, spike_counts_outer])
    scatter2 = ax2.scatter(all_nodes[:,0], all_nodes[:,1], all_nodes[:,2], 
                           c=all_spikes, cmap='plasma', s=15, alpha=0.7)
    ax2.set_title("2. Neural Spikes (All Shells)")
    ax2.set_xlim([-0.1, 0.1]); ax2.set_ylim([-0.1, 0.1]); ax2.set_zlim([-0.1, 0.1])
    ax2.set_box_aspect([1,1,1])
    
    # 3. 终极奥义：STDP 学习后的权重矩阵热力图
    ax3 = fig.add_subplot(133)
    # 画出 外壳(800) -> 中壳(500) 的权重矩阵 W
    cax = ax3.imshow(syn_outer_to_middle.W, cmap='viridis', aspect='auto', origin='lower')
    ax3.set_title("3. Learned Synaptic Weights\n(Outer -> Middle Layer)")
    ax3.set_xlabel("Middle Neurons (Post)")
    ax3.set_ylabel("Outer Neurons (Pre)")
    fig.colorbar(cax, ax=ax3, label="Synaptic Weight Strength")
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_v3_learning_simulation()