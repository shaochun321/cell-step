# STEP 20 REPORT

Step 20 extends Step 19 with two additions: (1) stimulus polarity protocols, and (2) more physically constrained propagation in the interface network.

## What changed
- Translation and rotation stimuli now support explicit axis and sign.
- The interface network now preserves signed directional channels and signed circulation channels.
- Propagation tracks now include temporal persistence, boundary leak, and distance-limited coupling.
- External analysis remains outside the cell sphere and interface channels.

## Sample protocol highlights
### translation_x_pos
- discrete_channel_track: aligned_margin=0.0434, x_balance=-0.0824, signed_circulation=0.0003, transfer_std=0.0827
- local_propagation_track: aligned_margin=0.0559, x_balance=-0.0590, signed_circulation=0.0003, transfer_std=0.0574
- layered_coupling_track: aligned_margin=0.0673, x_balance=-0.0406, signed_circulation=0.0003, transfer_std=0.0457

### translation_x_neg
- discrete_channel_track: aligned_margin=0.0389, x_balance=0.1126, signed_circulation=0.0006, transfer_std=0.0879
- local_propagation_track: aligned_margin=0.0506, x_balance=0.0887, signed_circulation=0.0006, transfer_std=0.0615
- layered_coupling_track: aligned_margin=0.0615, x_balance=0.0682, signed_circulation=0.0006, transfer_std=0.0486

### rotation_z_pos
- discrete_channel_track: aligned_margin=0.1066, x_balance=0.0044, signed_circulation=0.0038, transfer_std=0.0515
- local_propagation_track: aligned_margin=0.0877, x_balance=0.0038, signed_circulation=0.0031, transfer_std=0.0341
- layered_coupling_track: aligned_margin=0.0645, x_balance=0.0046, signed_circulation=0.0026, transfer_std=0.0297

### rotation_z_neg
- discrete_channel_track: aligned_margin=0.0407, x_balance=0.0099, signed_circulation=-0.0038, transfer_std=0.0588
- local_propagation_track: aligned_margin=0.0446, x_balance=0.0105, signed_circulation=-0.0032, transfer_std=0.0413
- layered_coupling_track: aligned_margin=0.0425, x_balance=0.0105, signed_circulation=-0.0025, transfer_std=0.0345

## Interpretation
- Translation polarity is externally readable through the x-axis balance of the constrained interface tracks.
- Rotation polarity is externally readable through the signed circulation channel.
- Local and layered propagation reduce transfer variability relative to the discrete track, which is consistent with physically constrained smoothing and attenuation.
