import numpy as np

class STDPSynapses:
    """
    SCND 神经可塑性层 V2.1：带有空间拓扑约束的 STDP 突触。
    引入了 connection_mask，模拟生物局部的感受野，拒绝全连接带来的信息灾难。
    """
    def __init__(self, num_pre, num_post, w_init=0.1, w_max=1.0, connection_mask=None):
        self.num_pre = num_pre
        self.num_post = num_post
        self.w_max = w_max
        self.w_min = 0.0
        
        # 【核心升级】：拓扑空间掩码
        if connection_mask is None:
            self.mask = np.ones((self.num_pre, self.num_post), dtype=bool) # 默认全连接
        else:
            self.mask = connection_mask # 接受外部传入的空间距离约束
            
        # 只有在 mask 为 True 的地方，才初始化并允许存在权重
        self.W = np.random.uniform(w_init*0.8, w_init*1.2, (self.num_pre, self.num_post))
        self.W = self.W * self.mask 
        
        self.A_plus = 0.01   
        self.A_minus = 0.012 
        self.tau_plus = 20.0 
        self.tau_minus = 20.0
        
        self.trace_pre = np.zeros(self.num_pre)
        self.trace_post = np.zeros(self.num_post)

    def step(self, pre_spikes, post_spikes, dt_sec=0.01):
        dt_ms = dt_sec * 1000.0
        
        self.trace_pre = self.trace_pre * np.exp(-dt_ms / self.tau_plus) + pre_spikes
        self.trace_post = self.trace_post * np.exp(-dt_ms / self.tau_minus) + post_spikes
        
        dW_LTP = self.A_plus * np.outer(self.trace_pre, post_spikes)
        dW_LTD = self.A_minus * np.outer(pre_spikes, self.trace_post)
        
        self.W += (dW_LTP - dW_LTD)
        self.W = np.clip(self.W, self.w_min, self.w_max)
        
        # 【核心约束】：每一次学习完毕后，强制应用掩码，将绝缘区的权重归零
        self.W = self.W * self.mask
        
        I_synaptic_to_post = np.dot(pre_spikes.astype(float), self.W)
        return I_synaptic_to_post