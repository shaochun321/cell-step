# Cell Sphere Core — Step 12

This package advances the project from Step 11 toward a **coarse active homeostasis layer**.

## Main additions in Step 12
- Added `tissue/homeostasis.py`.
- Introduced a coarse **active homeostasis** loop with:
  - per-band energy reserve,
  - osmotic support drive,
  - recovery drive toward the reference sphere,
  - cumulative energy-use diagnostics.
- Added `homeostasis_config` and `homeostasis_diagnostics` to every gravity summary.
- Added CLI switches so the layer can be enabled, disabled, or tuned from `scripts/run_gravity.py`.
- Added `tests/test_step12_homeostasis.py`.

## Most useful commands
```bash
pip install -e .
python scripts/run_gravity.py --num-cells 300
python scripts/run_gravity.py --num-cells 3150 --t-end 0.2 --dt 0.0005 --max-steps 400
python scripts/run_gravity.py --num-cells 3150 --disable-active-homeostasis --t-end 0.2 --dt 0.0005 --max-steps 400
python scripts/run_reference_batch.py --counts 100,300,500,800
python scripts/calibrate_reference.py --counts 100,300,500
python scripts/run_test_bundle.py
```

## Current position
Step 12 does **not** replace the structural mechanics path. It adds a first coarse active-maintenance layer that can later serve as the basis for energy-limited recovery and future vestibular / body-interface modules.

With the packaged default settings, the active homeostasis layer is already slightly helpful at large N, but still needs calibration if you want it to help small N as well.


## Step 13 highlights

- gated active homeostasis with hysteresis and stress-relaxation memory
- neural-ready mechanical sensor interface and exported `sensor_trace.json`
- three-layer positioning written to `THREE_LAYER_POSITIONING.md`


## Step 15 highlights

- adds `motion_state_trace.json` as a low-dimensional process-state layer on top of Step 14 node output
- classifies floating protocol samples into `static`, `translation`, `rotation`, or `mixed`
- keeps `sensor_nodes.jsonl` for detailed mechanics while exposing three summary channels: force magnitude, static state, and motion state
- adds `scripts/run_step15_protocol.py` and `scripts/analyze_process_state.py`
