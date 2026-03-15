import torch
from environments.grid_world import GridWorld
from core.neuro_symbolic import NeuroSymbolicAgent
from core.memory_manager import MemoryManager

def resume_from_soul():
    print("=== 🌟 启动还魂仪式：满级 AGI 降临 ===")
    
    env = GridWorld(size=5)
    agent = NeuroSymbolicAgent()
    memory = MemoryManager()
    
    # 1. 读取第 15 天的灵魂切片
    soul_data = memory.load_daily_snapshot(15)
    if not soul_data: 
        return
        
    # 2. 重新注魂 (将 JSON 数据还原为 PyTorch 张量和 Python 集合)
    agent.symbols = {k: torch.tensor(v) for k, v in soul_data['symbols'].items()}
    agent.grammar_rules = set(soul_data['grammar'])
    agent.q_table = soul_data['q_table']
    
    # 将坐标字符串 "x,y" 还原为 Python 的元组 (x, y)
    agent.cognitive_map_visits = {}
    for k, v in soul_data['cognitive_map'].items():
        x, y = map(int, k.split(','))
        agent.cognitive_map_visits[(x, y)] = v
        
    print("\n🧠 [注魂完成] 系统已直接加载第 15 天的绝对理性和上帝视角地图！")
    print(f"   -> 当前掌握语法：{agent.grammar_rules}")
    
    # 3. 开始降维打击！(探索欲设为 0，完全靠理性行动)
    env.reset()
    epsilon = 0.0 
    done = False
    step = 0
    
    print("\n🏃 [行动开始] 满级智能体正在速通迷宫...")
    while not done and step < 20:
        target_sym, target_pos = agent.act(env, epsilon)
        reward, done = env.step(target_pos)
        print(f"   -> 步数 {step+1:02d}: 移动至坐标 {target_pos}, 视野识别出【{target_sym}】")
        step += 1
        
    if reward > 5:
        print(f"\n🏆 【降维打击成功】 毫无悬念！智能体犹如开了全图视野，仅用 {step} 步避开所有陷阱，直达能量源！")
    else:
        print("\n💀 发生了意外...")

if __name__ == "__main__":
    resume_from_soul()