# Step 13 review summary

## What changed
- Added **gated homeostasis** with hysteresis (`gate_on_threshold`, `gate_off_threshold`) and separate rise / decay time constants.
- Added **stress-relaxation memory** inside the active homeostasis layer, so support depends on deformation history instead of acting like a permanently hard spring.
- Added a **mechanical sensor interface** (`sensing/mechanical_interface.py`) as a pre-neural collection layer.
- Every gravity run now exports `sensor_trace.json` plus `sensor_config` / `sensor_diagnostics` in `summary.json`.
- Added `tests/test_step13_neural_ready.py`.

## Three-layer positioning
1. **Project philosophy**: biomimetic physical computation. The target is not a generic mechanical ball, but a tissue-like core whose force patterns are meaningful enough to be sampled later by a simulated nervous system.
2. **Current stage**: engineering-grounded vestibular-like core. The present sphere is a force-sensitive central body, not yet a full brain and not yet a whole organism.
3. **Next-stage interface**: mechano-sensory bridge. Before building a larger neural system, expose stable band-level channels for compression, sag, radial motion, tangential motion, force density, and contact fraction.

## Full packaged test result
- total tests: **21**
- result: **PASS**
- log: `test_outputs/pytest_all_step13.txt`

## Benchmarks
### N=300 (0.2 s, dt=0.0005, max_steps=400)
- Step 12 score: **11.524**
- Step 13 score: **11.673**
- Step 12 kinetic: **94.281**
- Step 13 kinetic: **97.362**
- Step 13 gate mean: **0.997**
- reading: small-N is broadly stable; Step 13 is mainly an architectural bridge to neural collection, not a dramatic small-N shape win.

### N=3150 (0.2 s, dt=0.0005, max_steps=400)
- Step 12 score: **31.483**
- Step 13 score: **31.364**
- Step 13 score (gating OFF): **32.134**
- Step 12 kinetic: **504.243**
- Step 13 kinetic: **501.803**
- Step 13 kinetic (gating OFF): **517.238**
- Step 13 volume ratio: **0.984853**
- timing / memory: **elapsed=26.86s ; maxrss_kb=532700**
- sensor samples recorded: **21**
- reading: at large N, gated homeostasis produces a modest but real improvement over ungated homeostasis and also prepares a neural-ready signal interface.

## Direct reading
Step 13 is the first version where the project clearly starts pointing toward the future neural layer.

It still does **not** mean the nervous system is built. What is built now is the **pre-neural force interface**:
- band compression,
- band sag,
- radial speed,
- tangential speed,
- force density,
- contact ratio.

That is the right next abstraction. Instead of jumping straight into a full neuron model, the project now has a cleaner answer to the question: **what exactly should the future simulated neural system read from the body core?**
