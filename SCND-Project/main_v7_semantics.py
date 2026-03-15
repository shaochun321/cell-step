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

def run_v7_semantics_readout():
    print("="*75)
    print(" SCND 工业级引擎 V7.0 - 终极跨越：从几何模态到语义符号 (Readout)")
    print("="*75)
    
    # 1. 初始化底层躯体与时空法则
    clock = SimulationClock(dt_phys=0.01)
    frames = ReferenceFrameManager()
    bulk = ViscoelasticVolume(radius=0.1, num_particles=1000, k_spring=350.0, c_damping=4.0)
    shells = ConcentricShells(radii=[0.04, 0.07, 0.10], points_per_shell=[200, 500, 800])
    projector = ProjectionLayer(influence_radius=0.03)
    
    # 2. 唤醒感受神经层
    layer_middle = LIFNeuronLayer(num_neurons=500)
    layer_outer = LIFNeuronLayer(num_neurons=800)
    
    # 3. 【V7 核心】：在最顶端建立“符号层 (Symbol Layer)”
    # 只有 2 个神经元。0号代表"平移"，1号代表"旋转"
    layer_symbol = LIFNeuronLayer(num_neurons=2)
    
    # 4. 建立突触连接
    nodes_middle, nodes_outer = shells.shell_nodes[1], shells.shell_nodes[2]
    mask_outer_to_middle = np.linalg.norm(nodes_outer[:, np.newaxis, :] - nodes_middle[np.newaxis, :, :], axis=-1) < 0.045
    
    # 外层 -> 中层 (带局部解剖学约束)
    syn_o2m = STDPSynapses(800, 500, w_init=0.2, connection_mask=mask_outer_to_middle)
    # 中层 -> 符号层 (全连接，让符号层俯瞰整个中层的几何模态)
    syn_m2s = STDPSynapses(num_pre=500, num_post=2, w_init=0.05) 
    
    num_train_epochs = 3 # 训练期：上帝手把手教 3 次
    num_test_epochs = 1  # 测试期：撤走教鞭，独立考核 1 次
    steps_per_epoch = 250
    
    print(f"\n[语义课堂] 开始执行 {num_train_epochs} 轮监督学习，随后进行 {num_test_epochs} 轮独立考核...")
    
    # 记录最后一次大考的数据
    test_spike_t_symbol, test_spike_id_symbol = [], []
    
    for epoch in range(num_train_epochs + num_test_epochs):
        is_training = epoch < num_train_epochs
        phase_name = "【训练期/上帝教导】" if is_training else "【考核期/独立涌现】"
        print(f" -> 第 {epoch+1} 轮 {phase_name} 正在进行...")
        
        for step in range(steps_per_epoch):
            t_epoch = step * clock.dt
            
            # --- 🎬 四维物理剧本 ---
            is_translating, is_rotating = False, False
            if t_epoch < 0.5:
                a_world, omega_body = [15.0, 0.0, 0.0], [0.0, 0.0, 0.0]
                is_translating = True
            elif t_epoch < 1.0:
                a_world, omega_body = [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
            elif t_epoch < 2.0:
                a_world, omega_body = [0.0, 0.0, 0.0], [0.0, 0.0, 30.0]
                is_rotating = True
            else:
                a_world, omega_body = [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]
                
            # --- ⚙️ 躯体物理形变 ---
            clock.tick()
            f_body = frames.get_specific_force_body(a_world)
            bulk.step(clock.dt, f_body, omega_body, [0,0,0])
            bulk_strain = bulk.get_displacement_field()
            shell_inputs = projector.project_strain_to_shells(shells.shell_nodes, bulk.positions, bulk_strain)
            
            # --- 🧠 神经前馈计算 ---
            I_mech_middle, I_mech_outer = shell_inputs[1]*350., shell_inputs[2]*350.
            
            # 1. 外层感受
            spikes_outer, _ = layer_outer.step(I_mech_outer, clock.dt)
            I_syn_o2m = np.dot(spikes_outer.astype(float), syn_o2m.W) * 50.0
            
            # 2. 中层特征提取
            spikes_middle, _ = layer_middle.step(I_mech_middle + I_syn_o2m, clock.dt)
            I_syn_m2s = np.dot(spikes_middle.astype(float), syn_m2s.W) * 100.0 # 中层传给符号层的电流
            
            # 3. 符号层 (语义解码)
            I_teacher = np.zeros(2)
            if is_training:
                # 【上帝之手 (Teacher Forcing)】：如果在训练期，强行注入电流逼迫对应符号神经元放电
                if is_translating: I_teacher[0] = 500.0
                if is_rotating: I_teacher[1] = 500.0
            
            # 符号层接收：下层传来的突触电流 + 上帝注入的教鞭电流
            spikes_symbol, _ = layer_symbol.step(I_syn_m2s + I_teacher, clock.dt)
            
            # --- 🧬 STDP 学习演化 ---
            syn_o2m.step(spikes_outer, spikes_middle, clock.dt)
            # 关键：中层到符号层的突触，会在上帝之手的逼迫下，自动把对应模态绑定到特定符号上！
            if is_training: 
                syn_m2s.step(spikes_middle, spikes_symbol, clock.dt)
            
            # --- 📊 记录考核期的数据 ---
            if not is_training:
                fired_symbol_ids = np.where(spikes_symbol)[0]
                test_spike_t_symbol.extend([t_epoch] * len(fired_symbol_ids))
                test_spike_id_symbol.extend(fired_symbol_ids)

    print("\n[神迹宣告] 考核结束！这颗大脑是否学会了人类的概念？请看报告！")

    # ==========================================
    # 📈 终极图灵测试报告
    # ==========================================
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
    
    # 1. 物理剧本
    time_axis = np.linspace(0, 2.5, steps_per_epoch)
    ax1.axvspan(0, 0.5, color='red', alpha=0.1, label='Translating (Accel X)')
    ax1.axvspan(1.0, 2.0, color='blue', alpha=0.1, label='Rotating (Omega Z)')
    ax1.set_title("1. Physical Environment Timeline (Test Epoch)")
    ax1.legend(loc="upper right")
    
    # 2. 中层几何特征 (作为对照，证明底层依然在工作)
    # (为了图表简洁，我们这里省略中层的栅格图，重点看符号层)
    
    # 3. 符号层的最终表现！
    ax3.scatter(test_spike_t_symbol, test_spike_id_symbol, s=50, c=['red' if id==0 else 'blue' for id in test_spike_id_symbol], marker='s')
    ax3.set_yticks([0, 1])
    ax3.set_yticklabels(['Neuron 0\n(Translation)', 'Neuron 1\n(Rotation)'], fontsize=12, fontweight='bold')
    ax3.set_xlabel("Time in Test Epoch (Seconds)", fontsize=12)
    ax3.set_title("2. Semantic Symbol Layer Spikes (WITHOUT Teacher Forcing!)", fontsize=14, color='darkgreen')
    ax3.grid(True, alpha=0.3, axis='x')
    
    # 修饰一下背景
    ax3.axvspan(0, 0.5, color='red', alpha=0.05)
    ax3.axvspan(1.0, 2.0, color='blue', alpha=0.05)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_v7_semantics_readout()