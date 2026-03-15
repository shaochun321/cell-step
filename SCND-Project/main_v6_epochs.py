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
from scnd_sphere.neural.plasticity import STDPSynapses

def run_v6_epoch_training():
    print("="*70)
    print(" SCND 工业级引擎 V6.0 - 终极大一统：中庸之道与多轮回训练 (Epochs)")
    print("="*70)
    
    # 1. 初始化系统基石 (金发姑娘参数区：k=350, c=4.0)
    clock = SimulationClock(dt_phys=0.01)
    frames = ReferenceFrameManager()
    bulk = ViscoelasticVolume(radius=0.1, num_particles=1000, k_spring=350.0, c_damping=4.0)
    shells = ConcentricShells(radii=[0.04, 0.07, 0.10], points_per_shell=[200, 500, 800])
    projector = ProjectionLayer(influence_radius=0.03)
    
    # 2. 唤醒神经层
    layer_inner = LIFNeuronLayer(num_neurons=200)
    layer_middle = LIFNeuronLayer(num_neurons=500)
    layer_outer = LIFNeuronLayer(num_neurons=800)
    
    # 3. 计算局部拓扑掩码
    nodes_inner, nodes_middle, nodes_outer = shells.shell_nodes[0], shells.shell_nodes[1], shells.shell_nodes[2]
    
    mask_outer_to_middle = np.linalg.norm(nodes_outer[:, np.newaxis, :] - nodes_middle[np.newaxis, :, :], axis=-1) < 0.045
    mask_middle_to_inner = np.linalg.norm(nodes_middle[:, np.newaxis, :] - nodes_inner[np.newaxis, :, :], axis=-1) < 0.045
    
    # 4. 初始化 STDP 突触
    syn_o2m = STDPSynapses(800, 500, w_init=0.2, connection_mask=mask_outer_to_middle)
    syn_m2i = STDPSynapses(500, 200, w_init=0.2, connection_mask=mask_middle_to_inner)
    
    # ==========================================
    # 📊 数据记录器
    # ==========================================
    global_time = []
    weight_history_mean = []
    
    # 只记录最后一轮 (Last Epoch) 的栅格图，看看系统成熟后的反应
    last_epoch_spike_t_outer, last_epoch_spike_id_outer = [], []
    last_epoch_spike_t_middle, last_epoch_spike_id_middle = [], []

    num_epochs = 5
    steps_per_epoch = 250 # 2.5秒
    
    print(f"\n[轮回引擎] 开始执行 {num_epochs} 轮时空连续剧本...")
    
    for epoch in range(num_epochs):
        print(f" -> 正在经历第 {epoch+1}/{num_epochs} 轮轮回...")
        
        # 清空当前轮次的栅格记录
        current_spike_t_outer, current_spike_id_outer = [], []
        current_spike_t_middle, current_spike_id_middle = [], []
        
        for step in range(steps_per_epoch):
            t_epoch = step * clock.dt            # 轮回内的时间 (0~2.5s)
            t_global = clock.get_sim_time()      # 宇宙总时间
            
            # --- 🎬 剧本驱动 ---
            if t_epoch < 0.5:
                # 适中的平移加速度 (15.0)
                a_world, omega_body = [15.0, 0.0, 0.0], [0.0, 0.0, 0.0]
            elif t_epoch < 1.0:
                a_world, omega_body = [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
            elif t_epoch < 2.0:
                # 适中的旋转
                a_world, omega_body = [0.0, 0.0, 0.0], [0.0, 0.0, 30.0]
            else:
                a_world, omega_body = [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
                
            # --- ⚙️ 物理与神经演化 ---
            clock.tick()
            f_body = frames.get_specific_force_body(a_world)
            bulk.step(clock.dt, f_body, omega_body, [0,0,0])
            
            bulk_strain = bulk.get_displacement_field()
            shell_inputs = projector.project_strain_to_shells(shells.shell_nodes, bulk.positions, bulk_strain)
            
            # 【金发姑娘参数】：适中的痛觉放大器 350.0
            I_mech_inner, I_mech_middle, I_mech_outer = shell_inputs[0]*350., shell_inputs[1]*350., shell_inputs[2]*350.
            
            spikes_outer, _ = layer_outer.step(I_mech_outer, clock.dt)
            I_syn_o2m = np.dot(spikes_outer.astype(float), syn_o2m.W) * 50.0
            
            spikes_middle, _ = layer_middle.step(I_mech_middle + I_syn_o2m, clock.dt)
            I_syn_m2i = np.dot(spikes_middle.astype(float), syn_m2i.W) * 50.0
            
            spikes_inner, _ = layer_inner.step(I_mech_inner + I_syn_m2i, clock.dt)
            
            syn_o2m.step(spikes_outer, spikes_middle, clock.dt)
            syn_m2i.step(spikes_middle, spikes_inner, clock.dt)
            
            # 记录数据
            fired_outer_ids = np.where(spikes_outer)[0]
            current_spike_t_outer.extend([t_epoch] * len(fired_outer_ids))
            current_spike_id_outer.extend(fired_outer_ids)
            
            fired_middle_ids = np.where(spikes_middle)[0]
            current_spike_t_middle.extend([t_epoch] * len(fired_middle_ids))
            current_spike_id_middle.extend(fired_middle_ids)
            
            global_time.append(t_global)
            weight_history_mean.append(np.mean(syn_o2m.W[syn_o2m.mask]))
            
        # 如果是最后一轮，保存栅格图数据供绘图
        if epoch == num_epochs - 1:
            last_epoch_spike_t_outer = current_spike_t_outer
            last_epoch_spike_id_outer = current_spike_id_outer
            last_epoch_spike_t_middle = current_spike_t_middle
            last_epoch_spike_id_middle = current_spike_id_middle

    print("\n[系统结算] 万世轮回结束！准备渲染最终科研报告！")

    # ==========================================
    # 📈 科研级可视化面版 
    # ==========================================
    fig = plt.figure(figsize=(16, 10))
    
    # 1. 跨越 5 个 Epochs 的全局学习曲线
    ax1 = plt.subplot2grid((2, 2), (0, 0), colspan=2)
    ax1.plot(global_time, weight_history_mean, 'g-', linewidth=2)
    # 画出 Epoch 分隔线
    for i in range(1, num_epochs):
        ax1.axvline(x=i*2.5, color='gray', linestyle='--', alpha=0.5)
    ax1.set_xlabel("Global Simulation Time (Seconds)")
    ax1.set_ylabel("Mean Synaptic Weight")
    ax1.set_title(f"1. Continuous STDP Learning Curve across {num_epochs} Epochs")
    ax1.grid(True, alpha=0.3)
    
    # 2. 最后一轮的栅格图 (外层)
    ax2 = plt.subplot2grid((2, 2), (1, 0))
    ax2.scatter(last_epoch_spike_t_outer, last_epoch_spike_id_outer, s=2, c='black', alpha=0.5)
    ax2.set_xlabel("Time in Last Epoch (Seconds)")
    ax2.set_ylabel("Outer Neuron ID")
    ax2.set_title("2. Outer Shell Spikes (Final Epoch)")
    ax2.grid(True, alpha=0.3)
    ax2.set_xlim([0, 2.5])
    
    # 3. 终于长成形的突触权重矩阵
    ax3 = plt.subplot2grid((2, 2), (1, 1))
    cax = ax3.imshow(syn_o2m.W, cmap='viridis', aspect='auto', origin='lower')
    ax3.set_title("3. Final Learned Synaptic Weights (Outer -> Middle)")
    ax3.set_xlabel("Middle Neurons")
    ax3.set_ylabel("Outer Neurons")
    fig.colorbar(cax, ax=ax3, label="Weight Strength")
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_v6_epoch_training()