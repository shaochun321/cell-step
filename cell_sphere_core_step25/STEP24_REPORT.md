# Step 24

## Theme
推进 Step 23 的接口束族群拓扑与通道响应版图，形成**通道响应随时间的传播轨迹与衰减图谱**。

## Principle
- 细胞球继续只做物理响应，不做识别或认知判断。
- 接口层继续只做物理转导，不做语义分类。
- 外部程序读取 `interface_temporal_trace.json`，对其做统计、比较和区分。

## New outputs
- `interface_temporal_trace.json`
- `summary.json -> interface_temporal_diagnostics`

## New code
- `src/cell_sphere_core/analysis/interface_temporal.py`
- `scripts/run_step24_protocol.py`
- `scripts/analyze_interface_temporal.py`
- `tests/test_step24_temporal.py`
- `tests/test_step24_scripts.py`

## What is measured
For each channel track and each family:
- shell response profile over time
- outer/inner attenuation ratio
- attenuation index
- peak shell index
- centroid shell index
- transfer and bandwidth attenuation maps

## External reading examples
- translation: axial-polar family response dominates swirl-circulation family response
- rotation: swirl-circulation family response dominates axial-polar family response
- translation sign: x-axis polarity balance flips between positive and negative protocols
- rotation sign: signed circulation flips between positive and negative protocols
