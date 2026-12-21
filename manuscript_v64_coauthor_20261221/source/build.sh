#!/bin/sh
set -eu
pdflatex -interaction=nonstopmode -halt-on-error V1405Cas_layoutfix.tex
pdflatex -interaction=nonstopmode -halt-on-error V1405Cas_layoutfix.tex
pdflatex -interaction=nonstopmode -halt-on-error V1405Cas_layoutfix.tex
