# Step 22 Report

## Goal
Advance the Step 21 channel-family lineage view into a bundle-family plus inter-shell transmission spectrum, while keeping semantic recognition outside the cell sphere and interface channels.

## What changed
- Added `interface_spectrum_trace.json`
- Added `src/cell_sphere_core/analysis/interface_spectra.py`
- Added `scripts/run_step22_protocol.py`
- Added `scripts/analyze_interface_spectra.py`
- Added `tests/test_step22_spectra.py`
- Added `tests/test_step22_scripts.py`
- Added `summary.json -> interface_spectrum_diagnostics`

## Principle
- Cell sphere: physical vestibular-like response body
- Interface bundles: constrained transduction channels
- External scripts: read, compare, and distinguish structure in the outputs

No semantic recognition is embedded into the sphere or interface bundles.

## Step 22 sample observations
Using the bundled `outputs/step22_protocol_sample` runs:
- translation_x_pos: active `axial_polar_family` exceeds `swirl_circulation_family` on all three tracks
- translation_x_neg: x-axis balance flips sign relative to translation_x_pos on all three tracks
- rotation_z_pos: active `swirl_circulation_family` exceeds `axial_polar_family` on all three tracks
- local and layered tracks reduce transfer variability compared with the discrete track

## Packaging cleanup
Historical bulky sample outputs from earlier steps were removed from the packaged project to keep the archive smaller. The package keeps the Step 22 sample outputs and the full runnable source/tests.
