# Step 6 build notes

## 目标
把 `surface / bulk` 两层推进成**多层径向带组织结构**，让组织层不再只是“表层 vs 内层”，而是形成更像软组织分层支撑的径向网络。

## 本步改动
1. 扩展 `TissueReference`，加入多层径向带信息：
   - `radial_band_index`
   - `radial_band_mean_rest_radius`
   - `radial_band_rest_offset`
   - `radial_band_bounds`
   - `radial_band_counts`
2. `build_tissue_reference()` 现在可以按参考半径自动分配多个径向带
3. `foam_network.py` 从两层 memory 升级为：
   - 多层径向带记忆
   - 相邻层带间距保持
   - 外层曲率平滑保留
4. `engine/main_loop.py` 支持：
   - `tissue_radial_bands`
   - `tissue_band_interface_k`
5. 脚本扩展：
   - `run_gravity.py` 新增径向带参数
   - `run_reference_batch.py` 输出实际径向带数
   - `calibrate_reference.py` 支持扫描 `radial_bands` 与 `band_interface_k`
6. 新增径向带测试

## 当前思想
- 不做独立实体壳
- 不把球体钉死成刚体球壳
- 让组织层在半径方向拥有**多层软分区**
- 每层保持自己的相对层位，同时保持相邻层间距
- 这样球体在重力下的变形会更像“有厚度的软组织”，而不只是表皮撑着内部

## 下一步建议
1. 给不同径向带引入不同材料参数（例如外层更抗剪、内层更耗散）
2. 从局部平均边长升级到真正的局部体积 proxy
3. 加入旋转 / 冲击时的层带模态诊断
4. 开始提取最小机械读出通道，准备未来接神经层
