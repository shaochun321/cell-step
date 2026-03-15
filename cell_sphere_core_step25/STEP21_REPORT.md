# STEP 21 REPORT

Step 21 adds an explicit **channel-family / interface-lineage** view on top of Step 20.

## What changed
- Added `interface_lineage_trace.json`.
- Added `src/cell_sphere_core/analysis/interface_lineages.py`.
- Added `scripts/run_step21_protocol.py` and `scripts/analyze_interface_lineages.py`.
- Added tests for lineage-family output, external family reading, and protocol execution.

## Design principle
This step does **not** embed recognition or cognition inside the cell sphere or the interface bundles.
The cell sphere remains a physically constrained vestibular-like response body, and the interface layer remains a transduction channel.
The new lineage view only reorganizes the output into channel families so an external program can inspect the structure more directly.

## Channel families
- `structural_tonic_family`: deformation, dissipation, transfer
- `dynamic_phasic_family`: vibration, event
- `axial_polar_family`: axial flux, polarity projection
- `swirl_circulation_family`: swirl flux, circulation projection

## Sample protocol highlights (120 cells)
### translation_x_pos
- discrete: axial=0.1638, swirl=0.1167, x-axis family balance=-0.0886
- local: axial=0.1590, swirl=0.1088, x-axis family balance=-0.0671
- layered: axial=0.1542, swirl=0.1002, x-axis family balance=-0.0515

### translation_x_neg
- discrete: axial=0.1609, swirl=0.1178, x-axis family balance=0.0955
- local: axial=0.1565, swirl=0.1104, x-axis family balance=0.0785
- layered: axial=0.1520, swirl=0.1023, x-axis family balance=0.0638

### rotation_z_pos
- discrete: axial=0.2326, swirl=0.2560, signed circulation=0.0038
- local: axial=0.2107, swirl=0.2314, signed circulation=0.0031
- layered: axial=0.1908, swirl=0.2046, signed circulation=0.0026

### rotation_z_neg
- signed circulation flips negative on all three tracks

## Interpretation
- Translation polarity is more readable in Step 21 through the **axial-family x-axis balance** than through a global signed average.
- Rotation polarity remains readable through the **signed circulation** family channel.
- The lineage view makes it easier to inspect which channel family is carrying the dominant response without turning the interface layer into a classifier.
