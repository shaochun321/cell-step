import numpy as np

class MechanoreceptorNetwork:
    """
    SCND 神经系统 V1.0：机械感受器网络。
    负责将物理层的“形变张量”转化为神经层的“电位与脉冲”。
    """
    def __init__(self, num_neurons=1000):
        self.N = num_neurons
        
        # --- LIF 神经元核心物理参数 ---
        self.v_rest = -65.0      # 静息电位 (mV)
        self.v_thresh = -50.0    # 动作电位阈值 (mV)：电位超过这个值就会放电！
        self.v_reset = -70.0     # 重置电位 (mV)：放电后的不应期电位
        self.tau_m = 10.0        # 膜时间常数 (ms)：决定了漏电的速度（物理记忆的长度）
        self.R_m = 1.0           # 膜电阻
        
        # 状态张量：记录 1000 个神经元当前的膜电位
        self.voltages = np.full(self.N, self.v_rest)
        
        # 记录上一帧是否有神经元放电 (Spike)
        self.spikes = np.zeros(self.N, dtype=bool)

    def transduce_physical_strain(self, positions, adjacency, rest_lengths, beta=500.0):
        """
        【力电转导桥梁】
        读取物理引擎的坐标，计算每个细胞被挤压/拉伸的程度，转化为生物电流。
        beta: 机电转换系数（物理形变放大器）
        """
        # 1. 获取当前所有细胞的真实物理距离
        diff = positions[:, np.newaxis, :] - positions[np.newaxis, :, :]
        current_distances = np.linalg.norm(diff, axis=-1)
        
        # 2. 计算形变张量 (Strain Tensor)
        # 只有在物理拓扑相连 (adjacency=True) 的细胞间才计算
        # np.abs 意味着无论是被拉伸还是被挤压，都会产生痛觉电流
        strain = np.abs(current_distances - rest_lengths) * adjacency
        
        # 3. 细胞受到的总机械电流 = 周围所有形变的加总 * beta
        # 形状: (1000,)
        I_mech = beta * np.sum(strain, axis=1)
        
        return I_mech

    def step_neural(self, I_mech, dt=0.01):
        """
        时间推演引擎：更新 1000 个神经元的膜电位，并检测脉冲闪烁。
        """
        # 将秒转化为毫秒以匹配神经元时间常数
        dt_ms = dt * 1000.0 
        
        # 1. 漏电积分微分方程 (LIF) 的欧拉解法
        # dV = ( -(V - V_rest) + R * I ) * (dt / tau_m)
        dv = (-(self.voltages - self.v_rest) + self.R_m * I_mech) * (dt_ms / self.tau_m)
        self.voltages += dv
        
        # 2. 检测放电 (Spike Emission)
        # 找出所有电压超过阈值的神经元索引
        self.spikes = self.voltages >= self.v_thresh
        
        # 3. 电位重置 (Reset)
        # 刚刚放电的神经元，电压瞬间掉回极化谷底
        self.voltages[self.spikes] = self.v_reset
        
        return self.spikes, self.voltages