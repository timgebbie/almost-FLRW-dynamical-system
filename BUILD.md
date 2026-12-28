# Build and reproduce

Tested using Python 3.12.16 with pinned direct dependencies.

    python -m pip install -r requirements.txt
    python tests/check_flrw.py
    python tests/check_p2.py
    python tests/check_near_flat.py
    python tests/check_transverse.py
    python tests/check_bianchi.py
    python tests/check_regional.py
    python tests/check_plane.py
    python tests/check_regular.py
    python tests/check_vector.py
    python tests/check_stretch.py
    python scripts/explore_flrw.py
    python scripts/make_panel.py
    python scripts/make_histories.py
    python scripts/make_near_flat.py
    python scripts/make_bianchi.py
    python scripts/make_regional.py
    python scripts/make_plane.py
    python scripts/make_faces.py
    python scripts/make_regular.py
    python scripts/make_vector.py
    python scripts/make_stretch.py

For the D4 reference files set OPENBLAS_NUM_THREADS=1 before running Python. The plane test uses the existing P1 and D2 modules.

D7 uses the D6 source histories generated in memory. The optional command `python tests/audit_embedding.py` checks an example spacelike embedding independently of the response.

Expected outputs:

- diagnostics/D7-checks.txt, outputs/D7-response.csv and figures/Stretch-panel.{png,pdf}.
- diagnostics/D6-checks.txt, diagnostics/D6-{cases,ordered,words}.csv, outputs/D6-history.csv and figures/Tilted-vector-panel.{png,pdf}. Use OPENBLAS_NUM_THREADS=1 before launching Python for the reference build.
- diagnostics/D5-checks.txt, diagnostics/D5-cases.csv, outputs/D5-history.csv, figures/Regularity-panel.{png,pdf} and figures/FL-invariant-faces.{png,pdf}. Set OPENBLAS_NUM_THREADS=1 for D4 and D5.
- diagnostics/D4-checks.txt, diagnostics/D4-resolution.csv, outputs/D4-plane.csv and figures/Plane-response-panel.{png,pdf} contain the plane benchmark and F6.
- diagnostics/D3-checks.txt, diagnostics/D3-streaming.csv and figures/FL-streaming-panel.{png,pdf} cover the regional obstruction and F5.
- diagnostics/D2-{checks.txt,cases.csv,summary.csv,models.csv,tangent.csv}: full restricted trajectory verification and tangent comparison.
- outputs/D2-histories.csv; figures/Bianchi-I-transverse-panel.{png,pdf}: F4 exact Bianchi I trajectory study.
- diagnostics/D1-{checks.txt,angular.csv,initial-states.csv}: equation projection, symbolic consistency and homogeneous initial-data checks (no trajectory integration).
- diagnostics/near-flat-{checks.txt,cases.csv,summary.csv,models.csv,sensitivity.csv}: signed-domain, independent ODE and sensitivity evidence.
- outputs/near-flat-histories.csv; figures/FLRW-near-flat-panel.{png,pdf}: nine signed/flat histories and F3.
- diagnostics/P2-pilot.csv: frozen v0.3.3 exploratory comparison, not overwritten by P2.
- diagnostics/P2-checks.txt, P2-cases.csv, P2-summary.csv: complete P2 verification and solver sensitivity.
- outputs/P2-histories.csv: all 15 raw/physical/analytic histories for the tight DOP853 setting.
- figures/FLRW-history-panel.{png,pdf}: F2 density and deceleration histories.
- diagnostics/P1-checks.txt: symbolic checks, exact-reference tests and short numerical integration.
- outputs/P1-trajectories.csv: analytic sampled density histories.
- figures/P1-geometry.{png,pdf}, P1-flow.{png,pdf}, FLRW-baseline-panel.{png,pdf}.

No source PDFs are needed by the scripts. In the private archive verify source bytes using `cd source && sha256sum -c SHA256SUMS`. Verify the snapshot manifest before rebuilding (regenerated file timestamps/metadata may differ). P2 and the signed near-flatness control pass their declared numerical gates. The optional historical pilot can be reproduced with python tests/audit_long_interval.py; it regenerates the earlier pilot record and is not required for P2.

For the preprint, use a TeX installation including REVTeX 4.2, APS bibliography styles and latexmk. From the preprint directory:

    latexmk -pdf -bibtex -outdir=artifacts main.tex

See preprint/README.md. Do not treat the template as a submitted preprint.
