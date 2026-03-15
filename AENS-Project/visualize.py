import pygame
import torch
import sys
import time
from environments.grid_world import GridWorld
from core.neuro_symbolic import NeuroSymbolicAgent
from core.memory_manager import MemoryManager

def run_topological_visualization():
    print("=== 🌟 加载拓扑觉醒版 AGI 灵魂 ===")
    env = GridWorld(size=5)
    agent = NeuroSymbolicAgent()
    memory = MemoryManager()
    
    soul_data = memory.load_daily_snapshot(15) # 加载你刚刚跑出的第 15 天神迹！
    if not soul_data: return
        
    agent.symbols = {k: torch.tensor(v) for k, v in soul_data['symbols'].items()}
    agent.grammar_rules = set(soul_data['grammar'])
    agent.q_table = soul_data['q_table']
    agent.topological_map_visits = soul_data['topological_map']
        
    env.reset()
    agent.short_term_trajectory.clear() # 清空网格细胞
    epsilon = 0.0 # 绝对理性
    done = False

    pygame.init()
    CELL_SIZE = 100
    screen = pygame.display.set_mode((500, 500))
    pygame.display.set_caption("AENS 拓扑空间观测舱")
    
    COLOR_BG = (30, 30, 30)
    COLOR_WALL = (220, 50, 50)
    COLOR_ENERGY = (50, 220, 100)
    COLOR_AGENT = (50, 150, 255)

    clock = pygame.time.Clock()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

        screen.fill(COLOR_BG)
        for x in range(5):
            for y in range(5):
                rect = pygame.Rect(y * CELL_SIZE, x * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                if env.grid[x, y] == 1: pygame.draw.rect(screen, COLOR_WALL, rect)
                elif env.grid[x, y] == 2: pygame.draw.rect(screen, COLOR_ENERGY, rect)
                pygame.draw.rect(screen, (60,60,60), rect, 1)

        agent_x, agent_y = env.agent_pos
        center = (agent_y * CELL_SIZE + 50, agent_x * CELL_SIZE + 50)
        pygame.draw.circle(screen, COLOR_AGENT, center, 33)
        pygame.display.flip()

        if not done:
            pygame.time.delay(400) # 每步停顿0.4秒
            macro_sym, target_pos = agent.act(env, epsilon)
            reward, done = env.step(target_pos)
            print(f"👣 走到坐标 {target_pos} | 脑内激发的拓扑剧本: {macro_sym}")
        
        clock.tick(60)

if __name__ == "__main__":
    run_topological_visualization()