import sys
import os

# 【绝对路径注入】强行将 main.py 所在的文件夹加入 Python 的搜索路径
# 这样无论你从哪里执行，Python 都能精确找到 physics 和 neural
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

import numpy as np
import matplotlib.pyplot as plt

# 现在，这下面绝对不会再报错了
from physics.sphere_engine import VestibularSphere
from neural.mechanoreceptor import MechanoreceptorNetwork

# ... 后面的 run_embodied_simulation 代码保持不变 ...

def run_embodied_simulation():
    # 1. 实例化躯体与神经 (1000 个细胞对齐)
    num_cells = 1000
    body = VestibularSphere(radius=0.1, num_cells=num_cells, connection_radius=0.025)
    brain = MechanoreceptorNetwork(num_neurons=num_cells)
    
    # 用于记录数据的数组，用于最后的可视化
    spike_counts = np.zeros(num_cells)
    
    print("\n[系统融合] 物理引擎与神经电位桥接成功。")
    print("[环境模拟] 正在遭遇剧烈碰撞！(X轴极端平移加速度)...\n")
    
    # 2. 运行模拟主循环 (例如 100 个物理帧，即 1 秒)
    dt = 0.01
    linear_accel = [50.0, 0.0, 0.0] # 极端向右加速
    
    for step in range(100):
        # --- A. 物理层推演 ---
        # 细胞在加速中产生惯性挤压
        body.step_physics(linear_accel=linear_accel, dt=dt)
        
        # --- B. 力电转导桥梁 ---
        # 读取细胞的新坐标，计算形变，转化为电流
        I_mech = brain.transduce_physical_strain(
            positions=body.positions, 
            adjacency=body.adjacency_matrix, 
            rest_lengths=body.rest_lengths
        )
        
        # --- C. 神经层推演 ---
        # 电流注入神经元，计算是否产生电火花 (Spikes)
        spikes, voltages = brain.step_neural(I_mech=I_mech, dt=dt)
        
        # 记录累积的脉冲次数
        spike_counts += spikes
        
        # 监控终端输出
        if step % 20 == 0:
            firing_rate = np.sum(spikes) / num_cells * 100
            print(f"帧 {step:03d} | 全局神经激活率: {firing_rate:.1f}% | 最大局部电流: {np.max(I_mech):.2f}")

    # 3. 全息可视化：绘制神经闪烁图景
    print("\n[模拟结束] 正在渲染三维神经热力图...")
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # 颜色越红，代表这个神经元在过去 1 秒内放电 (Spike) 次数越多！
    scatter = ax.scatter(body.positions[:,0], body.positions[:,1], body.positions[:,2], 
                c=spike_counts, cmap='hot', s=20, edgecolors='k', linewidths=0.2)
    
    fig.colorbar(scatter, ax=ax, label='Total Spikes (Neural Activation)')
    ax.set_title(f"3D Neural Firing Landscape\n(Response to X-axis Impact)", fontsize=14)
    ax.set_xlim([-0.1, 0.1]); ax.set_ylim([-0.1, 0.1]); ax.set_zlim([-0.1, 0.1])
    
    plt.show()

if __name__ == "__main__":
    run_embodied_simulation()