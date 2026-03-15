import numpy as np

class LIFNeuronLayer:
    """
    SCND 神经计算层 V2.0：Leaky Integrate-and-Fire 脉冲神经元网络。
    完全解耦：只接收电流输入，输出离散的脉冲序列 (Spikes)。
    """
    def __init__(self, num_neurons, v_rest=-65.0, v_thresh=-50.0, v_reset=-70.0, tau_m=10.0, r_m=1.0):
        self.N = num_neurons
        
        # 神经生理学常数
        self.v_rest = v_rest      # 静息电位 (mV)
        self.v_thresh = v_thresh  # 点火阈值 (mV)
        self.v_reset = v_reset    # 重置电位 (mV)
        self.tau_m = tau_m        # 膜时间常数 (ms)：决定遗忘速度
        self.R_m = r_m            # 膜电阻
        
        # 状态张量
        self.voltages = np.full(self.N, self.v_rest)
        self.spikes = np.zeros(self.N, dtype=bool)

    def step(self, I_in, dt_sec=0.01):
        """
        核心点火算子：推进一个时间步。
        I_in: 外部注入的电流张量 (形状: N,)
        dt_sec: 物理时间步长 (秒)
        """
        # 将秒转化为毫秒以匹配神经元的时间常数 tau_m
        dt_ms = dt_sec * 1000.0 
        
        # 1. 解算膜电位微分方程 (欧拉法)
        dv = (-(self.voltages - self.v_rest) + self.R_m * I_in) * (dt_ms / self.tau_m)
        self.voltages += dv
        
        # 2. 阈值检测：突破阈值的神经元产生 Spike！
        self.spikes = self.voltages >= self.v_thresh
        
        # 3. 不应期重置：放电的神经元瞬间回到极化谷底
        self.voltages[self.spikes] = self.v_reset
        
        return self.spikes, self.voltages