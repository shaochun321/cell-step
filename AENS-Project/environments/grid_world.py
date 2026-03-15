import torch
import numpy as np
import random

class GridWorld:
    """5x5 的物理迷宫环境 (The Grid World)"""
    
    def __init__(self, size=5):
        self.size = size
        self.reset()
        
    def reset(self):
        self.grid = np.zeros((self.size, self.size))
        # 死亡之墙，在 (2, 4) 处留了一个缝隙
        self.grid[2, 0:4] = 1 
        self.grid[4, 4] = 2   # 终极能量源
        self.agent_pos = [0, 0] # 出生点
        return self._get_obs()
        
    def _get_obs(self):
        """获取当前脚下位置的观测值"""
        x, y = self.agent_pos
        obs = torch.zeros(3)
        obs[int(self.grid[x, y])] = 1.0 + random.uniform(-0.05, 0.05)
        return obs
        
    def look_ahead(self, action):
        """传感器：提前看清前方的物理特征"""
        x, y = self.agent_pos
        if action == 0 and x > 0: x -= 1
        elif action == 1 and x < self.size - 1: x += 1
        elif action == 2 and y > 0: y -= 1
        elif action == 3 and y < self.size - 1: y += 1
        
        obs = torch.zeros(3)
        obs[int(self.grid[x, y])] = 1.0 + random.uniform(-0.05, 0.05)
        return obs, (x, y)
        
    def step(self, target_pos):
        """执行器：真正迈出脚步并承受物理反馈"""
        self.agent_pos = list(target_pos)
        cell_type = self.grid[target_pos[0], target_pos[1]]
        
        if cell_type == 1: 
            return -1.0, True   # 撞墙死亡
        elif cell_type == 2: 
            return 10.0, True   # 找到能量通关
        else: 
            return -0.05, False # 正常移动耗能