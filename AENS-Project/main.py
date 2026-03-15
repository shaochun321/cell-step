import time
import numpy as np
from core.sensory_cortex import SpatiotemporalSensor
from core.neuromorphic_substrate import NeuromorphicSubstrate
from core.thermodynamic_memory import ThermodynamicMemoryBank
from core.constructed_spacetime import ConstructedDreamMatrix

class AENS_System:
    def __init__(self):
        print("🌌 [白板降临] 正在实例化纯粹的 Tabula Rasa 初始躯壳...")
        self.sensor = SpatiotemporalSensor(m_size=10, fov_size=300)
        self.substrate = NeuromorphicSubstrate()
        self.ltm = ThermodynamicMemoryBank(max_capacity=5, base_decay_rate=0.15)
        self.dream_engine = ConstructedDreamMatrix()
        self.tick_count = 0
        
        # 🩸【内分泌系统】：记录宇宙的熵增（痛苦）与短时记忆
        self.current_pain = 0.0
        self.last_pain = 0.0
        self.recent_salient_feature = None # 刚才看到了什么刺眼的东西？
        self.recent_babbled_action = None  # 刚才盲目做出了什么动作？
        self.learned_concepts_count = 0    # 自己学会了多少概念？

    def _evaluate_endocrine_pain(self, features):
        """【痛觉感受器】：定义什么是'坏'的客观状态。红光带来的高频能量即为系统的高熵痛苦。"""
        # 只要存在红光，就视为系统正在经受物理灼烧
        return features.get("视觉_高频红光", 0.0)

    def run_universe_clock(self, max_ticks=1000):
        print("\n⚡ [生命点火] 白板实体已上线！开始在痛苦中摸索客观宇宙...\n")
        
        for _ in range(max_ticks):
            self.tick_count += 1
            print(f"\n[纪元 Tick {self.tick_count}] ============================")
            
            # 1. 采集特征
            bottom_up_features = self.sensor.tick_perception()
            
            # 2. 内分泌评估 (计算熵增梯度 dE/dt)
            self.last_pain = self.current_pain
            self.current_pain = self._evaluate_endocrine_pain(bottom_up_features)
            pain_gradient = self.current_pain - self.last_pain
            
            # 💡【核心跃迁：STDP 突触可塑性与多巴胺奖励】
            # 物理法则：如果上一次的“盲目乱动”导致了现在的“痛苦大幅下降”，则长出新突触！
            if pain_gradient < -50.0 and self.recent_babbled_action is not None and self.recent_salient_feature is not None:
                self.learned_concepts_count += 1
                new_k_id = f"K_后天经验_避险法则_{self.learned_concepts_count}"
                
                print("\n   🌈 [多巴胺井喷] 痛觉锐减！负熵流冲刷基底！STDP 机制触发！")
                print(f"   🧬 [神经生长] 将特征【{self.recent_salient_feature}】与动作 {self.recent_babbled_action} 永久焊死！")
                print(f"   诞生全新自主概念：【{new_k_id}】\n")
                
                # 基底物理打结
                self.substrate.register_k_unit(new_k_id, threshold=10.0, leak_rate=0.2)
                self.substrate.bind_synapse(self.recent_salient_feature, new_k_id, weight=2.5)
                # 肌肉记忆刻录
                self.dream_engine.actuator.motor_vectors[new_k_id] = self.recent_babbled_action
                
                # 清空短时记忆
                self.recent_babbled_action = None
                self.recent_salient_feature = None

            # 3. 动力学基底竞争
            locked_symbol = self.substrate.step_physics(bottom_up_features, dt=1.0)
            
            # 4. 决策分流：本能 vs 学习 vs 呓语
            if locked_symbol:
                # 已经学会了，游刃有余地处理
                self.ltm.anchor_symbol(locked_symbol)
                self.dream_engine.process_cognition(locked_symbol)
                self.substrate.reset_all()
            else:
                # 没有概念能够处理当前局面！
                if self.current_pain > 50.0:
                    print("   🔥 [系统过载] 遭遇未知高熵痛苦！基底没有任何可用概念！")
                    # 记录此时最显著的特征（比如红光）
                    self.recent_salient_feature = "视觉_高频红光" if "视觉_高频红光" in bottom_up_features else None
                    # 触发运动呓语，并记录下意识的动作
                    self.recent_babbled_action = self.dream_engine.actuator.babble()
                else:
                    # 不痛，平静地观察宇宙
                    self.recent_babbled_action = None
            
            self.ltm.tick_thermodynamics()
            time.sleep(0.5)

if __name__ == "__main__":
    agent = AENS_System()
    agent.run_universe_clock()