# Latest manuscript: V64,44 pages (19 December 2026)

This is the latest manuscript, including the inference-scope table, luminosity/Eddington check, final read-through and appendix compression. It supersedes the manuscript source in the older scientific snapshot as an editorial version. It has **44 pages,26 figures and 24 tables**. It is a pre-submission draft, not a journal-accepted version.

- [Read the 44-page PDF](V1405Cas_v64_final_readthrough_20261219.pdf)
- [Download the complete self-contained source ZIP](V1405Cas_v64_final_readthrough_source_20261219.zip)
- [Browse main.tex](source/main.tex) and [build instructions](source/build.sh)
- [Final review, scope and limitations](source/final_readthrough_record/REVIEW.md)
- [Validation](source/final_readthrough_record/validation.json) and [text/layout diffs](source/final_readthrough_record/)
- [Checksums](SHA256SUMS)

The source ZIP includes all TeX inputs, the PASJ class,26 vector figure PDFs, figure1 renderer/frozen data and revision records. To compile, extract the ZIP into a fresh directory and run `sh build.sh` with pdfLaTeX installed. `source/` is a byte-identical unpacked copy; run the same build from that directory in a working clone. Historic record directories describe earlier versions; `final_readthrough_record/` documents this revision.

The figures and numerical table files are unchanged from the preceding 45-page manuscript. All 26 figure hashes match the [public figure gallery](../figures_v64/README.md). No Cloudy or nuclear-network calculation was rerun. Condensed appendices retain the density prescription, numerical diagnostic tables and the conditional interpretation of the tests.

Scientific data and figure reproduction remain fixed at [`aea3e97`](https://github.com/chimari/V1405Cas-7Be-data/tree/aea3e97e29159bc03bdf1bb162749a8c6fa40926); the earlier split input/control snapshot is described in [revision_20261219](../revision_20261219/README.md). The manuscript's Data Availability cites that immutable scientific version. This editorial backup does not replace it or establish a new physical model. Inherited Fe normalization, source energetics, actual elemental corrections and global ejecta yields retain the limitations stated in the paper.
