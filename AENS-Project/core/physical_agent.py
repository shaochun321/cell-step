import numpy as np
import time

# 导入我们的五大物理器官
from core.cognitive_bus import CognitiveBus
from core.manifold_circuit import IntegratedHebbianCircuit
from core.neuromorphic_substrate import NeuromorphicSubstrate
from core.thermodynamic_memory import ThermodynamicLTM
from core.symbolic_unfolding import MotorUnfoldingCircuit

class PhysicalAENSAgent:
    """完全受制于物理法则的 AENS 具身智能体"""
    
    def __init__(self):
            print("🧬 [生命孕育] 正在组装物理器官...")
            self.bus = CognitiveBus()
            self.sensor_circuit = IntegratedHebbianCircuit(m=10, z=15)
            self.substrate = NeuromorphicSubstrate()
            self.ltm = ThermodynamicLTM(max_capacity=5, entropy_decay_rate=0.85)
            self.motor_circuit = MotorUnfoldingCircuit(m=10, z=15)
            self._initialize_innate_synapses()
            
            # 💡【进化：物理创伤压力计】记录肉身撞墙的绝望程度
            self.collision_stress = 0

    def _initialize_innate_synapses(self):
        """设定先天的突触连接，相当于生物的本能"""
        self.substrate.register_k_circuit("K_致命陷阱")
        self.substrate.register_k_circuit("K_能量核心")
        self.substrate.register_k_circuit("K_未知障碍")
        
        # 物理信号的底层绑定
        self.substrate.bind_synapse("视觉_高频红光", "K_致命陷阱", weight=2.0)
        self.substrate.bind_synapse("视觉_平稳绿光", "K_能量核心", weight=1.5)
        self.substrate.bind_synapse("视觉_灰度像素", "K_未知障碍", weight=1.0)
        
        # 💡【高级语言皮层预布线】
        self.substrate.bind_synapse("符号_危险警告", "K_致命陷阱", weight=3.0)
        # 🍎 新增：对“食物”符号的极度渴望！
        self.substrate.bind_synapse("符号_食物引诱", "K_能量核心", weight=3.5) # 权重故意给得比危险还要高一点！

    def perceive_and_react(self, raw_visual_signal):
        """控制权已交接给 main.py 的全局宇宙循环，此接口废弃"""
        pass 

    def _unfold_motor_action(self):
            """
            【进化：小脑系统与语言的涌现 (输出端代偿)】
            """
            reality_plane = self.motor_circuit.tick_physics()
            max_energy = np.max(reality_plane)
            
            if max_energy > 0.1:
                try:
                    import pyautogui
                    y, x = np.unravel_index(np.argmax(reality_plane), reality_plane.shape)
                    
                    dx = x - 5.0
                    dy = y - 5.0
                    force_multiplier = 60 
                    
                    push_x = int(dx * force_multiplier)
                    push_y = int(dy * force_multiplier)
                    
                    print(f"   🦾 [运动矢量] 小脑生成相对推力 -> X轴推动:{push_x}像素, Y轴推动:{push_y}像素")
                    
                    try:
                        # 真实肌肉收缩
                        pyautogui.move(push_x, push_y, duration=0.1)
                        # 💡 如果成功移动，说明路是通的，物理压力逐渐消散
                        self.collision_stress = max(0, self.collision_stress - 1)
                        
                    except pyautogui.FailSafeException:
                        # 💡 肉身撞墙！压力值激增！
                        self.collision_stress += 1
                        print(f"   💥 [物理边界] 肉身重重地撞到了宇宙边缘！(创伤压力: {self.collision_stress})")
                        
                        # 🚨【核心理论降临：语言的诞生 (输出端代偿)】
                        # 当连续撞墙超过 2 次，且深层运动能量依然很高时，肉体陷入绝境！
                        if self.collision_stress >= 2:
                            print("\n   ⚠️⚠️⚠️ [物理绝境] 肉体已无路可逃！极度恐惧能量无法通过物理位移释放！")
                            print("   🗣️ [语言涌现] 启动高级皮层代偿！系统放弃无意义的肌肉做功，向宇宙广播高维符号：")
                            print("   ========================================================")
                            print("   || 🆘 救命！！！我被困在死角了！[K_致命陷阱_能量已通过语言泄洪] ||")
                            print("   ========================================================\n")
                            
                            self.motor_circuit.circuit_tensor.fill(0.0)
                            
                            # 🔪【关键修复】：删掉下面这行代码！
                            # 绝对不能清零！必须让创伤压力保留，才能触发主循环里的梦境！
                            # self.collision_stress = 0  <-- 删掉这一行！
                    
                except ImportError:
                    print("   🦾 [虚拟肌肉] 未检测到 pyautogui，无法驱动真实肉身。")