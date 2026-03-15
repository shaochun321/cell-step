import numpy as np
import time

class IntegratedHebbianCircuit:
    """
    积体赫布电路 (m * m * z)
    —— 爱因斯坦/闵可夫斯基时空流形的物理模拟器
    """
    def __init__(self, m=10, z=15, spatial_decay=0.6, temporal_decay=0.85, threshold=0.3):
        self.m = m  # 取景器空间分辨率 (m * m)
        self.z = z  # z轴深度 (物理电路的记忆留存层数)
        
        # 核心物理介质：一个 3D 的电荷/信息量张量矩阵
        # [x, y, z] 对应电路中每一个具体物理单元的当前电位
        self.circuit_tensor = np.zeros((m, m, z))
        
        # 绝对物理衰减常数 (度规)
        self.spatial_decay = spatial_decay   # 空间距离上的信息衰减
        self.temporal_decay = temporal_decay # Z轴(时间)上的热力学耗散
        self.activation_threshold = threshold # 激活阈值

    def inject_photons(self, sensor_matrix):
        """
        同步脉冲 y_t: 取景器捕捉到光子，并推入积体电路
        """
        # 1. 【时间降维】: 旧的信息在物理电路上向 z 轴深处被推挤
        # 这就相当于在 Z 轴上记录下了时空的切片
        self.circuit_tensor[:, :, 1:] = self.circuit_tensor[:, :, :-1]
        
        # 2. 【光子注入】: 最表层的 z=0 接收当前取景器的直接曝光
        self.circuit_tensor[:, :, 0] = sensor_matrix
        
        # 3. 【热力学衰减】: 随着信息在 z 轴沉淀，电位发生绝对的时间衰减
        self.circuit_tensor *= self.temporal_decay
        
        # 4. 【空间扩散衰减】: 激活的电路会向周围物理相邻的单元漏电（绝对距离衰减）
        # 这里用极其轻量的四周扩散模拟物理能量场的平滑
        new_tensor = np.copy(self.circuit_tensor)
        for x in range(self.m):
            for y in range(self.m):
                for depth in range(self.z):
                    energy = self.circuit_tensor[x, y, depth]
                    if energy > 0:
                        # 向物理距离为 1 的相邻单元产生衰减扩散
                        diffusion = energy * self.spatial_decay * 0.15
                        if x > 0: new_tensor[x-1, y, depth] += diffusion
                        if x < self.m-1: new_tensor[x+1, y, depth] += diffusion
                        if y > 0: new_tensor[x, y-1, depth] += diffusion
                        if y < self.m-1: new_tensor[x, y+1, depth] += diffusion
        
        self.circuit_tensor = new_tensor

    def extract_manifold(self):
        """
        提取相对结构：找出电位高于阈值的电路单元，形成时空流形
        """
        # 返回一个布尔型 3D 矩阵，True 代表该物理单元被点亮固化
        return self.circuit_tensor >= self.activation_threshold


def run_meteor_experiment():
    print("=== 🌌 启动 $m \\times m \\times z$ 时空流形物理模拟 ===")
    
    m = 10 # 10x10 的夜空取景器
    z = 15 # 电路 Z 轴深度为 15 层
    circuit = IntegratedHebbianCircuit(m=m, z=z)
    
    print(f"📡 积体电路初始化完毕，物理尺寸: {m}x{m}，深度: {z}。开始曝光...")
    
    # 模拟一颗流星从 (0,0) 匀速划向 (9,9)
    for t in range(10):
        # 取景器当前帧的图像矩阵 (全黑，只有流星所在的坐标为 1.0 的强光)
        sensor_frame = np.zeros((m, m))
        sensor_frame[t, t] = 1.0  # 流星在对角线上移动
        
        # 将取景器信息打入积体电路
        circuit.inject_photons(sensor_frame)
        print(f"   [脉冲 {t}] 流星划过物理坐标 ({t}, {t})...")
        time.sleep(0.1)
    
    # 流星划过之后，再让宇宙空转 2 帧，让信息进一步向 z 轴深处沉淀
    for t in range(2):
        circuit.inject_photons(np.zeros((m, m)))
    
    print("\n🔍 曝光结束！正在进行拓扑流形提取...")
    manifold = circuit.extract_manifold()
    
    print("\n📦 【时空相对结构展现】:")
    print("我们将 3D 电路投影到 2D 平面上。")
    print("网格中的数字，代表电路在 Z 轴(时间轴)上被激活的【深度】。")
    print("这就相当于你看清了这颗流星在四维时空中的完整『世界线』！\n")
    
    # 打印 2D 投影图，显示 z 轴的激活深度
    for y in range(m):
        row_str = ""
        for x in range(m):
            # 找到在 (x, y) 坐标下，Z 轴哪些层被激活了
            active_z_layers = np.where(manifold[x, y, :])[0]
            if len(active_z_layers) > 0:
                # 打印被激活的最深的一层，代表它在时空中的位置
                row_str += f"[{active_z_layers[0]:02d}]"
            else:
                row_str += " ·  "
        print(row_str)

if __name__ == "__main__":
    run_meteor_experiment()