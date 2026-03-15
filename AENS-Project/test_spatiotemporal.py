import time
from core.topological_stage import TopologicalStage
from core.spatiotemporal import AbsoluteSpacetimeUnit, MultiscaleSpacetimeSlicer, SpatiotemporalCache

def run_isolated_test():
    print("=== 🔬 启动多尺度时空与拓扑舞台联合测试 ===")
    
    # 1. 实例化三大核心组件
    stage = TopologicalStage()
    metronome = AbsoluteSpacetimeUnit()
    slicer = MultiscaleSpacetimeSlicer(stage)
    cache = SpatiotemporalCache()
    
    # 2. 模拟一场小规模的数据风暴 (外部客观流)
    # 智能体在 3 个物理步长内，看到了不同的东西
    simulated_physics_stream = [
        {"x": 1, "y": 1, "actors": ["SYM_墙", "SYM_空地"]},
        {"x": 1, "y": 2, "actors": ["SYM_墙", "SYM_怪兽"]},
        {"x": 1, "y": 3, "actors": ["SYM_门"]}
    ]
    
    # 设定尺度 k=1 (即容量 N = 2^1 = 2，每 2 帧折叠为一个宏观时空块)
    K_SCALE = 1 
    print(f"\n📏 设定认知尺度 k={K_SCALE} (系统将每 {2**K_SCALE} 帧客观输入折叠为 1 个拓扑剧本)")
    
    for frame in simulated_physics_stream:
        time.sleep(0.5) # 模拟真实物理时间流逝
        
        # 步骤 A: 对齐客观流与主观时钟
        base_slice = metronome.sync_baseline_tick(
            external_data_frame=frame["actors"], 
            abs_x=frame["x"], 
            abs_y=frame["y"]
        )
        print(f"\n📥 涌入基准切片: 坐标({frame['x']},{frame['y']}), 演员={frame['actors']}")
        
        # 步骤 B: 送入 k-尺度切片器
        extracted_results = slicer.process_stream(base_slice, k_scale=K_SCALE)
        
        # 步骤 C: 如果舞台发生了塌缩并吐出了剧本，立刻进行时空绑定！
        if extracted_results:
            for symbol, anchor_x, anchor_y, anchor_t in extracted_results:
                cache.bind_alignment(symbol, anchor_x, anchor_y, anchor_t)
                
    # 步骤 D: 测试缓存的自动消散机制
    print("\n⏳ 物理世界时间快进 3 秒...")
    time.sleep(3)
    cache.flush_cache(current_time=time.time(), expiration_time=2.0)
    
    print("\n✅ 联合测试完美收官！")

if __name__ == "__main__":
    run_isolated_test()