# Step 12 review summary

## What changed
- Added `tissue/homeostasis.py`.
- Added a coarse **active homeostasis** loop with per-band energy, osmotic support, and recovery drive.
- Added `homeostasis_config` and `homeostasis_diagnostics` to every gravity `summary.json`.
- Added CLI controls for enabling, disabling, and tuning the layer.
- Added `tests/test_step12_homeostasis.py`.

## Full packaged test result
- total tests: **18**
- result: **PASS**
- log: `test_outputs/pytest_all_step12.txt`

## Benchmarks
### N=300 (0.2 s, dt=0.0005, max_steps=400)
- Step 11 score: **11.449**
- Step 12 score (homeostasis ON): **11.524**
- Step 12 score (homeostasis OFF): **11.449**
- Step 11 kinetic: **91.152**
- Step 12 kinetic (homeostasis ON): **94.281**
- Step 12 kinetic (homeostasis OFF): **91.152**
- reading: default Step 12 is close to Step 11 at small N, but not yet a clean win.

### N=3150 (0.2 s, dt=0.0005, max_steps=400)
- Step 11 score: **32.227**
- Step 12 score (homeostasis ON): **31.483**
- Step 12 score (homeostasis OFF): **32.227**
- Step 11 kinetic: **518.880**
- Step 12 kinetic (homeostasis ON): **504.243**
- Step 12 kinetic (homeostasis OFF): **518.880**
- Step 12 volume ratio (homeostasis ON): **0.984897**
- timing / memory (homeostasis ON): **elapsed=26.38 ; maxrss_kb=527164**
- reading: default Step 12 gives a real, if modest, large-N improvement over Step 11.

## Direct reading
Step 12 is useful because it introduces a **new class of mechanism**: energy-limited active maintenance instead of only passive mechanics and damping.

But it is not yet the final answer. Right now it should be understood as:
- a good architectural addition,
- a promising large-N support layer,
- and a module that still needs calibration before it becomes a universally better default.
