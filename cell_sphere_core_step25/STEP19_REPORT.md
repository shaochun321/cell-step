# Step 19 Report

## Goal
Step 19 compares three **transduction-channel structures** outside the unified cell sphere without embedding recognition or semantic judgment inside the sphere or interface bundles.

The three parallel tracks are:
- `discrete_channel_track`: independent local transduction, no neighbor exchange.
- `local_propagation_track`: weak local propagation between nearby bundles.
- `layered_coupling_track`: local propagation plus layer/global coupling.

## Principle
- The **cell sphere** is treated as a vestibular-inspired physical structure under constraint.
- The **interface network** is treated as a transduction/transport layer, not a classifier.
- Any distinction such as translation-like vs rotation-like response is performed by **external analysis scripts**, not by the sphere or interface bundles themselves.

## New outputs
- `interface_network_trace.json`
- `outputs/step19_protocol_sample/...`
- external analysis products from `scripts/analyze_interface_network.py`

## New code
- `src/cell_sphere_core/analysis/interface_network.py`
- `scripts/run_step19_protocol.py`
- `scripts/analyze_interface_network.py`
- `tests/test_step19_tracks.py`
- `tests/test_step19_protocol.py`

## Channel families
Each bundle now exports physically motivated channel proxies:
- `deformation_drive`
- `vibration_drive`
- `event_flux`
- `dissipation_load`
- `axial_flux`
- `swirl_flux`
- `polarity_projection`
- `transfer_potential`

## Validation run
Validated with:
- `tests/test_step19_tracks.py`
- `tests/test_step19_protocol.py`
- `tests/test_step18_interface.py`
- `tests/test_gravity.py::test_run_gravity_smoke`

## Expected interpretation
Under the bundled short protocol:
- translation runs produce stronger **axial_flux** than **swirl_flux** across all three tracks;
- rotation runs produce stronger **swirl_flux** than **axial_flux** across all three tracks.

This distinction is not treated as an internal judgment. It is an **external reading** of different transduced outputs.
