# V1405 Cas: a single canonical EW table

`inputs/EW_master.csv` is the only editable EW source for the adopted V1405 Cas analysis: 118 primary transitions and 16 diagnostic features. It contains measured/adopted EWs, atomic data, measurement windows, primary weights, lower-level assignments, noise estimates and provenance. It contains **no fitted amplitudes or predicted EWs**.

```
python run.py
python build_tables.py
python verify.py
```

Dependencies: Python 3.10+, numpy, pandas, scipy, h5py. Typical runtime is seconds to tens of seconds. No Cloudy process is launched. An alternative EW master can be passed with `python run.py --ew path.csv --output-dir alternative_output`.

## Data flow

1. `EW_master.csv` + fixed auxiliary inputs -> six-parameter joint fit. No files in `reference/` are read by the fitter. Starts at 8000, 12000, 17000 K with generic ionic amplitudes, not the archived solution.
2. Invert each primary EW with its frozen response, without a Boltzmann relation between levels. Group logarithmic columns by mapped level; give distinct levels equal weight.
3. Derive Be, Ca, Na and Mg diagnostics, and export `Cloudy_observed_level_targets.csv`. Fe II is labeled a validation set; V II is provisional, not an elemental target. Fe I EWs remain screening observables.
4. Generate both publication line tables and the baseline-CoG table from the **same master**. The primary and diagnostic CSV exports are generated views, not independent inputs.
5. `verify.py` reads the historical fit products only to compare with the new outputs. A 1% EW perturbation must change the refit, proving that the saved solution is not substituted for a fit.

## Fixed auxiliary inputs

An EW table alone cannot specify the line profile, integration/background sampling, HFS or partition functions. These are explicit, versioned inputs:

- `opacity_template.csv`: measured weak-line template at Cf=0.8, integral 1, support -60 to +40 km/s.
- `primary_response_geometry.npz` and `primary_geometry_index.csv`: quadrature/sampling and background-projection geometry in stable-ID order. These contain no EWs or fitted amplitudes. `geometry_window_contract.csv` rejects window changes that would require rebuilding the geometry. Changing a wavelength also requires rebuilding/validating geometry; this is a fixed-observation reproduction, not a general spectral-measurement program.
- `MnII_HFS_components.csv`: the exact four adopted, recentered component patterns. Component gf weights are scaled to each total gf in the master. Includes the historical stable IDs and source provenance.
- `MgI_components_PR17.csv`: component data for the 3838 blend, not three independent EW observations.
- `partition_funcs.h5`: Korg commit 92be019d1bed, blob ce10d0e15f1d79f4cedf7f23d0add0ab5828bc96. SHA256 2e246dade62ac5c1550c6761955f25e0ab397ee154f814946937ece078c850cc. The 201 log-temperature nodes span 0 to ln(1e5); interpolate ln(U) against ln(T) with PCHIP. This recovered file is byte-identical to the earlier analysis input.

Cf=0.8; K=1.497e-15 sqrt(pi); c=299792.458 km/s; kB=8.617333262e-5 eV/K. Bounds are 4000–30000 K and log10(N/U)=7–23. The fit minimizes equally weighted squared log-EW residuals, not noise-normalized chi-square.

## Interpretation and scope

- The two Be EWs originate from one tied B1 profile fit. Their common covariance group is recorded. They are not independent measurements; reproducing their common column is not an independent Be doublet validation.
- Na D1 supplies the ionic comparison; the joint D1/D2 column supplies the slab target. Mg 5184 alone supplies the abundance target; its joint display is a separate control.
- Balmer N(n=2)=10^15.5593 cm^-2 is an **additional profile-derived observation**, not an EW-table row. Its 0.10 dex screening tolerance is exported separately and its source is stated. Do not claim that all Cloudy constraints come from EWs alone.
- Baseline refit matches the archived primary solution to ~0.00012 K and predicted EWs to ~9e-9 dex; inverse level columns agree to ~3e-12 dex. See `output/verification.json` for actual checks.
- The newly explicit Fe I weak-line display normalization differs from the legacy saved display by 0.0031 dex; V II by 0.000058 dex. These differences are reported rather than overwritten. Fe I is a Cloudy EW screen, not an abundance target. No adopted manuscript abundance is changed by this reproduction audit.
- This package does not rerun the Cloudy abundance-closure iterations or rebuild the 512-draw noise propagation. Those are separate stages. The earlier pinned reproduction archives retain their inputs and saved results; the accompanying index distinguishes fresh recomputation from archived-only results. Unknown cross-covariances and atomic-rate uncertainties are not silently assigned zero.
- Decimal places in numerical reference tables identify the run; they do not represent physical measurement accuracy.
