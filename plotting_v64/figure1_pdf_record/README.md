Figure 1 PDF compatibility fix, 2026-12-19.
Run python3 figure1_pdf_record/repair_pdf.py from the manuscript-source directory. It supplies the missing dash phase in four existing annotation streams ([2 2] d -> [2 2] 0 d). The original published annotated PDF is retained for byte-level provenance. All text, native image data and rendered lower-panel pixels are unchanged; validation.json records the checks. No raster upsampling, photometric change or fit is used. The original annotation builder annotate.py also has the correct dash phase for future use; repair_pdf.py produced the supplied final PDF.

Superseded for current Figure1 by [the data-based full-vector reconstruction](../figure1_vector_record/README.md). This directory retains the historical syntax-repair record.
