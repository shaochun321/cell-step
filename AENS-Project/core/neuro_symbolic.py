import torch
import random
import uuid
import time
from core.topological_stage import TopologicalStage
from core.spatiotemporal import AbsoluteSpacetimeUnit, MultiscaleSpacetimeSlicer, SpatiotemporalCache

class NeuroSymbolicAgent:
    def __init__(self):
        self.symbols = {}       
        self.grammar_rules = set() 
        self.q_table = {}       
        self.topological_map_visits = {} 
        
        # ==========================================
        # 🧬 【基因库重构】：引入先验本能 (Innate Axioms)
        # ==========================================
        self.immutable_q_table = {} 
        # 【终极修复】：这里必须是字典 {}，以支持不同神经通道的独立追踪！
        self.symmetry_tracker = {}  
        self.innate_axioms = {
            "NOETHER_THEOREM": "时空平移对称性必定指向能量守恒/宇宙铁律"
        }
        # ==========================================

        self.stage = TopologicalStage()
        self.metronome = AbsoluteSpacetimeUnit()
        self.slicer = MultiscaleSpacetimeSlicer(self.stage)
        self.cache = SpatiotemporalCache()
        self.k_scale = 0 
        
        # 彗星尾迹与网格细胞
        self.working_memory = ["ACT_STAY", "SYM_BIRTH"] 
        self.short_term_trajectory = {} 

    def apply_noether_prior(self, current_macro_symbol, channel="main"):
        """🌌 【先天直觉】：多通道诺特定理嗅探"""
        if not current_macro_symbol: return
            
        if channel not in self.symmetry_tracker:
            self.symmetry_tracker[channel] = []
            
        tracker = self.symmetry_tracker[channel]
        tracker.append(current_macro_symbol)
        
        if len(tracker) > 3:
            tracker.pop(0)
            
        # 如果该神经通道内连续 3 次提取出相同的剧本
        if len(tracker) == 3 and len(set(tracker)) == 1:
            if current_macro_symbol not in self.immutable_q_table:
                self.immutable_q_table[current_macro_symbol] = 999.0
                print(f"\n   👁️‍🗨️ [先验本能唤醒] 诺特定理触发！(神经通道: {channel})")
                print(f"      -> 提取出绝对宇宙法则剧本: {current_macro_symbol}")
                print(f"      -> 基因锁定：跳过经验试错，直接赋予绝对估值 (Q=999.0)！\n")

    def get_q_value(self, macro_symbol):
        """获取价值时，ROM 基因优先于后天经验"""
        if macro_symbol in self.immutable_q_table:
            return self.immutable_q_table[macro_symbol]
        return self.q_table.get(macro_symbol, 0.0)

    def perceive_symbol(self, obs):
        for sym_id, k_vector in self.symbols.items():
            sim = torch.dot(obs, k_vector) / (torch.norm(obs) * torch.norm(k_vector) + 1e-8)
            if sim > 0.90: return sym_id 
            
        new_id = f"SYM_{str(uuid.uuid4())[:4]}"
        self.symbols[new_id] = obs.clone()
        return new_id

    def act(self, env, epsilon):
        best_action = random.randint(0, 3)
        best_val = -999.0
        final_macro_symbol = None
        final_pos = None
        final_raw = None
        
        for a in range(4):
            obs, pos = env.look_ahead(a)
            raw_actor = self.perceive_symbol(obs)
            
            action_sym = f"ACT_DIR_{a}"
            raw_sequence = self.working_memory + [action_sym, raw_actor]
            actors_on_stage = [f"{sym}_t{i}" for i, sym in enumerate(raw_sequence)]
            
            base_slice = self.metronome.sync_baseline_tick(actors_on_stage, abs_x=pos[0], abs_y=pos[1])
            extracted_results = self.slicer.process_stream(base_slice, k_scale=self.k_scale)
            
            macro_symbol = None
            if extracted_results:
                macro_symbol, anchor_x, anchor_y, anchor_t = extracted_results[0]
                self.cache.bind_alignment(macro_symbol, anchor_x, anchor_y, anchor_t)
            else:
                macro_symbol = raw_actor 
                
            if f"[{macro_symbol}] ==(导致)==> [REL_死亡 (FATAL)]" in self.grammar_rules:
                continue 
                
            topo_visits = self.topological_map_visits.get(macro_symbol, 0)
            curiosity_bonus = 2.0 / (topo_visits + 1)
            
            local_visits = self.short_term_trajectory.get(pos, 0)
            spatial_inhibition = 1.5 * local_visits 
            
            val = self.get_q_value(macro_symbol) + curiosity_bonus - spatial_inhibition
            
            if val > best_val:
                best_val, best_action = val, a
                final_macro_symbol = macro_symbol
                final_pos = pos
                final_raw = raw_actor
                
        if random.random() < epsilon or final_pos is None:
            best_action = random.randint(0, 3)
            obs, final_pos = env.look_ahead(best_action)
            final_raw = self.perceive_symbol(obs)
            
            action_sym = f"ACT_DIR_{best_action}"
            raw_sequence = self.working_memory + [action_sym, final_raw]
            actors_on_stage = [f"{sym}_t{i}" for i, sym in enumerate(raw_sequence)]
            
            slice_data = self.metronome.sync_baseline_tick(actors_on_stage, abs_x=final_pos[0], abs_y=final_pos[1])
            res = self.slicer.process_stream(slice_data, k_scale=0)
            if res:
                final_macro_symbol = res[0][0]
                self.cache.bind_alignment(final_macro_symbol, final_pos[0], final_pos[1], res[0][3])
            else:
                final_macro_symbol = final_raw

        if final_macro_symbol:
            self.topological_map_visits[final_macro_symbol] = self.topological_map_visits.get(final_macro_symbol, 0) + 1
            # 💡 【核心修改】：外部调用的默认通道，不影响多重宇宙的独立通道
            self.apply_noether_prior(final_macro_symbol, channel="Grid_Nerve")
            
        self.short_term_trajectory[final_pos] = self.short_term_trajectory.get(final_pos, 0) + 1
        
        self.working_memory.extend([f"ACT_DIR_{best_action}", final_raw])
        if len(self.working_memory) > 2:
            self.working_memory = self.working_memory[-2:] 
            
        self.cache.flush_cache(current_time=time.time())
        return final_macro_symbol, final_pos

    def dream_and_abstract_grammar(self, memory):
        for macro_sym, reward, done in memory:
            if macro_sym is None: continue
            
            if macro_sym in self.immutable_q_table:
                continue
                
            old_val = self.q_table.get(macro_sym, 0.0)
            self.q_table[macro_sym] = old_val + 0.3 * (reward - old_val)
            if reward <= -1.0:
                rule = f"[{macro_sym}] ==(导致)==> [REL_死亡 (FATAL)]"
                if rule not in self.grammar_rules:
                    self.grammar_rules.add(rule)
            elif reward >= 10.0:
                rule = f"[{macro_sym}] ==(导致)==> [REL_希望 (ENERGY)]"
                if rule not in self.grammar_rules:
                    self.grammar_rules.add(rule)