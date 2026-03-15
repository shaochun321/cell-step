# STEP 17 REPORT

## Theme
Unfied cell sphere + external virtual concentric readout shells.

This step does **not** embed long-term memory into the cell sphere body.
Instead, it tests whether one unified sphere can generate separable internal mechanical patterns under different motion stimuli, and exposes those patterns through an external readout layer.

## Added outputs
- `readout_trace.json`
- `scripts/run_step17_protocol.py`
- `scripts/analyze_readout.py`
- `tests/test_step17_readout.py`
- `tests/test_step17_scripts.py`

## External readout architecture
Virtual shell readout outside the unified cell sphere:
- `shell_0_reference`: stable baseline / relative stillness
- `shell_1_translation`: dipole-like translation readout
- `shell_2_rotation`: quadrupole-like rotation readout
- `shell_3_transition`: onset / recovery event readout

## Protocol result snapshot
- floating static dominant readout class: `static`
- floating translation active dominant readout class: `translation`
- floating rotation active dominant readout class: `rotation`
- translation matched channel advantage: 0.0992
- rotation matched channel advantage: 0.0937

## Interpretation
Step 17 supports the design claim that a **single unified cell sphere** can produce internally separable response patterns, while a separate readout layer can convert them into explicit channels for later downstream systems.

This keeps the sphere body focused on generating motion-structured internal states, and leaves memory / association for later external systems.
