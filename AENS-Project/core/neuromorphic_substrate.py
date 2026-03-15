import numpy as np
from core.hebbian_unit import HebbianTensorUnit

class NeuromorphicSubstrate:
    """
    【理论映射】：层级二 - 符号涌现基底 (Mesoscopic Layer)
    管理成百上千个 HebbianTensorUnit。连续的物理能量在此处进行极其残酷的张量竞争。
    一旦某个微元突破阈值，客观的连续状态就商空间映射（坍缩）为离散的符号（相变）。
    """
    def __init__(self):
        # 存放所有单核概念微元的字典 { "K_致命陷阱": HebbianTensorUnit, ... }
        self.k_units = {}
        # 记录先天的物理特征到 K 节点的突触权重 (你要求保留的辅助轮)
        self.innate_synapses = {}

    def register_k_unit(self, k_id, threshold=10.0, leak_rate=0.15):
        """在脑皮层中开辟一块新的物理微元，用来承载某个概念符号"""
        self.k_units[k_id] = HebbianTensorUnit(unit_id=k_id, shape=(), threshold=threshold, leak_rate=leak_rate)
        print(f"   🧬 [基底生成] 开辟符号微元区块: {k_id}")

    def bind_synapse(self, feature_name, k_id, weight):
        """物理打结：将底层特征的能量，按先天比例（权重）导向特定的 K 节点"""
        if feature_name not in self.innate_synapses:
            self.innate_synapses[feature_name] = {}
        self.innate_synapses[feature_name][k_id] = weight

    def step_physics(self, bottom_up_features, dt=1.0):
        """
        【核心动力学】：能量注入与侧向抑制竞争
        """
        # 1. 能量汇聚：计算每个 K 节点这回合收到的总物理电位
        incoming_energy = {k: 0.0 for k in self.k_units.keys()}
        
        for feat, energy in bottom_up_features.items():
            if feat in self.innate_synapses:
                for k_id, weight in self.innate_synapses[feat].items():
                    # 能量 = 信号源强度 * 突触物理截面积(权重)
                    incoming_energy[k_id] += energy * weight

        # 2. 侧向抑制 (Lateral Inhibition)：赢家通吃机制的物理实现
        # 物理规则：当前吸收能量最猛烈的节点，会向周围所有节点发送“负电位”（抑制信号）
        if incoming_energy:
            max_k = max(incoming_energy, key=incoming_energy.get)
            max_e = incoming_energy[max_k]
            
            if max_e > 0:
                for k in incoming_energy.keys():
                    if k != max_k:
                        # 被最强者按比例剥夺能量，这就是注意力的“排他性”
                        incoming_energy[k] -= max_e * 0.5 

        # 3. 推进所有物理微元的时间箭头，并检测相变
        locked_symbol = None
        for k_id, unit in self.k_units.items():
            # 执行微积分步进
            unit.step_dynamics(incoming_energy[k_id], dt)
            
            # 检测是否突破物理阈值，引发相变坍缩！
            if unit.check_phase_transition():
                locked_symbol = k_id
                
        return locked_symbol
        
    def reset_all(self):
        """【全局神经不应期】：相变爆发或前额叶代偿后，强制清空所有电位（泄洪）"""
        for unit in self.k_units.values():
            unit.force_reset()