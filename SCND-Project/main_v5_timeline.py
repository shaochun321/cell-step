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

def run_v5_timeline_experiment():
    print("="*65)
    print(" SCND 工业级引擎 V5.0 - 四维时空连续体与栅格图实验")
    print("="*65)
    
    # 1. 初始化系统基石
    clock = SimulationClock(dt_phys=0.01)
    frames = ReferenceFrameManager()
    bulk = ViscoelasticVolume(radius=0.1, num_particles=1000, k_spring=250.0, c_damping=2.0)
    shells = ConcentricShells(radii=[0.04, 0.07, 0.10], points_per_shell=[200, 500, 800])
    projector = ProjectionLayer(influence_radius=0.03)
    
    # 2. 唤醒神经层
    layer_inner = LIFNeuronLayer(num_neurons=200)
    layer_middle = LIFNeuronLayer(num_neurons=500)
    layer_outer = LIFNeuronLayer(num_neurons=800)
    
    # 3. 计算极其严格的局部拓扑掩码 (柱状感受野)
    nodes_inner, nodes_middle, nodes_outer = shells.shell_nodes[0], shells.shell_nodes[1], shells.shell_nodes[2]
    
    dist_o2m = np.linalg.norm(nodes_outer[:, np.newaxis, :] - nodes_middle[np.newaxis, :, :], axis=-1)
    mask_outer_to_middle = dist_o2m < 0.045
    
    dist_m2i = np.linalg.norm(nodes_middle[:, np.newaxis, :] - nodes_inner[np.newaxis, :, :], axis=-1)
    mask_middle_to_inner = dist_m2i < 0.045
    
    # 4. 初始化 STDP 突触 (带拓扑约束)
    syn_o2m = STDPSynapses(800, 500, w_init=0.2, connection_mask=mask_outer_to_middle)
    syn_m2i = STDPSynapses(500, 200, w_init=0.2, connection_mask=mask_middle_to_inner)
    
    # ==========================================
    # 📊 科研级数据记录器 (Data Loggers)
    # ==========================================
    # 用于绘制 Raster Plot 的列表：记录 (时间 t, 放电神经元 ID)
    spike_t_outer, spike_id_outer = [], []
    spike_t_middle, spike_id_middle = [], []
    
    # 用于绘制学习曲线的列表
    weight_history_mean = []
    
    # 记录物理输入序列
    input_history_accel_x = []
    input_history_omega_z = []
    time_axis = []

    print("\n[时间轴剧本] 开始执行 2.5 秒时空连续序列...")
    
    # 模拟 250 个物理步 (2.5 秒)
    total_steps = 250
    for step in range(total_steps):
        t = step * clock.dt
        
        # --- 🎬 四维时空剧本 (Timeline Choreography) ---
        if t < 0.5:
            # 阶段 1：猛烈向 X 轴冲刺 (线性受压)
            a_world, omega_body = [20.0, 0.0, 0.0], [0.0, 0.0, 0.0]
        elif t < 1.0:
            # 阶段 2：静止/惯性滑行 (弹性回撤，神经电位泄漏回落)
            a_world, omega_body = [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
        elif t < 2.0:
            # 阶段 3：Z 轴极速狂飙自转 (离心力拓扑展开)
            a_world, omega_body = [0.0, 0.0, 0.0], [0.0, 0.0, 30.0]
        else:
            # 阶段 4：彻底死寂
            a_world, omega_body = [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
            
        # 记录环境数据
        time_axis.append(t)
        input_history_accel_x.append(a_world[0])
        input_history_omega_z.append(omega_body[2])
        
        # --- ⚙️ 物理与神经演化 ---
        clock.tick()
        f_body = frames.get_specific_force_body(a_world)
        bulk.step(clock.dt, f_body, omega_body, [0,0,0])
        
        bulk_strain = bulk.get_displacement_field()
        shell_inputs = projector.project_strain_to_shells(shells.shell_nodes, bulk.positions, bulk_strain)
        I_mech_inner = shell_inputs[0] * 800.0
        I_mech_middle = shell_inputs[1] * 800.0
        I_mech_outer = shell_inputs[2] * 800.0
        
        # 神经积分与点火
        spikes_outer, _ = layer_outer.step(I_mech_outer, clock.dt)
        I_syn_o2m = np.dot(spikes_outer.astype(float), syn_o2m.W) * 50.0
        
        spikes_middle, _ = layer_middle.step(I_mech_middle + I_syn_o2m, clock.dt)
        I_syn_m2i = np.dot(spikes_middle.astype(float), syn_m2i.W) * 50.0
        
        spikes_inner, _ = layer_inner.step(I_mech_inner + I_syn_m2i, clock.dt)
        
        # STDP 突触可塑性更新
        syn_o2m.step(spikes_outer, spikes_middle, clock.dt)
        syn_m2i.step(spikes_middle, spikes_inner, clock.dt)
        
        # --- 📡 记录瞬时神经脉冲 (Spike Raster Collection) ---
        # 找出本帧放电的神经元 ID，并记录它们的时间戳
        fired_outer_ids = np.where(spikes_outer)[0]
        spike_t_outer.extend([t] * len(fired_outer_ids))
        spike_id_outer.extend(fired_outer_ids)
        
        fired_middle_ids = np.where(spikes_middle)[0]
        spike_t_middle.extend([t] * len(fired_middle_ids))
        spike_id_middle.extend(fired_middle_ids)
        
        # 记录只有在掩码连接处 (有效突触) 的平均权重
        valid_weights = syn_o2m.W[syn_o2m.mask]
        weight_history_mean.append(np.mean(valid_weights))
        
        if step % 50 == 0:
            print(f"[Timeline] t={t:.2f}s | 动作输入: a_x={a_world[0]}, w_z={omega_body[2]} | 突触均值: {weight_history_mean[-1]:.3f}")

    print("\n[系统结算] 时序实验完成。正在生成铁证图表！")

    # ==========================================
    # 📈 科研级可视化面版 (打脸专用)
    # ==========================================
    fig, (ax1, ax2, ax3, ax4) = plt.subplots(4, 1, figsize=(12, 12), sharex=True, 
                                             gridspec_kw={'height_ratios': [1, 2, 2, 1.5]})
    
    # 图 1：四维时空剧本 (外部物理输入)
    ax1.plot(time_axis, input_history_accel_x, 'r-', label="Linear Accel X (m/s^2)", linewidth=2)
    ax1.plot(time_axis, input_history_omega_z, 'b--', label="Angular Vel Z (rad/s)", linewidth=2)
    ax1.set_ylabel("Physical Input")
    ax1.set_title("1. Environment Stimuli Choreography")
    ax1.legend(loc="upper right")
    ax1.grid(True, alpha=0.3)
    
    # 图 2：外壳神经脉冲栅格图 (Primary Receptors)
    ax2.scatter(spike_t_outer, spike_id_outer, s=1, c='black', alpha=0.5)
    ax2.set_ylabel("Outer Neuron ID (0-799)")
    ax2.set_title("2. Outer Shell Spike Raster Plot (Direct Mechanoreception)")
    ax2.grid(True, alpha=0.3)
    
    # 图 3：中壳神经脉冲栅格图 (Feature Extractors)
    ax3.scatter(spike_t_middle, spike_id_middle, s=1, c='blue', alpha=0.5)
    ax3.set_ylabel("Middle Neuron ID (0-499)")
    ax3.set_title("3. Middle Shell Spike Raster Plot (Synaptic Driven)")
    ax3.grid(True, alpha=0.3)
    
    # 图 4：突触权重演化曲线 (证明 STDP 正在进行结构重塑！)
    ax4.plot(time_axis, weight_history_mean, 'g-', linewidth=2)
    ax4.set_xlabel("Simulation Time (Seconds)")
    ax4.set_ylabel("Mean Synaptic Weight")
    ax4.set_title("4. STDP Plasticity: Average Valid Weight Evolution (Learning Curve)")
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_v5_timeline_experiment()