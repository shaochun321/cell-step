import numpy as np

class HebbianTensorUnit:
    """
    【理论映射】：层级二 - 动力学基底微元 (Microscopic Layer)
    遵循非平衡态热力学与 Leaky Integrate-and-Fire (LIF) 模型的物理细胞。
    """
    def __init__(self, unit_id, shape=(), threshold=10.0, leak_rate=0.15, rest_potential=0.0):
        self.unit_id = unit_id
        # 物理拓扑维度：()代表单核细胞，(10, 10)代表二维皮层矩阵
        self.shape = shape 
        
        # 物理常数约束
        self.threshold = threshold          # 相变临界值 (符号涌现的边界)
        self.leak_rate = leak_rate          # 热力学衰减率 (熵增系数)
        self.rest_potential = rest_potential # 宇宙基态能量
        
        # 状态张量 (承载 Q_i 内部先验与客观能量的介质)
        self.potential = np.full(self.shape, self.rest_potential, dtype=np.float32)
        
        # 宏观涌现标志：是否突破阈值引发相变？
        self.is_firing = False

    def step_dynamics(self, input_energy, dt=1.0):
        """
        【时间箭头】：在 \Delta t^{(k)} 的切片下，计算能量的注入与热力学耗散。
        """
        # 1. 物理衰减 (对抗时间熵增)：能量总是趋向于基态
        decay = self.leak_rate * (self.potential - self.rest_potential)
        
        # 2. 微积分累加：dV/dt = -decay + input_energy
        dv = (input_energy - decay) * dt
        self.potential += dv
        
        # 3. 物理底线：能量不能低于绝对基态
        self.potential = np.maximum(self.potential, self.rest_potential)

    def check_phase_transition(self):
        """
        【相变与符号涌现】：检测连续的电位是否突破了物理极限，坍缩为离散的高维状态。
        """
        # 只要张量中存在任何一个极其高能的点突破了阈值，整个微元宣告相变！
        if np.max(self.potential) >= self.threshold:
            self.is_firing = True
            return True
        else:
            self.is_firing = False
            return False
            
    def force_reset(self):
        """【神经不应期】：相变爆发或前额叶代偿后，强制清空电位（泄洪）。"""
        self.potential.fill(self.rest_potential)
        self.is_firing = False
        
    def __repr__(self):
        max_e = np.max(self.potential)
        status = "🔥 FIRING" if self.is_firing else "💧 stable"
        return f"<HebbianUnit [{self.unit_id}] | Shape:{self.shape} | MaxE:{max_e:.2f} | {status}>"