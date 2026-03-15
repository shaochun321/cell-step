# Step 14 completion report

## Scope completed
- Added node-level sensor export in `sensor_nodes.jsonl`
- Preserved compact summary export in `sensor_trace.json`
- Added floating protocol runner: `scripts/run_step14_protocol.py`
- Added configurable multipole analyzer: `scripts/analyze_multipole.py`
- Kept `scripts/analyze_vestibular.py` as a compatibility wrapper
- Updated gravity CLI so standard gravity runs still write `gravity_N<num>` subdirectories, while floating / vestibular runs keep the user-provided output directory
- Added Step 14 tests for node output, floating off-floor baseline, and translation vs rotation multipole separation

## New node-level fields
Each frame in `sensor_nodes.jsonl` now records:
- `reference_frame.origin`
- per-band `layers`
- per-node `pos_abs`, `pos_rel`
- spherical coordinates `r`, `polar`, `azimuthal`
- scalar fields `u_r`, `v_r`, `tangential_speed`, `accel_r`, `accel_tangential`, `force_density`, `gate`, `gate_signal`, `contact`

## Floating protocol sample
Generated under `outputs/step14_protocol_sample`.

### Translation active-window signature
Input: `floating_translation/sensor_nodes.jsonl`
Field: `v_r`
Band: `outer`
- `l1_over_l2`: **1.6870**
- `l2_over_l1`: **0.5928**

### Rotation active-window signature
Input: `floating_rotation/sensor_nodes.jsonl`
Field: `v_r`
Band: `outer`
- `l1_over_l2`: **0.2294**
- `l2_over_l1`: **4.3590**

This gives the intended separation:
- translation -> dipole-dominant
- rotation -> quadrupole-dominant

## Tests executed
Verified locally:
- `pytest tests/test_step14_outputs.py -q`
- `pytest tests/test_gravity.py -q`
- `pytest tests/test_batch.py -q`
- `pytest tests/test_step13_neural_ready.py -q`
- manual smoke run of `scripts/run_step14_protocol.py`
- manual smoke run of `scripts/analyze_multipole.py`
