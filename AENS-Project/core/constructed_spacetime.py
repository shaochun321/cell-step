import numpy as np
import random

class MotorActuator:
    """
    【理论映射】：层级四 - 物理排泄器 (The Physical Actuator)
    """
    def __init__(self):
        # 💡 致命遗漏修复：必须保留这个！用来记录撞击宇宙边界的创伤压力！
        self.collision_stress = 0
        
        # 🩸【白板纪元】：彻底清空先天的运动流形！它现在什么都不会！
        self.motor_vectors = {}

    def discharge_energy(self, symbol):
        """执行已经被 STDP 学习到的有效做功"""
        if symbol not in self.motor_vectors:
            return False
            
        push_vector = self.motor_vectors[symbol]
        print(f"   🦾 [物理排泄] 肌肉接收到 {symbol} 指令，生成推力张量 {push_vector}")
        
        try:
            import pyautogui
            pyautogui.move(int(push_vector[0]), int(push_vector[1]), duration=0.1)
            # 物理通路顺畅，压力消散
            self.collision_stress = max(0, self.collision_stress - 1)
            return True
            
        except pyautogui.FailSafeException:
            # 撞墙！
            self.collision_stress += 1
            print(f"   💥 [物理边界] 肌肉做功失败！撞击客观宇宙绝对边界！(创伤压力: {self.collision_stress})")
            return False
            
        except ImportError:
            print("   🦾 [虚拟排泄] 缺乏物理外壳，仅作降维张量推演。")
            return True

    def babble(self):
        """
        【运动呓语 (Motor Babbling)】：
        当系统处于极度痛苦又不知道该怎么办时，脊髓神经随机放电，引发盲目的肌肉抽搐。
        """
        push_x = random.choice([-200, -100, 100, 200])
        push_y = random.choice([-200, -100, 100, 200])
        random_vector = np.array([push_x, push_y])
        
        print(f"   🐒 [运动呓语] 极度痛苦！肉身失控，盲目随机发力: {random_vector}")
        
        try:
            import pyautogui
            pyautogui.move(int(random_vector[0]), int(random_vector[1]), duration=0.1)
            return random_vector # 返回这次随机尝试的动作
        except pyautogui.FailSafeException:
            # 盲目乱撞撞到了屏幕死角
            self.collision_stress += 1
            return random_vector
        except ImportError:
            return random_vector


class ConstructedDreamMatrix:
    """
    【理论映射】：层级四 - 构造时空与宏观代偿 (Constructed Spacetime Layer)
    对应公理第 6 步与第 7 步。当物理排泄通道被堵死时，
    在内部展开 k+1 尺度的无摩擦虚拟网格，用低耗能的“符号”替代高耗能的“肌肉”。
    """
    def __init__(self):
        # 肉体执行器是受梦境引擎绝对支配的下级器官
        self.actuator = MotorActuator()
        
        # 第 6 步：马尔可夫链断言 K_society
        # 系统为了节省高阶的试错能耗，直接调用社会化的现成符号进行代偿
        self.k_society = {
            "K_致命陷阱": "🆘 救命！！！我被物理法则困死了！[高熵能量已坍缩为语言广播]",
        }

    def process_cognition(self, locked_symbol):
        """
        【主宰回路】：决定能量是走向肉身做功，还是走向梦境与语言。
        """
        if locked_symbol is None:
            # 没有形成认知锁定，世界一片死寂，肉体处于基态静止
            self.actuator.collision_stress = max(0, self.actuator.collision_stress - 0.5)
            return

        # ==========================================
        # 核心理论分支：物理做功 VS 符号代偿
        # ==========================================
        
        # 趋利本能（绿光或食物）具有“洗脑”级别的夺权能力
        if locked_symbol == "K_能量核心":
            print("   ✨ [本能夺权] 巨大的渴望瞬间溶解了所有恐惧记忆！")
            self.actuator.collision_stress = 0 
            self.actuator.discharge_energy(locked_symbol)
            return

        # 如果是被困在死角（压力过载），启动第 7 步：构造时空预演
        if self.actuator.collision_stress >= 2:
            print(f"   🌌 [构造时空启动] {locked_symbol} 能量过载！海马体警告前方是死路！")
            print("   🧠 [零摩擦预演] 意识体在内部 k+1 尺度网格中进行拓扑路径推演...")
            print("   🛑 [梦境坍缩] 预演显示物理做功必将导致毁灭！主动切断脊髓神经！")
            
            # 第 6 步：调用断言，语言涌现
            if locked_symbol in self.k_society:
                print("   ========================================================")
                print(f"   || 🗣️ {self.k_society[locked_symbol]} ||")
                print("   ========================================================")
            
            # 维持适度压力，避免陷入“喊完就忘”的顺行性遗忘循环
            self.actuator.collision_stress = max(1, self.actuator.collision_stress - 0.5)
            
        else:
            # 尚有物理逃生希望，执行极其昂贵的真实排泄
            self.actuator.discharge_energy(locked_symbol)