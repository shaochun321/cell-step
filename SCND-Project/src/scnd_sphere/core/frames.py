import numpy as np

class ReferenceFrameManager:
    """
    SCND 空间坐标系管理器。
    负责处理：世界惯性系 (World) <--> 机体坐标系 (Body) 的转换。
    """
    def __init__(self):
        # 默认重力加速度 (在世界坐标系下，通常指向 Z 轴负方向或 Y 轴负方向)
        # 这里假设 Z 轴朝上，重力朝下
        self.gravity_world = np.array([0.0, 0.0, -9.81])
        
        # 机体姿态的旋转矩阵 (World to Body)，初始为单位矩阵 (未倾斜)
        self.R_WB = np.eye(3)

    def update_orientation(self, rotation_matrix):
        """当球体发生旋转时，更新其在世界中的姿态"""
        self.R_WB = rotation_matrix

    def get_specific_force_body(self, a_world):
        """
        极其核心的物理转换：
        输入：世界坐标系下的绝对平移加速度 a_world
        输出：机体内部真实感受到的"比力" (Specific Force)，即 IMU 读数。
        公式: f_body = R_WB * (a_world - g_world)
        """
        # 1. 在世界系下，真实感受到的力场是加速度减去重力 (自由落体时感觉不到重力)
        kinematic_force_world = np.array(a_world) - self.gravity_world
        
        # 2. 将这个力场投影到当前球体倾斜的机体坐标系中
        f_body = self.R_WB.dot(kinematic_force_world)
        
        return f_body