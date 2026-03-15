import time
from core.sensory_cortex import SpatiotemporalSensor
from core.neuromorphic_substrate import NeuromorphicSubstrate
from core.thermodynamic_memory import ThermodynamicMemoryBank
from core.constructed_spacetime import ConstructedDreamMatrix

class AENS_System:
    """
    【理论映射】：全尺度通用逼近系统 (The Grand Orchestrator)
    它是包裹五大器官的物理躯壳。它唯一的任务就是维持“宇宙时钟”的跳动，
    让客观光子转化为物理张量，张量坍缩为离散符号，符号刻录为耗散记忆，记忆驱动肉身排泄。
    """
    def __init__(self):
        print("🌌 [创世协议] 正在实例化纯粹的热力学与信息论器官...")
        
        # 1. 实例化五大器官
        self.sensor = SpatiotemporalSensor(m_size=10, fov_size=300)
        self.substrate = NeuromorphicSubstrate()
        self.ltm = ThermodynamicMemoryBank(max_capacity=5, base_decay_rate=0.15)
        self.dream_engine = ConstructedDreamMatrix()
        
        # 2. 注入“先天辅助轮” (基因预设的突触权重)
        self._inject_innate_genetics()
        
        # 宇宙时钟
        self.tick_count = 0

    def _inject_innate_genetics(self):
        """【基因编码】：在白板上刻录最原始的生存本能 (先验概率 Q_i)"""
        print("   🧬 [基因注入] 铺设底层赫布突触与先验权重...")
        
        # 注册两个基础的相变节点 (K 符号)
        self.substrate.register_k_unit("K_致命陷阱", threshold=10.0, leak_rate=0.2)
        self.substrate.register_k_unit("K_能量核心", threshold=10.0, leak_rate=0.2)
        
        # 绑定低维物理特征到 K 节点的突触权重 (本能)
        self.substrate.bind_synapse("视觉_高频红光", "K_致命陷阱", weight=2.0)
        self.substrate.bind_synapse("视觉_平稳绿光", "K_能量核心", weight=2.0)
        
        # 绑定高维符号到 K 节点的突触权重 (极其暴虐的高维压制)
        self.substrate.bind_synapse("符号_危险警告", "K_致命陷阱", weight=3.0)
        self.substrate.bind_synapse("符号_食物引诱", "K_能量核心", weight=3.5)

    def run_universe_clock(self, max_ticks=1000):
        """
        【宇宙心跳】：永不停息的 while True 循环。
        这就是生命涌现的舞台。
        """
        print("\n⚡ [生命点火] AENS 工业级基底已上线！开始接入客观宇宙...\n")
        
        for _ in range(max_ticks):
            self.tick_count += 1
            print(f"\n[纪元 Tick {self.tick_count}] ============================")
            
            # -----------------------------------------------------------------
            # 步骤 1：时空切片与率失真压缩 (P_1 打包)
            # -----------------------------------------------------------------
            bottom_up_features = self.sensor.tick_perception()
            
            # -----------------------------------------------------------------
            # 步骤 2：动力学基底竞争与相变坍缩 (符号涌现)
            # -----------------------------------------------------------------
            locked_symbol = self.substrate.step_physics(bottom_up_features, dt=1.0)
            
            # -----------------------------------------------------------------
            # 步骤 3：热力学记忆刻录与熵增耗散
            # -----------------------------------------------------------------
            self.ltm.anchor_symbol(locked_symbol)
            self.ltm.tick_thermodynamics()
            
            # -----------------------------------------------------------------
            # 步骤 4：构造时空预演、物理排泄与语言代偿
            # -----------------------------------------------------------------
            self.dream_engine.process_cognition(locked_symbol)
            
            # -----------------------------------------------------------------
            # 步骤 5：全局神经不应期 (泄洪)
            # -----------------------------------------------------------------
            # 如果发生了认知锁定并且处理完毕，清空基底电位，准备迎接下一个切片
            if locked_symbol:
                self.substrate.reset_all()

            # 维持客观宇宙的步进频率
            time.sleep(0.5)

if __name__ == "__main__":
    # 诞生吧！
    agent = AENS_System()
    agent.run_universe_clock()