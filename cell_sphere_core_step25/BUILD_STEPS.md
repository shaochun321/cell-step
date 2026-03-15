# Build steps

## Step 15 notes
1. Unzip the package.
2. From the project root, run `pip install -e .` when editable install is convenient.
3. If editable install metadata permissions are awkward, run scripts with `PYTHONPATH=src` instead.
4. Run `PYTHONPATH=src pytest -q tests/test_step15_process_state.py tests/test_step15_scripts.py tests/test_step14_outputs.py tests/test_gravity.py` to validate the packaged Step 15 stack.
5. Run `python scripts/run_step15_protocol.py --num-cells 120 --t-end 0.12 --dt 0.001` to generate the floating static / translation / rotation protocol bundle.
6. Run `python scripts/analyze_process_state.py --input outputs/step15_protocol/floating_translation/motion_state_trace.json --title "Step 15 Translation Process State"` to inspect the low-dimensional process-state channels.
7. Run `python scripts/analyze_multipole.py --input outputs/step15_protocol/floating_rotation/sensor_nodes.jsonl --field v_r --band outer --title "Step 15 Rotation Multipole"` to compare the node-level quadrupole signature.
8. `sensor_trace.json` remains the compact sensor output, `sensor_nodes.jsonl` remains the detailed node-level output, and `motion_state_trace.json` is the new Step 15 process-calculator layer.

## Step 16 notes
1. Step 16 keeps the Step 14 node-level output and Step 15 process-state output, then adds a transition-and-memory layer on top of `motion_state_trace.json`.
2. The simulator now supports pulsed vestibular stimuli via `vestibular_onset_fraction` and `vestibular_duration_fraction`, so each run can contain baseline, onset, active, recovery, and post-stimulus phases.
3. Run `pip install -e .` or use `PYTHONPATH=src` from the project root.
4. Validate the Step 16 stack with `PYTHONPATH=src pytest -q tests/test_step16_state_memory.py tests/test_step16_scripts.py tests/test_step15_process_state.py tests/test_step15_scripts.py tests/test_step14_outputs.py tests/test_gravity.py`.
5. Run `python scripts/run_step16_protocol.py --num-cells 120 --t-end 0.24 --dt 0.001 --outdir outputs/step16_protocol_sample` to generate the Step 16 pulse protocol.
6. Run `python scripts/analyze_state_memory.py --input outputs/step16_protocol_sample/pulse_translation/motion_state_trace.json --title "Step 16 Pulse Translation"` to visualize the transition state machine, memory trace strength, and recovery index.
7. In the sample bundle, the translation pulse returns to `recovered_static` after stimulus offset, while the rotation pulse remains in `post_stimulus_drift`, which is useful for comparing recovery dynamics.
8. `summary.json` now includes both `process_state_diagnostics` and `state_memory_diagnostics`; `motion_state_trace.json` now carries per-sample transition labels, EMA memory channels, and recovery markers.


## Step 22
- Added interface spectrum trace and diagnostics.
- Compared bundle-family and inter-shell transmission spectra across discrete/local/layered channel structures.
- Kept semantic recognition outside the cell sphere and interface channels.
