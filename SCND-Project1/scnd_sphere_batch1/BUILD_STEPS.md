# Batch 1 build steps

## Step 1
Create the repository and copy the directory layout exactly.

## Step 2
Paste `pyproject.toml` and `README.md`.

## Step 3
Paste all files under `src/scnd_sphere/core/` and `src/scnd_sphere/drives/`.
These define the time system, input schema, and replay loader.

## Step 4
Paste all files under `src/scnd_sphere/bulk/`.
This gives you the mechanics-only sphere.

## Step 5
Paste all files under `src/scnd_sphere/shells/` and `src/scnd_sphere/fields/`.
This gives you concentric shell geometry and volume-to-shell projection.

## Step 6
Paste all files under `src/scnd_sphere/neural/`.
This gives you the mechanotransduction + LIF stage.

## Step 7
Paste `src/scnd_sphere/main.py`, the scripts, and `configs/base.yaml`.
Then generate the sample drive:

```bash
python scripts/generate_sample_replay.py --out data/replay/sample_mixed.csv
```

## Step 8
Run the baseline replay:

```bash
python scripts/run_replay.py --config configs/base.yaml
```

## Step 9
Verify these outputs exist:

- `outputs/run_batch1/summary.json`
- `outputs/run_batch1/arrays.npz`
- `outputs/run_batch1/mode_timeseries.png`
- `outputs/run_batch1/shell_feature_snapshot.png`

## Step 10
Run tests:

```bash
pytest -q
```
