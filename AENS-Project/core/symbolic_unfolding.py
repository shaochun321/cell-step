import numpy as np
import time
try:
    import pyautogui
    pyautogui.FAILSAFE = True # 安全锁开启
except ImportError:
    print("请先安装物理运动驱动: pip install pyautogui")

class MotorUnfoldingCircuit:
    """运动展开积体电路：将高维符号 3D 流形降维展开"""
    def __init__(self, m=10, z=15):
        self.m = m
        self.z = z
        self.circuit_tensor = np.zeros((m, m, z))

    def trigger_symbol(self, symbol_manifold_3d):
        self.circuit_tensor = np.maximum(self.circuit_tensor, symbol_manifold_3d)

    def tick_physics(self):
        current_reality_action = np.copy(self.circuit_tensor[:, :, 0])
        self.circuit_tensor[:, :, :-1] = self.circuit_tensor[:, :, 1:]
        self.circuit_tensor[:, :, -1] = 0.0 
        self.circuit_tensor *= 0.8 
        return current_reality_action

def run_real_embodied_unfolding():
    print("=== 🌌 启动符号逆向物理展开 -> 真实肉身接管 ===")
    
    # 1. 初始化 10x10 的内部物理电路
    m, z = 10, 15
    motor_circuit = MotorUnfoldingCircuit(m, z)
    
    # 获取真实物理屏幕的分辨率 (例如 1920x1080)
    screen_w, screen_h = pyautogui.size()
    print(f"👁️ 侦测到物理屏幕尺寸: {screen_w} x {screen_h}")
    
    # 2. 雕刻 "规避(EVADE)" 符号的 3D 琥珀
    symbol_K_evade = np.zeros((m, m, z))
    # 注意这次时间的切片顺序：Z越大越在未来
    # 我们让动作从屏幕左上角 (2,2) 快速平滑移动到右下角 (8,8)
    symbol_K_evade[2, 2, 4] = 1.0  
    symbol_K_evade[3, 3, 3] = 1.0  
    symbol_K_evade[5, 5, 2] = 1.0  
    symbol_K_evade[7, 7, 1] = 1.0  
    symbol_K_evade[8, 8, 0] = 1.0  

    print("\n🧠 [丘脑刺激] 砸入符号：【K_EVADE】！系统接管真实鼠标！")
    print("⚠️ 双手离开鼠标，观察屏幕！\n")
    motor_circuit.trigger_symbol(symbol_K_evade)
    
    # 3. 宇宙时钟推进，能量涌现为真实肌肉位移
    for t in range(6):
        reality_plane = motor_circuit.tick_physics()
        max_energy = np.max(reality_plane)
        
        if max_energy > 0.1:
            # 找到电路 10x10 网格里的能量中心
            y, x = np.unravel_index(np.argmax(reality_plane), reality_plane.shape)
            
            # 【核心映射】将 10x10 的内部时空，按比例映射到 1920x1080 的真实屏幕！
            real_x = int((x / m) * screen_w)
            real_y = int((y / m) * screen_h)
            
            print(f"   [Tick {t}] ⚡ 电路极点({x},{y}) -> 映射真实坐标({real_x}, {real_y})")
            
            # 真正调用鼠标驱动，0.2秒平滑移动过去！
            pyautogui.moveTo(real_x, real_y, duration=0.2)
            
        else:
            print(f"   [Tick {t}] · 能量耗尽，肌肉静默。")
            
        time.sleep(0.1) # 现实世界的物理间隔

if __name__ == "__main__":
    run_real_embodied_unfolding()