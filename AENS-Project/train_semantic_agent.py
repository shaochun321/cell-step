import tkinter as tk
import threading
import time
import random

from core.cyber_embodiment import ScreenRetina, MotorCortex
from core.topological_stage import TopologicalStage
from core.spatiotemporal import AbsoluteSpacetimeUnit, MultiscaleSpacetimeSlicer
from core.memory_manager import MemoryManager

def run_semantic_agent():
    print("=== 🧠 启动 AGI 语义级具身认知闭环 (Semantic Embodiment) ===\n")
    
    # 1. 建立高阶语义沙盒
    root = tk.Tk()
    root.title("AENS 语义理解沙盒")
    root.geometry("800x600")
    root.attributes("-topmost", True)
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - 400
    y = (root.winfo_screenheight() // 2) - 300
    root.geometry(f'800x600+{x}+{y}')

    # 宇宙法则引擎：决定当前环境是陷阱还是能量
    env_states = [
        {"text": "【能量核心】", "bg": "green", "fg": "white", "reward_if_click": 10, "reward_if_stay": 0},
        {"text": "【致命陷阱】", "bg": "red", "fg": "yellow", "reward_if_click": -10, "reward_if_stay": 0}
    ]
    
    sandbox_state = {"current": None, "action_taken": None}

    def on_button_click():
        sandbox_state["action_taken"] = "CLICK"

    # 使用超大号字体，确保 OCR 绝对能看清
    display_label = tk.Button(root, text="等待宇宙刷新...", font=("黑体", 48, "bold"), command=on_button_click)
    display_label.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)

    # 2. 启动 AI 的意识线程
    def ai_mind_thread():
        time.sleep(2)
        
        retina = ScreenRetina()
        motor = MotorCortex()
        stage = TopologicalStage()
        metronome = AbsoluteSpacetimeUnit()
        slicer = MultiscaleSpacetimeSlicer(stage)
        local_memory = MemoryManager()
        
        q_table = {}
        topo_visits = {}
        grammar_rules = set()
        
        # 简化动作空间，只保留绝对的“动”与“静”
        action_space = ["ACT_STAY", "ACT_CLICK_CENTER"]
        
        print("\n🌌 [系统纪元] 开始 15 次语义生存演化...")
        
        for ep in range(1, 16):
            print(f"\n--- 第 {ep} 次语义试炼 ---")
            
            # 刷新宇宙状态
            sandbox_state["current"] = random.choice(env_states)
            sandbox_state["action_taken"] = "STAY" # 默认发呆
            
            display_label.config(
                text=sandbox_state["current"]["text"], 
                bg=sandbox_state["current"]["bg"], 
                fg=sandbox_state["current"]["fg"]
            )
            time.sleep(1.5) # 给视觉皮层留出对焦和 OCR 识别的时间
            
            # 1. 视网膜捕捉语义
            current_sight = retina.perceive_fovea()
            print(f"👀 视网膜解析出语义符号: 【{current_sight}】")
            
            # 2. 意识推演
            epsilon = max(0.05, 0.9 - ep * 0.1) # 探索率衰减
            best_action = random.choice(action_space)
            best_val = -999.0
            final_hash = None
            
            if random.random() > epsilon:
                print("   🧠 [理性推演] 大脑根据文字语义预测拓扑结局...")
                for a in action_space:
                    sim_actors = [current_sight, f"{a}_t1"]
                    slice_data = metronome.sync_baseline_tick(sim_actors)
                    res = slicer.process_stream(slice_data, k_scale=0)
                    
                    if res:
                        sim_hash = res[0][0]
                        val = q_table.get(sim_hash, 0.0)
                        if val > best_val:
                            best_val = val
                            best_action = a
                            final_hash = sim_hash
                print(f"   ⚖️ 潜意识锁定最优解: {best_action} (预期价值: {best_val:.2f})")
            else:
                print("   🎲 [好奇试探] 随机测试该文字背后的物理法则...")
                best_action = random.choice(action_space)
                sim_actors = [current_sight, f"{best_action}_t1"]
                slice_data = metronome.sync_baseline_tick(sim_actors)
                res = slicer.process_stream(slice_data, k_scale=0)
                if res: final_hash = res[0][0]

            if final_hash:
                topo_visits[final_hash] = topo_visits.get(final_hash, 0) + 1
            
            # 3. 物理执行
            print(f"   🦾 运动皮层执行: {best_action}")
            if best_action == "ACT_CLICK_CENTER":
                motor.execute_action(best_action)
            time.sleep(0.5) # 等待环境计算因果
            
            # 4. 捕获奖励，建立语义铁律
            # 计算因果报应
            if sandbox_state["action_taken"] == "CLICK":
                reward = sandbox_state["current"]["reward_if_click"]
                if reward > 0: print("   ✨ [能量注入] 吞噬能量核心！环境给予 +10")
                else: print("   💥 [致命打击] 误触系统陷阱！环境给予 -10")
            else:
                reward = sandbox_state["current"]["reward_if_stay"]
                print("   🛡️ [安全静默] 保持发呆，未触发环境因果。")

            # 梦境更新 Q-table
            if final_hash:
                old_q = q_table.get(final_hash, 0.0)
                q_table[final_hash] = old_q + 0.5 * (reward - old_q)
                
                # 固化文法
                if reward > 0:
                    grammar_rules.add(f"[{final_hash}] ==(导致)==> [REL_能量 (+10)]")
                elif reward < 0:
                    grammar_rules.add(f"[{final_hash}] ==(导致)==> [REL_死亡 (-10)]")
                    
        print("\n🌙 语义生存演化结束，正在将【语义因果灵魂】刻录至硬盘...")
        local_memory.save_daily_snapshot(
            day=101, # 语义觉醒纪元
            symbols={}, grammar=grammar_rules, q_table=q_table, topological_map=topo_visits
        )
        print("\n✅ 第 101 天灵魂固化完成！2秒后关闭。")
        time.sleep(2)
        root.quit()

    threading.Thread(target=ai_mind_thread, daemon=True).start()
    root.mainloop()

if __name__ == "__main__":
    run_semantic_agent()