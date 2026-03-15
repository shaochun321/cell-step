from environments.physics_universe import PhysicsUniverse
# 修正：物理学家大脑 (WorldModelAgent) 稳稳地坐在 core 核心舱内！
from core.world_model import WorldModelAgent 

def run_newton_simulation():
    print("=== 🍎 启动连续物理宇宙测试 ===")
    universe = PhysicsUniverse()
    physicist_brain = WorldModelAgent()
    
    # 1. 观测前 3 秒的下坠轨迹 (客观世界输入)
    for t in range(1, 4):
        x, y = universe.get_ball_position(t)
        physicist_brain.observe(t, x, y)
        
    # 2. 夜晚做梦，提取牛顿定律 (核心大脑推演)
    success = physicist_brain.abstract_math_laws()
    
    # 3. 瞬间计算并移动到落点 (具身执行)
    if success:
        physicist_brain.plan_and_act(universe.ground_y)

if __name__ == "__main__":
    run_newton_simulation()