import os
import json
import torch

class MemoryManager:
    """拓扑时代的工作记忆管理器 (Topological Hippocampus) - 包含 ROM 支持"""
    
    def __init__(self, base_path=None):
        if base_path is None:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            self.base_path = os.path.join(current_dir, '..', 'logs')
        else:
            self.base_path = base_path
            
        if not os.path.exists(self.base_path):
            os.makedirs(self.base_path)

    def save_daily_snapshot(self, day, symbols, grammar, q_table, topological_map, immutable_q_table=None):
        """将每天睡前的拓扑认知状态和先验直觉写入本地硬盘"""
        serializable_symbols = {}
        for k, v in symbols.items():
            if isinstance(v, torch.Tensor):
                serializable_symbols[k] = v.tolist()
            else:
                serializable_symbols[k] = v
                
        data = {
            "symbols": serializable_symbols,
            "grammar": list(grammar),
            "q_table": q_table,
            "topological_map": topological_map if topological_map else {},
            # 🧬 将诺特定理等先验本能发现的绝对法则单独隔离保存！
            "immutable_rom": immutable_q_table if immutable_q_table else {}
        }
        
        file_path = os.path.join(self.base_path, f"day_{day:02d}_soul.json")
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
            
        print(f"   💾 [灵魂固化] 第 {day:02d} 天的拓扑记忆已写入：【day_{day:02d}_soul.json】 (包含 ROM 基因)")