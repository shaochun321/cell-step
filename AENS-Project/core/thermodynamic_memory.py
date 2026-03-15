import numpy as np
import time

class HypergraphEngram:
    """
    【理论映射】：层级三 - 超图记忆印迹 (Hyperedge)
    符号的物理实体。它不仅可以是一个孤立的概念(Node)，
    还可以是包含多个子概念的高阶超边(Hyperedge)。
    """
    def __init__(self, engram_id, is_hyperedge=False, child_nodes=None):
        self.engram_id = engram_id
        self.is_hyperedge = is_hyperedge
        # 拓扑包含关系：将低维概念打包进高维超边
        self.child_nodes = child_nodes if child_nodes else []
        
        # 负熵注入：刚诞生或刚被回忆起时，拥有满额的结构能量
        self.structural_energy = 100.0 

    def tick_entropy(self, decay_rate):
        """
        【时间箭头】：不可逆的热力学耗散。
        返回 True 表示结构已彻底崩溃（被遗忘）。
        """
        # 严格执行指数衰减： E(t) = E(t-1) * (1 - \lambda)
        self.structural_energy *= (1.0 - decay_rate)
        return self.structural_energy < 1.0  # 能量跌破 1.0 则结构断裂

    def recharge(self):
        """【负熵注入】：外界持续观测到该符号，为其补充能量，维持其耗散结构"""
        self.structural_energy = min(100.0, self.structural_energy + 50.0)


class ThermodynamicMemoryBank:
    """
    【理论映射】：层级三 - 耗散记忆体 (LTM)
    对应公理第 5 步。为了对抗熵增 $dS_e < -dS_i$，它必须不断吸收基底传来的符号能量。
    当物理容量到达极限时，它会强行升维结晶，生成高阶超边。
    """
    def __init__(self, max_capacity=5, base_decay_rate=0.15):
        self.max_capacity = max_capacity
        self.decay_rate = base_decay_rate
        self.engrams = {}  # 拓扑网络字典 { "K_致命陷阱": HypergraphEngram }
        self.hyper_index = 0 # 高阶抽象概念的命名序列

    def anchor_symbol(self, symbol_id):
        """
        【实体化锚定】：将基底相变产生的离散符号，刻入拓扑网络。
        """
        if symbol_id is None:
            return

        if symbol_id in self.engrams:
            # 概念已存在，注入负熵，对抗遗忘
            self.engrams[symbol_id].recharge()
            print(f"   🌊 [负熵注入] 概念 【{symbol_id}】 被重新激活，拓扑结构加固！")
        else:
            # 物理容量报警！空间不足以承载新的低维切片！
            if len(self.engrams) >= self.max_capacity:
                self._crystallize_entropy()

            # 开辟新的物理印迹
            self.engrams[symbol_id] = HypergraphEngram(symbol_id)
            print(f"   💾 [超图刻录] 全新概念实体化：【{symbol_id}】")

    def _crystallize_entropy(self):
        """
        【核心理论：超图升维与反熵结晶】
        为了给新知识腾出空间，强行捏碎当前网络中最微弱的两个节点，
        用一个更高阶的“超边”将它们包裹起来。这就是“抽象”的物理本质！
        """
        if len(self.engrams) < 2:
            return

        # 寻找系统中结构能量最弱（最快被遗忘）的两个底层节点
        sorted_engrams = sorted(self.engrams.values(), key=lambda x: x.structural_energy)
        weakest_1 = sorted_engrams[0]
        weakest_2 = sorted_engrams[1]

        # 缔造高阶超边
        self.hyper_index += 1
        super_edge_id = f"K_抽象复合_{self.hyper_index}"
        super_engram = HypergraphEngram(
            engram_id=super_edge_id, 
            is_hyperedge=True, 
            child_nodes=[weakest_1.engram_id, weakest_2.engram_id]
        )

        # 物理湮灭：从底层网络中抹去旧节点，用高阶超边替代
        del self.engrams[weakest_1.engram_id]
        del self.engrams[weakest_2.engram_id]
        self.engrams[super_edge_id] = super_engram

        print(f"   💎 [反熵结晶] 容量极限！强行捏碎【{weakest_1.engram_id}】与【{weakest_2.engram_id}】")
        print(f"   🌌 [拓扑升维] 诞生高阶超边实体：【{super_edge_id}】")

    def tick_thermodynamics(self):
        """
        【宇宙时钟】：在每一帧推进全网的熵增磨损。
        """
        dead_keys = []
        for key, engram in self.engrams.items():
            is_dead = engram.tick_entropy(self.decay_rate)
            if is_dead:
                dead_keys.append(key)
                
        for key in dead_keys:
            del self.engrams[key]
            print(f"   🍂 [热力学耗散] 概念 【{key}】 结构彻底崩塌，已从记忆网络中剥离。")