# Beryllium-7 in classical novae

Data and figure reproduction for *Excitation and ionization constraints on ⁷Be abundances in classical novae: V1405 Cassiopeiae and three comparison novae*.

## Current version: V64, 21 December 2026

The latest manuscript is the **44-page V64 coauthor revision with 26 figures and 24 tables**: [clean PDF](manuscript_v64_coauthor_20261221/V1405Cas_Overleaf_layoutfix_20261221.pdf), [clean Overleaf source ZIP](manuscript_v64_coauthor_20261221/V1405Cas_Overleaf_layoutfix_20261221.zip), [blue-change PDF](manuscript_v64_coauthor_20261221/V1405Cas_changes_blue_20261221.pdf), and [blue-change source ZIP](manuscript_v64_coauthor_20261221/V1405Cas_changes_blue_source_20261221.zip). [Revision notes and browsable source](manuscript_v64_coauthor_20261221/README.md) describe the density interpretation, shock/time-scale caveats, citation and wavelength-label corrections, and Overleaf layout fixes. [LATEST_MANUSCRIPT.json](LATEST_MANUSCRIPT.json) records file hashes and main-document names. These are editorial revisions with no new model calculation or numerical abundance change. The immutable scientific snapshot remains unchanged. Quantitative results focus on the V1405 Cas low-velocity absorber at approximately 100 days after discovery; the additional epochs and comparison novae retain their distinct roles. The gallery's full-vector Figure1 and frozen scientific inputs remain available. Corrected Fe I/Mg I display labels are included in the new manuscript source trees.

| Purpose | Start here |
|---|---|
| Read or build the latest 44-page manuscript | [Clean/blue PDFs, sources and validation](manuscript_v64_coauthor_20261221/README.md) |
| View the current 26 figures | [Figure gallery and numbered PDF links](figures_v64/README.md) |
| Locate inputs and earlier renderers | [Figure/source index with PDF hashes](figures_v64/FIGURE_INDEX.csv) |
| Redraw the current revised figures | [Directly browsable scripts, frozen inputs and instructions](plotting_v64/README.md) |
| Obtain the complete additive scientific snapshot | [19 December archive and scope](revision_20261219/README.md) |
| Verify and extract the split archives | [Reproduction instructions](revision_20261219/REPRODUCTION.md) |
| Identify the dataset version | [CITATION.cff](CITATION.cff), scientific snapshot commit [`e8b64345ba490f2ad40ab71f09c361665ed8febf`](https://github.com/chimari/V1405Cas-7Be-data/tree/e8b64345ba490f2ad40ab71f09c361665ed8febf/revision_20261219) |

To obtain the full snapshot, clone/download every file in `revision_20261219/`, change into that directory and run:

```bash
python3 reassemble_verify.py --output reproduced_v64
```

This checks the distribution files, joins the split ZIPs, extracts the current source overlay and validates 2,141 individual scientific-input/control files. Python's standard library is sufficient for extraction; plotting and fitting dependencies are documented separately. The output directory must not already exist.

The snapshot includes canonical EW/CoG inputs, composition/UV and Fe-rate controls, instrumental and held-out prediction checks, density/velocity and four-epoch data, selected final Cloudy outputs, and current manuscript/figure sources. The [public-file checksums](PUBLIC_SHA256SUMS) cover the directly browsable gallery/renderers; the immutable snapshot retains its separate checksum files.

The four diagnostic renderers and the current full-vector Figure1 have been checked from frozen inputs. This publication update adds no Cloudy run, abundance fit or uncertainty simulation. The selected-output archive omits intermediate thickness-search trials and large radiation/line-blend dumps; Cloudy executables/runtime data are supplied externally. Some historical figures and the archived 512-draw uncertainty calculation use the baseline packages below. Figure numbers in those older records are historical.

The earlier public baseline is commit `ac8b86b6e50c0920a237eaa077ab1fd736341bec`. Its data archives and December 10 EW update are retained. The manuscript source inside the frozen V64 snapshot still cites that historical baseline; the snapshot notes distinguish later additions rather than altering the archived paper in place. The current manuscript cites scientific commit `aea3e97e29159bc03bdf1bb162749a8c6fa40926`, which includes the additive snapshot and the reconstructed full-vector Figure1. The latest editorial manuscript is archived separately in [manuscript_v64_coauthor_20261221](manuscript_v64_coauthor_20261221/README.md); the 19 December shortened-title draft is retained in [manuscript_v64_short_title_20261219](manuscript_v64_short_title_20261219/README.md).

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



