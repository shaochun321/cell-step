import tkinter as tk
import threading
import time
import random

from core.cyber_embodiment import ScreenRetina, MotorCortex
from core.topological_stage import TopologicalStage
from core.spatiotemporal import AbsoluteSpacetimeUnit, MultiscaleSpacetimeSlicer
from core.memory_manager import MemoryManager

def run_autonomous_embodiment():
    print("=== 🤖 启动 AGI 自主具身进化 (防失焦完整版) ===\n")
    
    # 1. 建立物理靶场 (放大并强制置顶，防止鼠标点歪)
    root = tk.Tk()
    root.title("AENS 自主打靶沙盒")
    root.geometry("800x600") # 【修复1】：将靶场放大，填满屏幕中心
    root.attributes("-topmost", True) # 【修复2】：强制窗口置顶，防止点击到后面的终端
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - 400
    y = (root.winfo_screenheight() // 2) - 300
    root.geometry(f'800x600+{x}+{y}')

    sandbox_state = {"color": "RED", "reward": 0}

    def on_button_click():
        sandbox_state["color"] = "GREEN"
        sandbox_state["reward"] = 10
        btn.config(bg="green", text="能量源已被提取！")
        print("\n   🎯 [物理世界反馈] 按钮被精准击中！！")

    btn = tk.Button(root, text="巨大目标：点击我！", bg="red", font=("Arial", 24), command=on_button_click)
    btn.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)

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
        action_space = ["ACT_STAY", "ACT_TYPE_A", "ACT_CLICK_CENTER"]
        
        print("\n🌌 [系统纪元] 开始 10 次手眼协同演化迭代...")
        
        for ep in range(1, 11):
            print(f"\n--- 第 {ep} 次觉醒 ---")
            
            if sandbox_state["color"] == "GREEN":
                print("   🔋 当前环境已处于能量状态，重置宇宙...")
                sandbox_state["color"] = "RED"
                sandbox_state["reward"] = 0
                btn.config(bg="red", text="巨大目标：点击我！")
                time.sleep(1)
            
            current_sight = f"SYM_SIGHT_{sandbox_state['color']}_t0"
            print(f"👀 视网膜状态: {current_sight}")
            
            epsilon = max(0.05, 0.8 - ep * 0.15) 
            best_action = random.choice(action_space)
            best_val = -999.0
            final_hash = None
            
            if random.random() > epsilon:
                print("   🧠 [理性主导] 大脑开始推演可能的手眼拓扑剧本...")
                val_logs = []
                for a in action_space:
                    sim_actors = [current_sight, f"{a}_t1"]
                    slice_data = metronome.sync_baseline_tick(sim_actors)
                    res = slicer.process_stream(slice_data, k_scale=0)
                    
                    if res:
                        sim_hash = res[0][0]
                        visits = topo_visits.get(sim_hash, 0)
                        curiosity = 2.0 / (visits + 1)
                        val = q_table.get(sim_hash, 0.0) + curiosity
                        val_logs.append(f"{a}: {val:.2f}") # 【修复3】：记录潜意识估值
                        
                        if val > best_val:
                            best_val = val
                            best_action = a
                            final_hash = sim_hash
                # 【修复3】：打印出它的内心评估，彻底破除“只会打A”的错觉
                print(f"   📊 [潜意识估值] {', '.join(val_logs)}") 
            else:
                print("   🎲 [好奇心主导] 随机探索物理法则...")
                best_action = random.choice(action_space)
                sim_actors = [current_sight, f"{best_action}_t1"]
                slice_data = metronome.sync_baseline_tick(sim_actors)
                res = slicer.process_stream(slice_data, k_scale=0)
                if res: final_hash = res[0][0]

            if final_hash:
                topo_visits[final_hash] = topo_visits.get(final_hash, 0) + 1
            
            print(f"   🦾 运动皮层最终执行: {best_action}")
            motor.execute_action(best_action)
            time.sleep(0.5) 
            
            reward = sandbox_state["reward"]
            if final_hash:
                old_q = q_table.get(final_hash, 0.0)
                q_table[final_hash] = old_q + 0.5 * (reward - old_q) 
                
                if reward > 0:
                    rule = f"[{final_hash}] ==(导致)==> [REL_能量 (+10)]"
                    if rule not in grammar_rules:
                        grammar_rules.add(rule)
                        print(f"   ✨ [大彻大悟] 建立强因果法则: {rule}")
                else:
                    print(f"   🌫️ [无效试错] 剧本 {final_hash[:15]}... 未带来任何能量改变。")
                    
        print("\n🌙 具身打靶演化结束，准备将【手眼协同灵魂】刻录到硬盘...")
        local_memory.save_daily_snapshot(
            day=99, 
            symbols={}, 
            grammar=grammar_rules,
            q_table=q_table,
            topological_map=topo_visits
        )
        print("\n✅ 10次迭代完成！你的数字生命已掌握自主控制权，灵魂已永久固化。2秒后关闭。")
        time.sleep(2)
        root.quit()

    threading.Thread(target=ai_mind_thread, daemon=True).start()
    root.mainloop()

if __name__ == "__main__":
    run_autonomous_embodiment()