import time

class AbsoluteSpacetimeUnit:
    """绝对时空感知单元 (基准节拍器)"""
    def __init__(self):
        self.external_event_counter = 0 
        
    def sync_baseline_tick(self, external_data_frame, abs_x=0, abs_y=0):
        """流对齐：生成尺度 k=0 的基准时空切片，并附带当前的绝对空间坐标"""
        self.external_event_counter += 1
        current_hw_time = time.time()
        
        baseline_slice = {
            "ext_tick": self.external_event_counter,
            "int_tick": current_hw_time,
            "abs_x": abs_x,
            "abs_y": abs_y,
            "data": external_data_frame
        }
        return baseline_slice

class MultiscaleSpacetimeSlicer:
    """多尺度时空切片器 (k-Scale Slicer)"""
    def __init__(self, topological_stage):
        self.stage = topological_stage
        self.buffer = [] 
        
    def process_stream(self, baseline_slice, k_scale):
        """根据尺度 k 粗粒化数据，触发舞台演化"""
        N_capacity = 2 ** k_scale # k决定了切片的容量
        self.buffer.append(baseline_slice)
        
        # 记录此时空块结束时的绝对坐标 (作为整个时空块的锚点)
        anchor_x = baseline_slice["abs_x"]
        anchor_y = baseline_slice["abs_y"]
        anchor_t = baseline_slice["int_tick"]
        
        extracted_symbols = []
        
        # 当攒满一个宏观时空块时，触发塌缩！
        if len(self.buffer) >= N_capacity:
            actors_in_block = []
            for slice_data in self.buffer:
                actors_in_block.extend(slice_data["data"]) 
                
            # 将粗粒化后的全体演员推上舞台
            self.stage.input_signal(set(actors_in_block))
            self.stage.step_evolution()
            self.stage.step_evolution() # 演化两步确保强链接形成
            
            # 提取压缩后的宏观剧本符号
            symbol = self.stage.extract_symbol()
            if symbol:
                # 返回符号和此时的绝对时空锚点，供 Cache 绑定
                extracted_symbols.append((symbol, anchor_x, anchor_y, anchor_t))
            
            # 清空缓存与舞台，开启下一个周期
            self.stage.reset_stage()
            self.buffer = []
            
        return extracted_symbols

class SpatiotemporalCache:
    """瞬时绝对时空缓存区 (Episodic Buffer)"""
    def __init__(self):
        self.transient_alignment = {} 
        self.current_t = 0.0

    def bind_alignment(self, abstract_script_symbol, abs_x, abs_y, abs_t):
        """【神圣对齐】：将相对剧本锚定在当前的绝对坐标上"""
        self.current_t = abs_t
        self.transient_alignment[abstract_script_symbol] = {
            "abs_x": abs_x,
            "abs_y": abs_y,
            "abs_t": abs_t
        }
        print(f"   📍 [时空缓存] 瞬时对齐：剧本【{abstract_script_symbol}】 <==> 坐标 ({abs_x}, {abs_y})")

    def flush_cache(self, current_time, expiration_time=2.0):
        """擦除过期的时空锚点，保持泛化能力"""
        self.current_t = current_time
        expired_keys = [sym for sym, data in self.transient_alignment.items() 
                        if self.current_t - data["abs_t"] > expiration_time]
                
        for key in expired_keys:
            del self.transient_alignment[key]
            print(f"   💨 [时空消散] 剧本【{key}】的时空锚点已擦除。纯粹结构被保留。")