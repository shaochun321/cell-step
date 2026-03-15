from core.memory_manager import MemoryManager
import threading
import time
from core.neuro_symbolic import NeuroSymbolicAgent

def run_multiverse():
    print("=== 🌌 启动 AENS 多重宇宙并发枢纽 (Multiverse Hub) ===\n")
    
    central_brain = NeuroSymbolicAgent()
    consciousness_lock = threading.Lock() 

    def thread_physics_universe():
        print("   -> [启动] 牛顿物理观测舱 (模拟自由落体观测)...")
        time.sleep(1)
        for t in range(5):
            time.sleep(1)
            with consciousness_lock:
                # 【修复1】：去掉 t 变量。匀速坠落的本质特征是不变的！
                raw_sym = "SYM_PHYSICS_VECTOR_DROP_STEADY" 
                slice_data = central_brain.metronome.sync_baseline_tick([raw_sym, "ACT_OBSERVE"])
                res = central_brain.slicer.process_stream(slice_data, k_scale=0)
                if res:
                    # 【修复2】：指定这是视觉通道传来的信号
                    central_brain.apply_noether_prior(res[0][0], channel="Optic_Nerve")

    def thread_cyber_stream():
        print("   -> [启动] 赛博数据流拦截器 (监听攻击)...")
        time.sleep(1.5)
        for t in range(4):
            time.sleep(1.2)
            with consciousness_lock:
                log_sym = "SYM_IP_114_PORT_SCAN_ATTACK"
                slice_data = central_brain.metronome.sync_baseline_tick([log_sym, "ACT_LISTEN"])
                res = central_brain.slicer.process_stream(slice_data, k_scale=0)
                if res:
                    # 【修复2】：指定这是赛博网络通道
                    central_brain.apply_noether_prior(res[0][0], channel="Cyber_Nerve")

    def thread_desktop_embodiment():
        print("   -> [启动] 数字肉身视网膜 (看着桌面发呆)...")
        time.sleep(2)
        for t in range(5):
            time.sleep(0.8)
            with consciousness_lock:
                slice_data = central_brain.metronome.sync_baseline_tick(["SYM_DESKTOP_IDLE", "ACT_STAY"])
                res = central_brain.slicer.process_stream(slice_data, k_scale=0)
                if res:
                    # 【修复2】：指定这是运动直觉通道
                    central_brain.apply_noether_prior(res[0][0], channel="Motor_Nerve")

    t1 = threading.Thread(target=thread_physics_universe)
    t2 = threading.Thread(target=thread_cyber_stream)
    t3 = threading.Thread(target=thread_desktop_embodiment)
    
    t1.start()
    t2.start()
    t3.start()
    
    t1.join()
    t2.join()
    t3.join()
    
    print("\n✅ 多重宇宙并发测试结束！")
    print(f"📊 中央大脑最终提取了 {len(central_brain.immutable_q_table)} 条【绝对宇宙法则 (ROM)】！")
    print(f"📊 中央大脑最终提取了 {len(central_brain.immutable_q_table)} 条【绝对宇宙法则 (ROM)】！")
    
    # ==========================================
    # 💾 固化多重宇宙的记忆
    # ==========================================
    print("\n🌙 多重宇宙观测结束，正在将【绝对真理】刻录至底层基因库...")
    local_memory = MemoryManager()
    
    # 我们用 day=100 作为“多重宇宙顿悟”的纪元
    local_memory.save_daily_snapshot(
        day=100, 
        symbols=central_brain.symbols,
        grammar=central_brain.grammar_rules,
        q_table=central_brain.q_table,
        topological_map=central_brain.topological_map_visits,
        immutable_q_table=central_brain.immutable_q_table # 核心！把不可篡改的真理写进去
    )
    print("✅ 刻录完成！请前往 logs 文件夹查看 day_100_soul.json")

if __name__ == "__main__":
    run_multiverse()

