"""关系抽象器 & 内部推演引擎 (发现物理语法)"""
import numpy as np

class WorldModelAgent:
    """关系抽象器 & 内部推演引擎 (物理规律发现者)"""
    
    def __init__(self):
        self.memory_buffer = []   # 记录看过的轨迹数据：(t, x, y)
        self.discovered_laws = {} # 存放发现的数学公式语法

    def observe(self, t, x, y):
        """【方向 B】：观测收集"""
        self.memory_buffer.append((t, x, y))
        print(f"   👁️ [视觉皮层] t={t:.1f}s | 观测到物体坐标: x={x:.2f}, y={y:.2f}")

    def abstract_math_laws(self):
        """【符号回归】：强行用数学符号拟合观测数据"""
        print("\n🌙 [进入内部时空] 系统开始对观测轨迹进行数学符号回归 (Symbolic Regression)...")
        
        if len(self.memory_buffer) < 3:
            print("数据不足，无法抽象定律。")
            return False
            
        t_data = np.array([m[0] for m in self.memory_buffer])
        x_data = np.array([m[1] for m in self.memory_buffer])
        y_data = np.array([m[2] for m in self.memory_buffer])
        
        # 拟合 X 轴轨迹 (一阶多项式拟合)
        coef_x = np.polyfit(t_data, x_data, 1) 
        law_x = f"{coef_x[0]:.2f} * t + {coef_x[1]:.2f}"
        self.discovered_laws['x'] = coef_x
        
        # 拟合 Y 轴轨迹 (二阶多项式拟合)
        coef_y = np.polyfit(t_data, y_data, 2)
        law_y = f"{coef_y[0]:.2f} * t^2 + {coef_y[1]:.2f} * t + {coef_y[2]:.2f}"
        self.discovered_laws['y'] = coef_y
        
        print("   ⚡ [数学顿悟] 成功从混沌像素中提取出绝对的物理法则！")
        print(f"      -> 抽象语法 (X轴运动方程): X(t) = {law_x}")
        print(f"      -> 抽象语法 (Y轴运动方程): Y(t) = {law_y}")
        return True

    def plan_and_act(self, ground_y):
        """【方向 A】：在脑海中用公式模拟未来，算出完美拦截点"""
        print("\n🌞 [动作决策] 系统开始利用【世界模型】推演未来...")
        
        coef_y = self.discovered_laws.get('y')
        coef_x = self.discovered_laws.get('x')
        
        if coef_y is None or coef_x is None:
            return 0.0
            
        # 解一元二次方程：a*t^2 + b*t + c - ground_y = 0
        a, b, c = coef_y[0], coef_y[1], coef_y[2]
        c = c - ground_y 
        
        delta = b**2 - 4*a*c
        if delta >= 0:
            t1 = (-b + np.sqrt(delta)) / (2*a)
            t2 = (-b - np.sqrt(delta)) / (2*a)
            t_impact = max(t1, t2) 
            
            x_target = coef_x[0] * t_impact + coef_x[1]
            
            print(f"   🧠 [内部推演] 预测物体将在 t = {t_impact:.2f}s 时刻击中地面。")
            print(f"   🧠 [内部推演] 代入X轴方程，得出精准落点坐标：X = {x_target:.2f}")
            print(f"   🏃 [输出动作] 直接将执行器移动至 X = {x_target:.2f} 处等待！")
            return x_target
            
        return 0.0