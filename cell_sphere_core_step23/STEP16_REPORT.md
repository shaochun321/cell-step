# Step 16 report

## Goal
Step 16 extends Step 15's low-dimensional process state into an explicit **state-transition and memory trajectory layer**. The intent is to model a minimal "process calculator" that can represent:
- baseline stability,
- stimulus onset,
- sustained forced motion,
- recovery after stimulus offset,
- and whether the sphere returns to a recovered quasi-static regime.

## Main changes
- Added pulsed vestibular support with `vestibular_duration_fraction` in `GravityConfig` and `scripts/run_gravity.py`.
- Added transition-memory enrichment to `motion_state_trace.json`.
- Added `state_memory_diagnostics` to `summary.json`.
- Added `scripts/run_step16_protocol.py`.
- Added `scripts/analyze_state_memory.py`.
- Added tests:
  - `tests/test_step16_state_memory.py`
  - `tests/test_step16_scripts.py`

## New per-sample Step 16 fields
Each row of `motion_state_trace.json` now includes, in addition to the Step 15 process-state channels:
- `transition_state`
- `onset_event`
- `offset_event`
- `memory_force_ema`
- `memory_static_ema`
- `memory_motion_ema`
- `memory_dipole_ema`
- `memory_quadrupole_ema`
- `motion_delta`
- `adaptation_index`
- `recovery_index`
- `memory_trace_strength`
- `time_since_activation`
- `time_since_deactivation`
- `activation_count`
- `deactivation_count`
- `stimulus_cycle_id`
- `last_stimulus_class`

## Transition states
The current Step 16 state machine emits:
- `baseline`
- `stimulus_onset`
- `stimulus_active`
- `recovery`
- `recovered_static`
- `post_stimulus_drift`

## Sample protocol outcome
The packaged sample protocol lives in `outputs/step16_protocol_sample`.

With the bundled parameters (`num_cells=120`, `t_end=0.24`, `dt=0.001`, onset fraction `0.25`, duration fraction `0.25`):
- `pulse_translation` shows a translation-dominant active window and returns to `recovered_static` after offset.
- `pulse_rotation` shows a rotation-dominant active window and retains stronger post-stimulus drift, remaining outside `recovered_static` in the sample run.

This asymmetry is useful: Step 16 is no longer only classifying motion type, it is also exposing **how the sphere exits and recovers from the forced state**.

## Validation performed
The following tests were executed successfully while preparing the package:
- `pytest -vv tests/test_step16_state_memory.py`
- `pytest -vv tests/test_step16_scripts.py`
- `pytest -vv tests/test_step15_process_state.py`
- `pytest -vv tests/test_step15_scripts.py`
- `pytest -vv tests/test_step14_outputs.py`
- `pytest -vv tests/test_gravity.py`

## Interpretation
Step 16 should be read as a bridge layer:
- Step 14: node-level mechanical field
- Step 15: low-dimensional process state
- Step 16: state transitions and memory trajectory

This still avoids committing to a neural interface design, but it creates a cleaner handoff point for any future readout layer.
