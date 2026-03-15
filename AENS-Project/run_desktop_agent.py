import tkinter as tk
import threading
import time

from core.cyber_embodiment import ScreenRetina, MotorCortex
from core.topological_stage import TopologicalStage
from core.spatiotemporal import AbsoluteSpacetimeUnit, MultiscaleSpacetimeSlicer
from core.memory_manager import MemoryManager

def run_expert_agent():
    print("=== 🕶️ 启动 AGI 专家执行模式 (读取 day_99 灵魂) ===\n")
    
    # 1. 建立物理靶场
    root = tk.Tk()
    root.title("AENS 专家测试沙盒")
    root.geometry("800x600")
    root.attributes("-topmost", True)
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - 400
    y = (root.winfo_screenheight() // 2) - 300
    root.geometry(f'800x600+{x}+{y}')

    sandbox_state = {"color": "RED", "reward": 0}

    def on_button_click():
        sandbox_state["color"] = "GREEN"
        sandbox_state["reward"] = 10
        btn.config(bg="green", text="能量源已被提取！")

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
        
        # 💾 【核心跨越】：唤醒沉睡的灵魂！
        local_memory = MemoryManager()
        print("\n📥 正在从硬盘深处加载手眼协同记忆 (day_99_soul.json)...")
        # 直接读取第 99 天的存档！
        # 这里为了简化读取逻辑，我们直接去读文件，真实工程里可以在 memory_manager 加个 load 接口
        import os, json
        soul_file = os.path.join(local_memory.base_path, "day_99_soul.json")
        if not os.path.exists(soul_file):
            print("❌ 找不到灵魂存档！请先运行 train_embodiment.py！")
            return
            
        with open(soul_file, 'r', encoding='utf-8') as f:
            soul_data = json.load(f)
            
        q_table = soul_data.get("q_table", {})
        topo_visits = soul_data.get("topological_map", {})
        print(f"✅ 灵魂加载成功！系统继承了 {len(q_table)} 个高维拓扑价值评估。")
        
        action_space = ["ACT_STAY", "ACT_TYPE_A", "ACT_CLICK_CENTER"]
        
        print("\n🕶️ [专家模式] 探索率已锁定为 0.0 (绝对理性)，准备执行任务...")
        
        # 让它连续演示 3 次它的肌肉记忆
        for test_run in range(1, 4):
            print(f"\n--- 执行批次 {test_run} ---")
            
            if sandbox_state["color"] == "GREEN":
                sandbox_state["color"] = "RED"
                sandbox_state["reward"] = 0
                btn.config(bg="red", text="巨大目标：点击我！")
                time.sleep(1)
            
            current_sight = f"SYM_SIGHT_{sandbox_state['color']}_t0"
            print(f"👀 视网膜看到: {current_sight}")
            
            # 🧠 纯粹的理性推演，没有任何 random!
            best_action = "ACT_STAY"
            best_val = -999.0
            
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
            
            print(f"   🧠 [潜意识调取] 最优解已锁定: {best_action} (预估价值: {best_val:.2f})")
            print(f"   🦾 运动皮层执行物理动作...")
            motor.execute_action(best_action)
            time.sleep(1) 
                    
        print("\n✅ 专家执行演示完毕！智能体已证明其具身自动化能力。2秒后关闭。")
        time.sleep(2)
        root.quit()

    threading.Thread(target=ai_mind_thread, daemon=True).start()
    root.mainloop()

if __name__ == "__main__":
    run_expert_agent()