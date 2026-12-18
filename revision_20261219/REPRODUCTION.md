# Reproduction instructions and limits

## Extract and verify

From this directory: `python3 reassemble_verify.py --output reproduced_v64`. It checks every distribution file, joins the two split ZIPs, validates ZIP CRCs, extracts science/control data, then overlays the final manuscript/figure sources. Finally it checks all 2,141 scientific input and selected output file hashes. No model or fit is launched.

## Latest figure renderers

After extraction, change into `reproduced_v64/`. Install numpy, pandas, scipy, matplotlib, h5py (and astropy where a historical FITS renderer requires it). For exact software versions used for the four redraw checks, see `software_versions.json`. Scripts may overwrite their plot/validation products; use a working copy to preserve the snapshot hashes.

```
python3 compact_residuals_record/build.py
python3 layout_review_record/build_uv_layout.py
python3 revision_material/plot_density_velocity_profiles.py
python3 appendix_merge_record/plot_merged.py
```

These regenerate current Figures 7, 23, 24 and 25. The layout records are historical documents except for these current renderer/input selections. Figure25 combines the continuum, local-width and FeII error-scale panels. Its former H(n=2) plot is omitted from the paper; the underlying numbers remain archived and in the model tables. No fit, EW adjustment or Cloudy run is needed for these four redraws. Exact saved figure PDFs and their hashes cover all 26 current figures; PDF byte identity on redraw is not required because PDF metadata can change.

`revision_material/four_epoch_absorption_20261218/build.py` records Figure21; `analysis_comparison_presentation/` records Figure20; `analysis_4panel/`, `analysis_comparison_Saha/`, `analysis_observational_checks/` and other READMEs locate the shared-input analyses. Several historical figures require the earlier public base reproduction ZIP and its Fe/H/fifth-review updates. Download/extract those in the repository-root README order when following their older renderers; this additive backup does not replace them with newly evaluated results. Consult `FIGURE_INDEX.csv` using final numbers, rather than the old 23/27/28-figure indices.

## EW pipeline and physical controls

`reproduction/ew_pipeline/README.md` specifies the canonical 134-row EW master, 118-line six-parameter CoG refit, line-by-line inverse-column calculation and generated tables. Run `run.py`, `build_tables.py`, `verify.py` there if a fresh fit is wanted. That pipeline was verified during the earlier submission audit; this backup does not repeat the fit or the archived 512-draw calculation.

`completed/V1405Cas_width_density_v1_20261218/` contains the four final 5/7 km/s cases; `completed/V1405Cas_uniform_finegrid_v1_20261218/` contains the final uniform fine-grid case. Each has FINAL.json and its selected final-folder outputs. Their paths mirror the runner's relative final_folder references. The execution-package directories outside `completed/` retain preparation scripts, frozen anchor fits, b=6 populations and postprocessing code. To rerun a chosen postprocessor, copy the corresponding `completed/.../runs` into a working execution-package copy. Inspect that package's README before using --execute: it starts Cloudy and requires an external C25.00 installation. Do not treat the selected-output archive as every original return-ZIP member.

## Interpretive scope

Column-density constraints are not direct local density measurements. Peak-density/width controls use fixed composition and retain the FeII excitation deficit. UV025 is a prescribed input perturbation, not an identified Lyα absorber or a separately calculated shielding layer. Synthetic profile agreement and conditional abundance stability do not establish a unique density/velocity field or global nova yields.
