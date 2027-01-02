# Preprint workspace

Initial development template, aligned to project v0.3.3, not a submitted manuscript.
The APS PRD REVTeX 4.2 preamble and covariant notation follow Tim Gebbie's actual
`FrameCovariantCMBR-v1.tex` in the immutable source
[TG-FrameCovariantCMBR-v1.2.5-arxiv.zip](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/9c87471e930c0da0f4bce37f7b2bcafad14109a4/source/source-v1.2.5/TG-FrameCovariantCMBR-v1.2.5-arxiv.zip)
(Git blob 47c08de919f026bf5fe8b9a27558b1777e3def3b).

- main.tex: APS two-column source, deliberately limited to the established FLRW baseline.
- references.bib: project-specific bibliography.
- artifacts/: generated manuscript artefacts; no duplicate independent version of the figures.
- ../figures/FLRW-baseline-panel.pdf: original reproducible F1, included using a relative path.

Build from preprint/ with `latexmk -pdf -bibtex -outdir=artifacts main.tex`, using REVTeX 4.2 and APS bibliographic styles. At D8 the unchanged source compiled to two pages with Tectonic 0.17.0, REVTeX 4.2, BibTeX and the regenerated F1. Run `tectonic --keep-logs main.tex` from a disposable copy of this directory with the adjacent figures directory present. The latexmk route was not tested at D8. The draft predates P2 and retains historical statements about outstanding verification. Refer to the project audit for the current evidence. An arXiv or Overleaf archive should be self-contained and copy the designated generated figure with an adjusted relative path only at packaging time.

The preprint's scientific contents and title are working material for review. Do not submit or create an independent manuscript release until authorised.

The v1.8.0 documentation amendment adds the citation to Gebbie (2026), *Nonlinear almost-Ehlers–Geren–Sachs limits*, and states the invariant-face result in the caption. The template still describes the original FL comparison. For subsequent checks see the [figure evidence](../supplementary-materials/FIGURE-EVIDENCE.md#fig-2).
