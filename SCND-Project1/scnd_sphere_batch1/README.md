# SCND Sphere Batch 1

这是第一批可运行代码：

- 三维球体内部质点-弹簧物理
- 外部时间序列回放
- 体积物理场投影到同心球面
- 球面几何模态（dipole / quadrupole）统计
- 基础神经转导与 LIF 发放
- 结果记录与简单可视化

## 1. 安装

```bash
cd scnd_sphere_batch1
pip install -e .
```

## 2. 生成示例驱动

```bash
python scripts/generate_sample_replay.py --out data/replay/sample_mixed.csv
```

## 3. 运行回放实验

```bash
python scripts/run_replay.py --config configs/base.yaml
```

输出会写到：

- `outputs/run_batch1/summary.json`
- `outputs/run_batch1/arrays.npz`
- `outputs/run_batch1/mode_timeseries.png`
- `outputs/run_batch1/shell_feature_snapshot.png`

## 4. 当前模型边界

这是一个 **可运行的最小系统**，不是高保真连续介质求解器。
当前版本做了这些近似：

- 内部介质使用体积点云 + kNN 弹簧网络
- 压力/剪切等物理量是 proxy，不是严格 FEM 张量场
- 同心球面通过核插值读取局部场
- 神经层目前无层间递归连接，只有局部转导 + LIF
- SCND 高层（符号/惊奇/尺度策略）先保留接口，不在 batch 1 启用

## 5. 推荐的下一批

- 更稳的体积离散（tet mesh / XPBD / FEM）
- 球面图递归连接与 STDP
- 更硬的多尺度 coarse-graining
- expected information gain / surprise 模块
