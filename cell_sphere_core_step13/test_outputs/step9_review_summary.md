# Step 9 review summary

## What changed
- Added **band_restoring_k** to anchor each radial band to its reference mean radius.
- Added **shell_reference_k / bulk_reference_k** so the sphere remembers its initial reference radius profile.
- Added a **gravity ramp** and **settling boosts** for damping, pressure, and shell support during the early settling stage.
- Added **equilibrium_diagnostics** to `summary.json`.

## Targeted tests
- PASS `tests/test_gravity.py`
- PASS `tests/test_tissue.py`
- PASS `tests/test_batch.py`
- PASS `tests/test_calibration.py`
- PASS `tests/test_static_settle.py`

## Benchmarks
### N=300
- elapsed: 0:04.20
- peak memory: ~513744 KB
- score: 9.472
- kinetic energy: 59.516

### N=3150 previous baseline
- elapsed: None
- peak memory: ~None KB
- score: 70.906
- volume_ratio: 0.956654
- kinetic energy: 1286.831

### N=3150 Step 9
- elapsed: 0:13.69
- peak memory: ~517956 KB
- score: 49.717
- volume_ratio: 0.993902
- kinetic energy: 867.491
- tail_kinetic_mean: 998.094
- quasi_static: False

## Direct reading
Step 9 clearly improves large-scale support under gravity:
- near_sphere_score improved by **21.189**
- volume_ratio improved by **0.037248**
- kinetic energy dropped by **419.341**

However, the 3150-cell sphere is **still not quasi-static** after 0.2 s. The main remaining problem is not volume collapse anymore, but **tail kinetic energy and floor-contact-heavy settling**.
