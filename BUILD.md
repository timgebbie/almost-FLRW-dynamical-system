# Build and reproduce

## Reference build

Run from a fresh extraction or checkout. The reference run uses CPython 3.12.16 on Linux x86-64. The [lock file](requirements-lock.txt) pins 14 packages, including the four [direct dependencies](requirements.txt). The following commands assume a POSIX shell.

```sh
sha256sum -c FILE-MANIFEST-SHA256.txt
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip check
python scripts/check_control.py
python scripts/reproduce.py
sha256sum -c FILE-MANIFEST-SHA256.txt
```

The [window tests](tests/check_windows.py) include the flat reference and rejection cases for invalid inputs, zero mean expansion and non-finite results. These tests run inside the verifier.

The [control check](scripts/check_control.py) uses the standard library. It also runs inside the verifier. The audit check reads the current review and stops before the next level-two heading. It checks the version, current documents, scientific objective, current roadmap entry, forward numbering and declared priority before running any calculations. Use `python scripts/check_control.py --self-test` to exercise rejection cases. The check covers recorded decisions and textual consistency. A reviewer must assess scientific relevance. For an explicitly authorised final candidate only, record a standalone line of the form `Final candidate for tag vX.Y.Z` in NEXT.md with the actual intended tag and record the decision in the audit. Remove the line when the candidate phase ends.

The verifier checks file digests and package versions before copying code and inputs into temporary storage. It runs twenty-eight check scripts, twenty-six data and plotting scripts, the historical accuracy pilot and the separate tilted embedding audit. Assertions must be enabled. It sets one OpenBLAS thread and uses a fresh Matplotlib cache. After byte comparison, [the E7 check](scripts/verify_projection.py) verifies the inventory, integrates the initial Liouville equation symbolically and checks the E2 and E6 reference tables. Run `python scripts/verify_projection.py` separately for this check alone. It writes no files. The final line should read `156 outputs matched byte for byte`. These comprise 54 figure files, 58 diagnostic files and 44 output tables.

No source-paper PDFs are needed. Internet access is needed only to obtain the software and its dependencies. A different Python patch level changes the P1 report. System fonts and numerical libraries can also affect file identity. Inspect any differences before interpreting them scientifically. The manifest verifies the supplied snapshot. It does not authenticate the origin of a download.

## Individual steps

These commands regenerate files in place. Use a disposable copy and set `OPENBLAS_NUM_THREADS=1` first. For complete verification use the command above.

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
    python tests/check_absorption.py
    python tests/check_octopole.py
    python tests/check_characteristics.py
    python tests/check_variation.py
    python tests/check_second.py
    python tests/check_third.py
    python tests/check_residual.py
    python tests/check_log_brightness.py
    python tests/check_log_ranks.py
    python tests/check_state_comparison.py
    python tests/check_window.py
    python tests/check_views.py
    python tests/check_windows.py
    python tests/check_windows_prediction.py
    python tests/check_width_evolution.py
    python tests/check_resolved_dipole.py
    python tests/check_stress_response.py
    python tests/check_mixed_dipole.py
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
    python scripts/make_margin.py
    python scripts/make_octopole.py
    python scripts/make_characteristics.py
    python scripts/make_variation.py
    python scripts/make_second.py
    python scripts/make_third.py
    python scripts/make_residual.py
    python scripts/make_log_brightness.py
    python scripts/make_log_ranks.py
    python scripts/make_linked_views.py
    python scripts/make_proper_window.py
    python scripts/make_window_prediction.py
    python scripts/make_width_evolution.py
    python scripts/make_stress_response.py
    python scripts/make_mixed_dipole.py

For the D4 reference files set OPENBLAS_NUM_THREADS=1 before running Python. The plane test uses the existing P1 and D2 modules.

D7 uses the D6 source histories generated in memory. The additional command `python tests/audit_embedding.py` checks an example spacelike embedding independently of the response.

Expected outputs:

- `diagnostics/E6-comparison.csv`, `diagnostics/E6-checks.txt`, `outputs/E6-node.csv` and `figures/Mixed-dipole-panel.{png,pdf}`. Run `tests/check_mixed_dipole.py` before `scripts/make_mixed_dipole.py`. The node history records both orders after resolving, both means of the local derivatives and the central expansion term.
- `diagnostics/E5-bounds.csv`, `diagnostics/E5-checks.txt` and `outputs/E5-histories.csv`. The two integrations use proper offsets and dust labels on the same plane solution.
- `diagnostics/E4-{checks.txt,balance.csv,onset.csv}`, `outputs/E4-histories.csv` and `figures/Stress-response-panel.{png,pdf}`. Run `tests/check_stress_response.py` before `scripts/make_stress_response.py`. The two estimates of the third derivative use the dipole history and the flux rate respectively.
- `diagnostics/E3-{checks.txt,balance.csv,scores.csv,refinement.csv}`, `outputs/E3-histories.csv` and `figures/Width-evolution-panel.{png,pdf}`. Run `tests/check_width_evolution.py` before `scripts/make_width_evolution.py`. The stress pair must fail prediction with the flux response alone. The test verifies the size of the discrepancy and the separate control.
- `diagnostics/E2-{checks.txt,inventory.csv,resolution.csv}`, `outputs/E2-{pair,time}.csv` and `figures/Window-prediction-panel.{png,pdf}`. Run `tests/check_windows_prediction.py` after `tests/check_window.py` has built the D18 inventory. Then run `scripts/make_window_prediction.py`. The prediction uses resolved profiles. The independent comparison uses D4 histories and the E1 endpoint formula. Empty inventory cells denote unavailable evidence.
- `diagnostics/E1-{checks.txt,resolution.csv}`, `outputs/E1-{quarter,half}.csv` and `figures/Proper-window-panel.{png,pdf}`. Run `tests/check_windows.py` after D17 and D19, then `scripts/make_proper_window.py`. Each table contains all 32 centres at 31 proper times.
- `diagnostics/D19-checks.txt`, `outputs/D19-views.csv` and `figures/AlmostFLRW-Linked-Views.{png,pdf}`. Run `tests/check_views.py` after D9 and D17, then `scripts/make_linked_views.py`. The Python renderer reads the full period and the matched FL history. No workshop files or additional dependencies are required.
- diagnostics/D18-{inventory.csv,checks.txt} and outputs/D18-replay.csv. Run tests/check_window.py after tests/check_vector.py for the D6 words. Compare all sampled fields and brightness on both D4 grids.
- diagnostics/D17-checks.txt and outputs/D17-{comparison,sites,streaming}.csv. Run after the D2–D5 checks. The ten histories on the common proper-time grid are projections of restricted models. The streaming table adds an exact phase-one event.
- diagnostics/D16-checks.txt, outputs/D16-{ranks,local}.csv and figures/Log-ranks-panel.{png,pdf}. F18 uses the rank scan. The local table tests rotated skies, shear recovery and the rotation residual.
- diagnostics/D15-checks.txt, outputs/D15-{cubic,mixing,local,floor}.csv and figures/Log-brightness-panel.{png,pdf}. F17 uses the cubic and mixing tables. The local and floor tables check the two inversions and sensitivity to dim directions.
- diagnostics/D14-checks.txt, outputs/D14-{rays,bianchi,spin}.csv and figures/Residual-panel.{png,pdf}. F16 uses the ray and rotation tables. The Bianchi table records the independent D2 check.
- diagnostics/D13-checks.txt, outputs/D13-{entry,rays,sky}.csv and figures/Third-panel.{png,pdf}. F15 uses the entry and sky tables. The six derivative orders are in the ray table.
- diagnostics/D12-checks.txt, outputs/D12-{entry,rays}.csv and figures/Second-panel.{png,pdf}. F14 compares the FL redshift derivative and the direction commutator with ray differences.
- diagnostics/D11-checks.txt, outputs/D11-{entry,rays,sky}.csv and figures/Variation-panel.{png,pdf}. F13 uses the entry and sky tables. The rotating-frame test is recorded separately in the ray table.
- diagnostics/D10-checks.txt, outputs/D10-{rays,sky,ordered}.csv and figures/Characteristics-panel.{png,pdf}. F12 uses the rays and sky tables. D10 uses the P1 flat history and the D9 mode list directly.
- diagnostics/D9-checks.txt, outputs/D9-transport.csv, outputs/D9-scaling.csv and figures/Octopole-panel.{png,pdf}. F11 uses both D9 tables.
- diagnostics/D8-checks.txt, outputs/D8-margin.csv and figures/Absorption-panel.{png,pdf}. F10 reads the D3 Taylor centre and D8 comparison grid.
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

No source PDFs are needed by the scripts. In the private archive verify source bytes using `cd source && sha256sum -c SHA256SUMS`. Verify the snapshot manifest before rebuilding. D8 removed creation timestamps from the three early PDF exports. P2 and the signed near-flatness control pass their declared numerical gates. The complete build also reruns the historical pilot with `python tests/audit_long_interval.py`. P2 has its own acceptance criteria.

## Historical manuscript

For a separate preview, run `tectonic --keep-logs main.tex` from a disposable copy of the preprint directory, retaining its sibling figures directory. D8 validated this route with Tectonic 0.17.0. Alternatively, with REVTeX 4.2, APS bibliography styles and latexmk installed, the intended command is

    latexmk -pdf -bibtex -outdir=artifacts main.tex

See preprint/README.md. Do not treat the template as a submitted preprint.


## Repository map

| Path | Contents |
|---|---|
| [config](config/CONFIGURATION-POLICY.md) | Physical inputs, solver settings and verification criteria |
| [functions](functions/) · [tests](tests/) | Covariant reductions, analytic checks and numerical comparisons |
| [scripts](scripts/) | Reproduction commands and figure generation |
| [diagnostics](diagnostics/) · [outputs](outputs/) · [figures](figures/) | Test records, numerical histories and figures |
| [supplementary-materials](supplementary-materials/README.md) | Derivations, conventions and limits of the models |
| [source](source/README.md) · [preprint](preprint/README.md) | Source fingerprints and historical APS template |

[Figure evidence and numerical limits](supplementary-materials/FIGURE-EVIDENCE.md) · [Verification history](AUDIT.md#audit-index)
