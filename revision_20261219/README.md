# V64 figure/data backup — 19 December 2026

This additive backup matches the 45-page V64 full-readthrough manuscript: 26 figures and 23 tables. Earlier archives at repository commit `ac8b86b6e50c0920a237eaa077ab1fd736341bec` are preserved; their figure numbers are historical.

- [FIGURE_INDEX.csv](FIGURE_INDEX.csv): final figure numbers, labels, filenames, exact PDF SHA256 and source/archive locators.
- [REPRODUCTION.md](REPRODUCTION.md): extraction and redraw instructions, dependencies and scope.
- `scientific_inputs.zip.part*`: canonical EW inputs, CoG/inversion pipeline, analysis directories (He/CNO/UV, Fe-rate checks, LSF, held-out predictions, composition comparisons), spectra and density/velocity/four-epoch material from the integrated scientific record.
- `model_controls.zip.part*`: uniform fine-grid and local-width 5/7 km/s execution packages, saved b=6 controls, profile-analysis scripts, practical continuum/width checks, and selected completed final Cloudy outputs.
- `V1405Cas_v64_full_readthrough_source_20261219.zip`: final manuscript sources, all current figure PDFs, tables, three new/revised plotting scripts and their frozen input files. Historical edit records inside are retained; the root main.tex and this index define the current numbering.
- `FILE_MANIFEST.json`: 2,141 individual scientific-input/control files, SHA256 and original workspace-relative provenance. `DISTRIBUTION.json` and `SHA256SUMS` describe downloadable files and joined ZIPs.
- `redraw_validation.json`: four representative latest renderers were rerun successfully from saved inputs; PDF text and page dimensions match. This does not claim every historical computation was rerun.

Clone/download **all files in this directory**, then run `python3 reassemble_verify.py --output reproduced_v64`. Python standard library is sufficient for verification/extraction. The output directory must not already exist.

No new Cloudy calculation, abundance closure or uncertainty simulation was performed for this backup. Selected final model outputs are retained for checking and profile synthesis; intermediate thickness-search trials and large radiation/line-blend dumps are omitted. Cloudy executables and their separately licensed runtime database are not bundled. The original execution packages document how to supply the pinned Cloudy C25.00 data. New results are fixed-composition controls, not a replacement abundance solution.

The final source still cites the historical public baseline commit; the manuscript's archival citation has **not** been silently changed by this backup. Use the Git commit containing this directory when identifying this additive data snapshot.
