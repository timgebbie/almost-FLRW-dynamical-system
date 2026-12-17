# Build and reproduce

Tested using Python 3.12.16 with pinned direct dependencies.

    python -m pip install -r requirements.txt
    python tests/check_flrw.py
    python tests/audit_long_interval.py
    python scripts/explore_flrw.py
    python scripts/make_panel.py

Expected outputs:
- diagnostics/P2-pilot.csv: exploratory long-interval comparison and documented relative precision limitation.
- diagnostics/P1-checks.txt: symbolic checks, exact-reference tests and short numerical integration.
- outputs/P1-trajectories.csv: analytic sampled density histories.
- figures/P1-geometry.{png,pdf}, P1-flow.{png,pdf}, FLRW-baseline-panel.{png,pdf}.

No source PDFs are needed by the scripts. In the private archive verify source bytes using `cd source && sha256sum -c SHA256SUMS`. Verify the snapshot manifest before rebuilding (regenerated file timestamps/metadata may differ). P2 remains outstanding.

For the preprint, use a TeX installation including REVTeX 4.2, APS bibliography styles and latexmk. From the preprint directory:

    latexmk -pdf -bibtex -outdir=artifacts main.tex

See preprint/README.md. Do not treat the template as a submitted preprint.
