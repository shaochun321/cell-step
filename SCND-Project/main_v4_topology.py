import sys
import os
import numpy as np
import matplotlib.pyplot as plt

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
from scnd_sphere.neural.plasticity import STDPSynapses

def run_v4_topology_simulation():
    print("="*60)
    print(" SCND 工业级引擎 V4.0 - 柱状感受野与局部网络")
    print("="*60)
    
    clock = SimulationClock(dt_phys=0.01)
    frames = ReferenceFrameManager()
    bulk = ViscoelasticVolume(radius=0.1, num_particles=1000, k_spring=500.0)
    shells = ConcentricShells(radii=[0.04, 0.07, 0.10], points_per_shell=[200, 500, 800])
    projector = ProjectionLayer(influence_radius=0.03)
    
    layer_inner = LIFNeuronLayer(num_neurons=200)
    layer_middle = LIFNeuronLayer(num_neurons=500)
    layer_outer = LIFNeuronLayer(num_neurons=800)
    
    # --- 【神迹降临：计算空间距离掩码】 ---
    print("\n[几何约束] 正在计算层间距离矩阵，剪切冗余突触...")
    # nodes 索引: 0=内(200), 1=中(500), 2=外(800)
    nodes_inner, nodes_middle, nodes_outer = shells.shell_nodes[0], shells.shell_nodes[1], shells.shell_nodes[2]
    
    # 1. 计算 外层(800) 到 中层(500) 的距离掩码 (距离 < 0.045m 才算连接)
    diff_o2m = nodes_outer[:, np.newaxis, :] - nodes_middle[np.newaxis, :, :]
    dist_o2m = np.linalg.norm(diff_o2m, axis=-1)
    mask_outer_to_middle = dist_o2m < 0.045
    
    # 2. 计算 中层(500) 到 内层(200) 的距离掩码 (距离 < 0.045m 才算连接)
    diff_m2i = nodes_middle[:, np.newaxis, :] - nodes_inner[np.newaxis, :, :]
    dist_m2i = np.linalg.norm(diff_m2i, axis=-1)
    mask_middle_to_inner = dist_m2i < 0.045
    
    print(f" -> 外到中突触保留率: {np.mean(mask_outer_to_middle)*100:.1f}%")
    print(f" -> 中到内突触保留率: {np.mean(mask_middle_to_inner)*100:.1f}%")
    
    # 将掩码传入突触引擎
    syn_outer_to_middle = STDPSynapses(800, 500, w_init=0.2, connection_mask=mask_outer_to_middle)
    syn_middle_to_inner = STDPSynapses(500, 200, w_init=0.2, connection_mask=mask_middle_to_inner)
    
    spike_counts_outer = np.zeros(800)
    spike_counts_middle = np.zeros(500)
    
    print("\n[环境控制] 遭遇持续 Z 轴角速度 (30.0 rad/s)... 神经网络开始局部在线学习！")
    a_world, omega_body, alpha_body = [0.0, 0.0, 0.0], [0.0, 0.0, 30.0], [0.0, 0.0, 0.0]
    
    for step in range(150):
        clock.tick()
        f_body = frames.get_specific_force_body(a_world)
        bulk.step(clock.dt, f_body, omega_body, alpha_body)
        
        bulk_strain = bulk.get_displacement_field()
        shell_inputs = projector.project_strain_to_shells(shells.shell_nodes, bulk.positions, bulk_strain)
        
        I_mech_inner, I_mech_middle, I_mech_outer = shell_inputs[0]*150., shell_inputs[1]*150., shell_inputs[2]*150.
        
        spikes_outer, _ = layer_outer.step(I_mech_outer, clock.dt)
        spike_counts_outer += spikes_outer
        
        I_syn_o2m = np.dot(spikes_outer.astype(float), syn_outer_to_middle.W) * 50.0
        spikes_middle, _ = layer_middle.step(I_mech_middle + I_syn_o2m, clock.dt)
        spike_counts_middle += spikes_middle
        
        syn_outer_to_middle.step(spikes_outer, spikes_middle, clock.dt)
        
        I_syn_m2i = np.dot(spikes_middle.astype(float), syn_middle_to_inner.W) * 50.0
        spikes_inner, _ = layer_inner.step(I_mech_inner + I_syn_m2i, clock.dt)
        
        syn_middle_to_inner.step(spikes_middle, spikes_inner, clock.dt)

    # --- 数据可视化：见证极其锋利的局部连接 ---
    fig = plt.figure(figsize=(12, 6))
    
    # 左图：外壳 -> 中壳的距离约束掩码 (黑色是断开的，白色是连接的)
    ax1 = fig.add_subplot(121)
    ax1.imshow(mask_outer_to_middle, cmap='gray', aspect='auto', origin='lower')
    ax1.set_title("1. Topological Mask (Local Receptive Fields)")
    ax1.set_xlabel("Middle Neurons")
    ax1.set_ylabel("Outer Neurons")
    
    # 右图：STDP 学习后的权重矩阵 (注意它现在只在掩码允许的地方生长)
    ax2 = fig.add_subplot(122)
    cax = ax2.imshow(syn_outer_to_middle.W, cmap='viridis', aspect='auto', origin='lower')
    ax2.set_title("2. Learned Synaptic Weights (V4.0 Constrained)")
    ax2.set_xlabel("Middle Neurons")
    ax2.set_ylabel("Outer Neurons")
    fig.colorbar(cax, ax=ax2, label="Synaptic Weight Strength")
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_v4_topology_simulation()