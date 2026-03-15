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
from scnd_sphere.neural.lif import LIFNeuronLayer # <--- 【新增引入】

def run_v2_simulation():
    print("="*50)
    print(" SCND 工业级引擎 V2.0 - 神经唤醒测试")
    print("="*50)
    
    # 1. 物理时空与肉体
    clock = SimulationClock(dt_phys=0.01)
    frames = ReferenceFrameManager()
    bulk = ViscoelasticVolume(radius=0.1, num_particles=1000, k_spring=500.0)
    
    # 2. 几何观测网
    shells = ConcentricShells(radii=[0.04, 0.07, 0.10], points_per_shell=[200, 500, 800])
    projector = ProjectionLayer(influence_radius=0.03)
    
    # 3. 唤醒神经层！(统计所有层加起来的总节点数)
    total_neurons = sum(shells.points_per_shell)
    brain = LIFNeuronLayer(num_neurons=total_neurons)
    
    # 记录用于渲染的数据：每个神经元在实验中总共放电了多少次
    spike_counts = np.zeros(total_neurons)
    
    # --- 实验开始：离心力撕裂测试 ---
    print("\n[实验控制] 正在施加极端 Z 轴角速度 (30.0 rad/s)...")
    a_world = [0.0, 0.0, 0.0]  
    omega_body = [0.0, 0.0, 30.0] 
    alpha_body = [0.0, 0.0, 0.0]  
    
    for _ in range(80):
        clock.tick()
        f_body = frames.get_specific_force_body(a_world)
        bulk.step(dt=clock.dt, specific_force_body=f_body, omega_body=omega_body, alpha_body=alpha_body)
        
        # --- 力电转导核心链条 ---
        # A. 物理层 -> 几何层 (投影形变)
        bulk_strain = bulk.get_displacement_field()
        shell_inputs = projector.project_strain_to_shells(
            shell_nodes_list=shells.shell_nodes, 
            bulk_positions=bulk.positions, 
            bulk_strain=bulk_strain
        )
        
        # B. 将三层输入拼接成一个扁平的一维张量 (1500,)
        # 这是为了喂给解耦的 LIF 神经网络矩阵
        flat_strain = np.concatenate(shell_inputs)
        
        # C. 几何层 -> 神经层 (力电转导，beta 放大倍数设为 200.0)
        I_mech = flat_strain * 200.0 
        
        # D. 神经元膜电位积分与点火
        spikes, _ = brain.step(I_in=I_mech, dt_sec=clock.dt)
        
        # 累加放电次数
        spike_counts += spikes

    print(clock.status())
    print("\n[神经观测] 神经矩阵点火完成！准备渲染 V2.0 脉冲热力图。")

    # --- 全息可视化 ---
    fig = plt.figure(figsize=(14, 7))
    
    # 左图：混沌的肉体 (Bulk)
    ax1 = fig.add_subplot(121, projection='3d')
    scatter1 = ax1.scatter(bulk.positions[:,0], bulk.positions[:,1], bulk.positions[:,2], 
                           c=bulk_strain, cmap='hot', s=15, edgecolors='k', linewidths=0.2)
    ax1.set_title("Bulk Layer (Physical Deformation)", fontsize=14)
    ax1.set_xlim([-0.1, 0.1]); ax1.set_ylim([-0.1, 0.1]); ax1.set_zlim([-0.1, 0.1])
    ax1.set_box_aspect([1,1,1])
    
    # 右图：神经放电热力图 (Spike Counts on Shells)
    ax2 = fig.add_subplot(122, projection='3d')
    all_shell_nodes = np.vstack(shells.shell_nodes)
    
    # 颜色根据真实的神经 Spike 次数来映射，不再是抽象的输入！
    scatter2 = ax2.scatter(all_shell_nodes[:,0], all_shell_nodes[:,1], all_shell_nodes[:,2], 
                           c=spike_counts, cmap='plasma', s=20, alpha=0.8)
    ax2.set_title("Neural Firing Landscape (Total Spikes)", fontsize=14)
    ax2.set_xlim([-0.1, 0.1]); ax2.set_ylim([-0.1, 0.1]); ax2.set_zlim([-0.1, 0.1])
    ax2.set_box_aspect([1,1,1])
    fig.colorbar(scatter2, ax=ax2, fraction=0.046, pad=0.04, label="Spike Count")
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_v2_simulation()