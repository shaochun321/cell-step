# Step 11 review summary

## What changed
- Added a **settle-to-rest controller** that activates later, after floor contact or after a configurable portion of the run.
- The controller damps **residual center-of-mass-relative motion**, **radial ringing**, and **near-floor residual motion** instead of globally freezing the whole run from the start.
- Added settle-controller diagnostics into every gravity `summary.json`.
- Added `tests/test_step11_settle_controller.py` and expanded the packaged test summary.

## Full packaged test result
- total files: **12**
- total tests: **15**
- result: **PASS**
- log: `test_outputs/pytest_all_step11.txt`

## Benchmarks
### N=300 (0.2 s, dt=0.0005, max_steps=400)
- Step 10 score: **11.840**
- Step 11 score: **11.449**
- Step 10 kinetic: **102.997**
- Step 11 kinetic: **91.152**
- Step 11 tail kinetic mean: **98.369**
- reading: Step 11 is modestly better than Step 10 at small N under the short benchmark, but still not as good as the old Step 9 score and still not quasi-static.

### N=3150 (0.2 s, dt=0.0005, max_steps=400)
- Step 10 score: **35.207**
- Step 11 score: **32.227**
- Step 10 kinetic: **579.466**
- Step 11 kinetic: **518.880**
- Step 11 tail kinetic mean: **640.551**
- Step 11 volume ratio: **0.984791**
- timing / memory: **ELAPSED=14.28 RSS=531388**
- reading: Step 11 is a clear large-N improvement over Step 10. The sphere keeps its volume better and rings down more than before, but it still does not reach quasi-static equilibrium by 0.2 s.

## Direct reading
Step 11 is a valid settle-to-rest pass. It improves both `N=300` and `N=3150` against Step 10, and the large-N gain is substantial.

But Step 11 is **still not the final static-load equilibrium version**:
- `quasi_static` is still `False` at both benchmark sizes,
- tail kinetic energy is still too high,
- floor-contact-heavy settling remains present,
- and the controller now clearly needs a longer, staged settle workflow rather than just more damping.
