# Beryllium-7 in classical novae

Reproduction data for *Ionization corrections to ⁷Be abundances in classical novae: New spectroscopy of V1405 Cassiopeiae and a reanalysis of three other novae*.

## V64 figure/data backup — 19 December 2026

The [latest additive snapshot](revision_20261219/README.md) matches the 45-page manuscript with **26 figures and 23 tables**. It adds current figure PDFs, source/input mappings, canonical EW/CoG and later analysis data, density/velocity and 5–7 km/s controls, selected final Cloudy outputs, and the latest plotting scripts. Old archives below remain unchanged.

Start with [FIGURE_INDEX.csv](revision_20261219/FIGURE_INDEX.csv) and [REPRODUCTION.md](revision_20261219/REPRODUCTION.md). Clone or download every file in `revision_20261219/`, then run `python3 reassemble_verify.py --output reproduced_v64` there. This verifies checksums, reassembles split ZIPs and extracts the final source overlay. The backup contains 2,141 individually indexed scientific-input/control files. Four latest renderers were rerun successfully; model grids and uncertainty simulations were not rerun for this backup. Full intermediate Cloudy radiation/line-blend dumps and executables are outside its scope.

## Single-EW reproduction update — 10 December 2026

Start with [the canonical EW master](reproduction_20261210/EW_master.csv) and [pipeline instructions](reproduction_20261210/README.md). Download [the self-contained EW/data update](reproduction_20261210/V1405Cas_single_EW_reproduction_20261210.zip), extract it, and run `ew_pipeline/run.py`, `build_tables.py`, then `verify.py`. Dependencies: numpy, pandas, scipy, h5py.

The 134-row master is the sole editable adopted EW input (118 primary transitions + 16 diagnostic features). The root CSV is a byte-identical distribution mirror of `ew_pipeline/inputs/EW_master.csv` inside the ZIP. Both publication line tables are generated subsets, not independently edited sources.

The update freshly refits the six-parameter CoG, inverts individual EWs, and exports lower-level targets for Cloudy. It supplies the [baseline solution](reproduction_20261210/baseline_CoG_solution.csv), [generated TeX table](reproduction_20261210/cog_baseline.tex), [stage-by-stage index](reproduction_20261210/REPRODUCTION_INDEX.csv), and [verification results](reproduction_20261210/verification.json). The primary solution is reproduced within 0.001 K and 1e-6 dex; no saved best-fit normalization is used as an input. The fixed opacity, sampling/window geometry, Mn HFS, Mg components and pinned Korg partition table are included.

Scope: Cloudy and the 512-draw uncertainty propagation are **not rerun** by this pipeline. Their earlier inputs and archived results remain in the three packages below. The additional Balmer constraint is profile-derived, not an EW row. The reconstructed Fe I display amplitude differs from the historical value by 0.0031 dex and is explicitly reported; this does not replace any adopted abundance target. The new appendix illustration sources, including the UV025 incident-spectrum plot, are also preserved in the update.

The existing scientific EWs and adopted abundances are unchanged. Verify downloads with [SHA256SUMS](SHA256SUMS). All earlier archives remain unchanged.

## Earlier complete figure and model archives

Download the [base reproduction archive](V1405Cas-7Be-reproduction.zip), the [Fe/H update](V1405Cas-7Be-FeH-update-20261127.zip), and the [fifth-review update](V1405Cas-7Be-referee5-update-20261127.zip). Extract them in that order into the same directory and replace matching files. Start with the resulting manuscript_reproduction/README.md. It indexes 23 manuscript figures, 18 tables, four electronic tables, and three supplementary figures.

**Matching manuscript version.** The 27 November 2026 fifth-review revision adds UV025 synthetic photometry (section 7.1), the Fe II column comparison (Table 14), and the eight Balmer sensitivity runs (Table 18, Appendix 9). The fifth-review update includes source CSVs, calculation scripts, Cloudy C25.00 input decks and selected diagnostic outputs. For the earlier Fe/H and hydrogen-column grids, Figure 23, and the comparison-nova diagnostics, use the Fe/H update.

The supplementary plots can also be viewed directly for [V339 Del](supplementary_figures/V339Del_FeH_NH_diagnostics.pdf), [V5668 Sgr](supplementary_figures/V5668Sgr_FeH_NH_diagnostics.pdf), and [V2944 Oph](supplementary_figures/V2944Oph_FeH_NH_diagnostics.pdf). Their source CSVs and scripts are in `manuscript_reproduction/comparison_nova_feh_nh_sensitivity/` inside the ZIP.

Raw Subaru/HDS frames are available from [SMOKA](https://smoka.nao.ac.jp/). The observation log gives the dates and instrumental settings.

Verify the three downloaded ZIP files against [SHA256SUMS](SHA256SUMS).
