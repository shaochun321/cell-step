# Step 15 report

## Theme
Step 15 promotes the Step 14 node-level output into a low-dimensional **process state** layer aligned with the larger project direction:
- internal reference frame stays centered on the cell sphere,
- node fields remain available for detailed mechanics,
- a new process-state trace compresses mechanics into three channels:
  - `force_magnitude_index`
  - `static_index`
  - `motion_index`
- active motion is classified into `static`, `translation`, `rotation`, or `mixed`.

## Main additions
1. `motion_state_trace.json` is written for every run when sensors are enabled.
2. `src/cell_sphere_core/analysis/process_state.py` computes:
   - low-dimensional state channels,
   - dipole/quadrupole ratios,
   - motion class and confidence,
   - dominant axis estimate.
3. `scripts/run_step15_protocol.py` runs the floating static / translation / rotation bundle and writes `step15_protocol_report.json`.
4. `scripts/analyze_process_state.py` plots and summarizes the process-state channels.
5. Summary output now includes `process_state_diagnostics`.

## Sample protocol result
Using the packaged sample in `outputs/step15_protocol_sample`:
- floating static → dominant class: `static`
- floating translation → active dominant class: `translation`
- floating rotation → active dominant class: `rotation`

The translation sample remains dipole-heavy, while the rotation sample remains quadrupole-heavy.

## Validated tests
- `pytest -vv tests/test_step15_process_state.py`
- `pytest -vv tests/test_step15_scripts.py`
- `pytest -vv tests/test_step14_outputs.py`
- `pytest -vv tests/test_gravity.py`

## Notes
This still stops short of a neural interface. The new process-state layer is intended as the bridge between detailed mechanics and later cross-modal / neural work.
