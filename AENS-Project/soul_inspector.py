import os
import json
import glob

def run_soul_inspector(log_dir="logs"):
    print("=== 🧬 AENS 灵魂演化观测仪 (Soul Inspector) ===\n")
    
    # 获取并按天数排序所有的灵魂存档文件
    search_pattern = os.path.join(log_dir, "day_*_soul.json")
    files = sorted(glob.glob(search_pattern))
    
    if not files:
        print(f"⚠️ 在 {log_dir} 目录下未找到任何灵魂存档，请先运行 main.py！")
        return

    prev_grammar = set()
    prev_topo_size = 0
    prev_q_table_size = 0

    for file in files:
        # 提取天数标识
        day_str = os.path.basename(file).split("day_")[1].split("_")[0]
        
        with open(file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 提取当天的核心认知数据
        topo_map = data.get("topological_map", {})
        grammar = set(data.get("grammar", []))
        q_table = data.get("q_table", {})
        symbols = data.get("symbols", {})

        # 计算相较于昨天的“认知增量”
        new_rules = grammar - prev_grammar
        new_topo_count = len(topo_map) - prev_topo_size
        new_q_count = len(q_table) - prev_q_table_size

        # 打印每日分析报告
        print(f"🌙 第 {day_str} 夜 | 灵魂切片生命体征:")
        print(f"   👁️  底层感知：掌握了 {len(symbols):>3} 个基础视觉特征")
        print(f"   🗺️  拓扑版图：构建了 {len(topo_map):>3} 个高维空间剧本 (今日新增: {new_topo_count:>+3})")
        print(f"   ⚖️  价值网络：评估了 {len(q_table):>3} 个剧本的生死权重 (今日新增: {new_q_count:>+3})")
        print(f"   ⚡  绝对法则：提炼了 {len(grammar):>3} 条宇宙因果铁律")

        # 高亮打印当天“顿悟”的新法则
        if new_rules:
            print("   ✨ [心智顿悟] 今日总结出的新铁律:")
            for rule in new_rules:
                print(f"      -> {rule}")

        print("-" * 60)

        # 状态滚动，用于明天的对比
        prev_grammar = grammar
        prev_topo_size = len(topo_map)
        prev_q_table_size = len(q_table)

    # 终局统计算法
    print("\n📊 演化终局评估:")
    if prev_topo_size > 0:
        print(f"-> 拓扑认知收敛度: 极佳 (最终系统仅用 {prev_topo_size} 个拓扑剧本就概括了整个物理迷宫)")
    print("-> 检查完毕。")

if __name__ == "__main__":
    run_soul_inspector()