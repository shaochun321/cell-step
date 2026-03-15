"""铅球抛物线世界模型环境"""
class PhysicsUniverse:
    """真实的物理宇宙：落体游戏"""
    
    def __init__(self):
        self.gravity = -2.0      
        self.init_v_x = 3.0      
        self.init_x = 0.0        
        self.init_y = 50.0       
        self.ground_y = 0.0      
        
    def get_ball_position(self, t):
        """返回特定时刻的绝对物理坐标"""
        x = self.init_x + self.init_v_x * t
        y = self.init_y + 0.5 * self.gravity * (t ** 2)
        return x, y