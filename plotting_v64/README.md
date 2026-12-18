# Current V64 figure renderers

The diagnostic renderers for Figures7,23,24,25 retain byte-identical source/input copies from data snapshot `e8b64345ba490f2ad40ab71f09c361665ed8febf`. All four were verified by rerunning from saved inputs. The independently preserved final PDFs are in [figures_v64/](../figures_v64/README.md).

From the repository root, create a Python environment and install `python3 -m pip install -r plotting_v64/requirements.txt`. Python3.10+ is required; NumPy2.x is needed for `numpy.trapezoid` in the profile renderer. See [software_versions.json](software_versions.json) for the versions used in the redraw check; requirements list the packages rather than claiming a cross-platform lockfile.

```
python3 plotting_v64/compact_residuals_record/build.py
python3 plotting_v64/layout_review_record/build_uv_layout.py
python3 plotting_v64/revision_material/plot_density_velocity_profiles.py
python3 plotting_v64/appendix_merge_record/plot_merged.py
```

Outputs are written into `plotting_v64/fig/`, alongside local CSV/JSON/preview products in the corresponding source folders. Use a working clone: the profile renderer rewrites derived metrics and validation files. Input and saved-product hashes are listed in `PUBLIC_SHA256SUMS` at the repository root.

| Figure | Script | Frozen inputs |
|---|---|---|
|7: CoG residuals|compact_residuals_record/build.py|118-row primary_predictions.csv|
|23: UV025 input spectrum|layout_review_record/build_uv_layout.py|archived Cloudy interpolate/continue input table|
|24: uniform/peaked absolute profiles|revision_material/plot_density_velocity_profiles.py|observed FeI/FeII samples, line data, common velocity fit and archived depth populations|
|25: robustness/error-scale panels|appendix_merge_record/plot_merged.py|continuum curves/observations, width-control summaries and registered FeII error scales|

These are plot reconstructions. They launch no Cloudy process, refit no per-line amplitudes and replace no adopted abundance. Profile synthesis uses the archived b=6km/s populations and frozen common mapping. The width controls and full execution packages remain in [revision_20261219/](../revision_20261219/README.md). Other figures use the broader archive and earlier baseline renderers listed in [FIGURE_INDEX.csv](../figures_v64/FIGURE_INDEX.csv).

## Figure1 PDF compatibility repair

`python3 plotting_v64/figure1_pdf_record/repair_pdf.py` supplies the missing phase operand in four existing dashed-line annotation streams. Install PyMuPDF (included in requirements). This is a PDF syntax repair, not a photometric redraw; validation confirms unchanged text, native raster data and lower-panel pixels. The corrected file is written to `plotting_v64/fig/V1405Cas_AAVSO_lightcurve.pdf`. The original published PDF is retained alongside the repair script.

## Current full-vector Figure1

Run `python3 plotting_v64/figure1_vector_record/build_figure1.py`. The frozen optical, Swift and HDS epoch CSVs are directly included. The original aggregation and all scientific values are retained; point rasterization is disabled and fonts are embedded. See [source and independent checks](figure1_vector_record/README.md). This supersedes the historical Figure1 PDF dash repair above as the current renderer. The output path is `plotting_v64/fig/V1405Cas_AAVSO_lightcurve.pdf`.
