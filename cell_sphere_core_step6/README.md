# cell_sphere_core — Step 6

这一版继续沿着“先做物理可信的细胞群球体”推进，重点把组织层从 **surface / bulk 两层** 推进到 **多层径向带组织结构**。

## 本版新增

### 1. 多层径向带参考态 `TissueReference`
除了 Step 5 的表层邻接和局部平均边长，现在还为每个 cell 保存：

- 所属径向带 `radial_band_index`
- 所属径向带的参考平均半径 `radial_band_mean_rest_radius`
- 相对本层参考位置的偏移 `radial_band_rest_offset`
- 各层带边界 `radial_band_bounds`
- 各层带 cell 数量 `radial_band_counts`

这样组织层就不再只是“外层 / 内层”，而是可以表达多个径向组织分区。

### 2. 泡沫网络组织规则升级为多层径向带
`foam_network.py` 现在包含四类规则：

- **local crowding pressure**
  - 维持局部拥挤 / 稀疏平衡
- **surface curvature smoothing**
  - 抑制表层凹坑、尖刺和壳层起皱
- **multi-band radial memory**
  - 每个径向带保持自己的相对层位，而不是只分 shell / bulk
- **adjacent-band spacing**
  - 保持相邻径向带间距，避免整个厚度层级挤塌成一层

### 3. 新的组织参数
`run_gravity.py` 新增：

- `--tissue-radial-bands`
- `--tissue-band-interface-k`

`calibrate_reference.py` 新增：

- `--radial-bands-grid`
- `--band-interface-grid`

## 推荐起步命令

```bash
pip install -e .
python scripts/run_gravity.py --num-cells 100
python scripts/run_reference_batch.py --counts 100,300,500,800
python scripts/calibrate_reference.py --counts 100,300,500
```

## 对照实验

比较“没有泡沫组织层”和“多层径向带组织层”：

```bash
python scripts/run_gravity.py --num-cells 300 --disable-foam-tissue
python scripts/run_gravity.py --num-cells 300 --tissue-radial-bands 4 --tissue-band-interface-k 24
```

## 目前定位

这一版仍然不是最终软组织模型，但已经比 Step 5 更接近“有厚度的软组织泡沫网络”：

- 不只是外层撑住内部
- 不只是全局球面回弹
- 而是在半径方向形成多个软层带
- 每层都有自己的参考位置和相邻层关系

这正适合作为下一步继续往“不同层带拥有不同材料属性”推进的基底。
