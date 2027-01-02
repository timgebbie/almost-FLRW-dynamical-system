# Configuration policy — v1.11.0

The [project policy](../VERSION_POLICY.md#2-version-conventions) governs the three-part version. The [control check](../scripts/check_control.py) runs before reproduction and checks current metadata, the objective, priority and review state. Preserve the original label and commit when reconciling history. Document a maintainer-approved change of convention or scientific objective before updating a protected reference. A successful check cannot authorise that change.

| Controlled item | Authoritative path |
|---|---|
| Version and scientific scope | VERSION; PROJECT-PLAN.md |
| Exact equations, order, domain | [Supplementary derivations](../supplementary-materials/README.md) and [implementation](../functions) |
| Initial data, domain and numerical settings | Stage JSON files in this directory. The stage descriptions below identify shared inputs. |
| Runtime dependencies | requirements-lock.txt (reference environment), requirements.txt (direct pins), diagnostics/P1-checks.txt |
| Verification and outputs | [Tests](../tests), [diagnostics](../diagnostics), [output tables](../outputs) and [the reference build](../BUILD.md) |
| Camera, colours, arrows and layout | [Figure scripts](../scripts) and the [linked-view conventions](../PROJECT-PLAN.md#accepted-fixed-resolution-representation) |
| Reproduced figures | [Rendered files](../figures) and [evidence by figure](../supplementary-materials/FIGURE-EVIDENCE.md) |
| Preprint source and artefact provenance | preprint/ |
| Frozen source fingerprints | source/SHA256SUMS |
| Snapshot integrity | FILE-MANIFEST-SHA256.txt |
| Project audits and correspondence | [Audit plan](../AUDIT-PLAN.md), [custody](../CUSTODY.md), [channel identifiers and checksums](../stream/README.md) |

The density order is always m,r,k,Lambda; N=ln(a/a0), with N0=0. The dilution exponents are a mathematical constant, not a tunable parameter. The flat setting agrees with the CMBR repository’s stamped Planck-normalised photon-only model; open settings are illustrative. The background is not a new cosmological fit. The portrait and smoke-test inputs are now read from config/p1.json. The camera and figure text remain in the plotting scripts; captions must be checked whenever these inputs change. Do not clip or project numerical densities to conceal drift. The P2 tolerances, gates and physical unit scale are explicit in config/p2.json; the common exponential scale is chosen from the active dilution exponents and direction only. Independent physical and raw normalised states are compared before any interpretation.

The signed control fixes matter, photon and H0 reference values from P1, reads offsets, solver settings and numerical gates from config/near-flat.json, and compensates each offset with Lambda. It certifies the expanding positive-denominator interval before integrating; the nonnegative P1/P2 domain is not broadened. Offsets are illustrative, not observational posterior draws. Do not use logarithms of negative curvature contributions or integrate across a zero of H.

D1 uses config/d1.json to specify manufactured-jet seed and amplitudes, quadrature, rational test rank range, initial shear/quadrupole amplitudes and residual tolerance. The manufactured angular tests are local analytic consistency checks, not evolved Einstein–Liouville solutions, and the separate Bianchi data use the fixed physical Planck-projected FL densities and Lambda in reference Hubble units. No finite angular hierarchy truncation is proposed.

D2 uses config/d2.json for anchored cohorts, signed initial data, solver settings, angular quadrature, independent error budgets, tangent comparison and finite-domain guards. Href is the FL reference at each anchor; actual H follows the constraint. The early cohort is a collisionless toy, not real pre-decoupling dynamics. No projection or finite angular-rank truncation.

Changes to equations, conventions, parameter defaults or solver tolerances require a comparison with the preceding result and an explicit record in the changelog. Preserve prior accepted snapshots. Run the checks and regenerate designated figures/data after each affected change; mathematical failures are recorded, not suppressed. Numerical comparisons are tolerance based; byte-level figure equality across renderers/platforms is not guaranteed. Manifest fingerprints identify the delivered files, not universal reproducibility of binary renderings.

The [release review](../RELEASE-READINESS.md) covers all stages through D8. The [licence](../LICENSE.md) covers only the original Python code. The repository excludes frozen source PDFs; the private archive retains and verifies them. Do not change repository visibility, licence, tags or distribute source PDFs without authorisation. See VERSION_POLICY.md.

D3 uses config/d3.json for integer modes, phase, angular quadrature, Taylor truncation and tolerance. The degree-seven mode and epsilon=1/k define this analytic family. Changes to the family require rederivation. F5 shows comoving derivatives.

D4 uses config/d4.json for the two anchor epochs, mode, amplitude, sampling and resolution settings. functions/plane.py defines the dust-frame evolution. tests/check_plane.py gates the base and reference grids and records coarse sensitivity. scripts/make_plane.py plots the two configured anchors. Treat the early comparison as a toy.

D5 uses config/d5.json and tests/check_regular.py. The optional observer in functions/plane.py records additional diagnostics. F1b uses the exact P1 kernel and illustrative seeds in scripts/make_faces.py. F7 uses scripts/make_regular.py. No new observational parameter fit.

D6 uses config/d6.json, functions/vector.py, tests/check_vector.py and scripts/make_vector.py. Keep nonzero integer modes, the two D2 anchors and the three listed angular orders for these reference tables. The figure uses positive tilt 0.01. Distinguish finite initial data from linear trajectories.

D7 uses config/d7.json with the D6 photon solver settings, functions/stretch.py, tests/check_stretch.py and scripts/make_stretch.py. The fixed mode pair, polarisation and tilt are source choices. Preserve the distinction between these and regional almost-EGS bounds.

D8 uses config/d8.json, functions/absorption.py, tests/check_absorption.py and scripts/make_margin.py. Keep the synthetic matrix grid separate from the D3 control. The plotted boundary is analytic.

D9 uses [d9.json](d9.json) for the local angular tests, the independent flux projection, phase quadrature and mode sample. [Fig. 11](../scripts/make_octopole.py) reads both D9 tables. Fix the comparison parameter at 1/k for all three families. Changing the sky profile or its scaling requires a new analysis. The additional test has no effect on the D3 inputs.

D10 uses [d10.json](d10.json) for the incoming section, finite fourth moment, sky quadrature, sampling, angular tests and tolerances. The ordered comparison inherits the [D9 modes](d9.json) and [P1 flat history](p1.json). The section depth must be below unity. The [test](../tests/check_characteristics.py) evaluates all 15 words using the longitudinal projected derivative and the dust proper-time derivative. Separate the exact FL control from the manufactured deflection and redshift tests.

D11 uses [d11.json](d11.json) for the ray family, tilted plane, differentiation steps, angular range, seed and gates. The curved section, fourth moment and sky grid come from [D10](d10.json). The [test](../tests/check_variation.py) doubles both angular resolutions and compares two difference steps against projected propagation. Preserve the separate status of the FL calculation, the flat kinematic check and the prescribed angular maps.

D12 uses [d12.json](d12.json) for the independent seed, difference steps, numerical tolerances and minimum response to omitted terms. It reuses the [P1 flat history](p1.json), [D10 section](d10.json) and [D11 frame, sampling and solver tolerances](d11.json). The [test](../tests/check_second.py) compares both derivative orders. Report component errors separately from rest-space norms. Keep the FL and flat kinematic controls distinct.

D13 uses [d13.json](d13.json) for three difference steps, the independent seed, section bend, quadrature orders, gates and manufactured modes. It inherits the flat density history from P1, FL section from D10, rotating frame and sampling counts from D11 and background solver tolerances from D12. The [test](../tests/check_third.py) reduces the FL cosine range to leave room for the full stencil. Preserve the distinction between the FL history, flat kinematic frame and manufactured angular weight.

D14 uses [d14.json](d14.json) for sky resolutions, derivative steps, inlet distances, algebraic rotation rates, seed and tolerances. The [test](../tests/check_residual.py) takes the velocity gradient and tilt from D11. The D2 comparison uses the present cohort, reference solver, isotropic incoming brightness, extreme signed shears and the zero control. Keep the kinematic frame, the homogeneous Einstein–Liouville solution and the prescribed quadrupole tests distinct.

D15 uses [d15.json](d15.json) for the two sky resolutions, amplitude grids, brightness floors, random local data, tolerances and minimum singular value. Keep the exact cubic amplitude seven in the grid. The [test](../tests/check_log_brightness.py) requires rejection at that singular point and compares the two inversions on common regular data. The logarithmic calculation requires strictly positive brightness. Do not insert a numerical floor into the sky.

D16 uses [d16.json](d16.json) for the signed amplitude grid, two angular grids, rotated trials, seed and numerical margins. Preserve the controls at −10.5, 0 and 7. The [test](../tests/check_log_ranks.py) uses angular RMS for every rank. It checks the analytic minima independently of the amplitude grid.

D18 fixes the DOP853 relative tolerance in [d18.json](d18.json) and uses one tenth of it as absolute tolerance. Inherit the D17 present anchor and spatial tolerance and the D4 time grid, mode, base and reference grids. Replay zero, nominal, half and reversed amplitudes. The [check](../tests/check_window.py) uses the ordered D6 words. These tolerances test numerical agreement only.

D17 uses [d17.json](d17.json) for the common present anchor, D2 shear control, clock interpolation grids, D3 mode and tolerances. Inherit the P1 flat sources, D2 reference solver and D4 mode, amplitude, proper duration and grids. The [test](../tests/check_state_comparison.py) reads the D2, D4 and D5 histories. Keep spatial node signs, the independent FL control and the early-epoch exclusion explicit. Changes of spatial resolution here test numerical accuracy only.

D19 inherits the P1 flat reference, D4 mode, amplitude and reference grid, D17 anchor and tolerances and D18 replay tolerance. The [test](../tests/check_views.py) retains one period and checks the initial fraction acceleration using the first six proper times and the D17 matching tolerance. The [renderer](../scripts/make_linked_views.py) fixes the analytic FL display interval, camera, axis factors and 17 visible tracks. A change of viewpoint affects presentation. A change of physical resolution requires a separate model and comparison.

E1 fixes proper widths as fractions of the **initial** D4 wavelength. [e1.json](e1.json) sets the two fractions, number of centres per period, three quadrature orders, D18 replay sampling, log-width differentiation step, figure time and verification tolerances. [The check](../tests/check_windows.py) uses the present D17 anchor, D4 base and reference integrations and the D18 tolerance. Nearby derivative samples only check the local width derivative. Keep physical length, discretisation and the independent half-amplitude run distinct.

E2 uses [e2.json](e2.json) with the D4 and E1 inputs. Keep the E1 proper lengths fixed across profiles. The anchor, dipole amplitude and mode, two independent brightness profiles, expansion normalisation, step in log width, grids, sampling and error tolerances are explicit. The D4 step count is doubled for the E2 area check. The two phase runs use 16 steps with nine stored times on the short initial interval. [The predictors](../functions/window_prediction.py) use instantaneous profiles and the central longitudinal distance measure. Additional widths provide separate inputs. The time samples and endpoint rates in [the check](../tests/check_windows_prediction.py) are for scoring only. Preserve all [62 inventory rows](../diagnostics/D18-inventory.csv) for each profile and width, including unassessed entries.

E3 adds [e3.json](e3.json) to the D4, D18, E1 and E2 controls. Keep the anchor class, input band, sampling, amplitudes, initial width difference, onset refinement and error limits fixed for comparison. [The forecast](../functions/width_evolution.py) can use the two initial profiles and their specified responses only. The extra stress response is a separate control. Later widths and the independent D4 history enter [scoring](../tests/check_width_evolution.py) only. Preserve both onset resolutions.

E4 adds [e4.json](e4.json). Preserve the E1 lengths, E2 centres, expansion scale and mode, and the flat D4 anchor. The octopole pair, half amplitude, FL and mixed controls share the same [stress calculation](../functions/stress_response.py). The [test](../tests/check_stress_response.py) checks angular projection against the local equation, tracks area and constraints, and compares time and width differences. The isolated contribution at the anchor is the target. Use the mixed case to exercise the other terms.

E5 reuses the D4 reference spatial and angular grids, E1 proper lengths and quadrature, E2 expansion scale and mode, and E4 interval and amplitude. [The comparison](../tests/check_resolved_dipole.py) samples 16 equispaced sites over one wavelength at zero, full, half and quarter amplitude. It compares two integration variables, two time strides and the analytic initial value. The input amplitude does not specify the regional smallness parameter.

E6 uses the D4 reference grid and E2 finer grid, E1 lengths and quadrature orders 24 and 36, the E2 dipole amplitude, wavenumber, anchor and expansion scale, and the E4 duration and output intervals. [The test](../tests/check_mixed_dipole.py) evaluates every grid centre. It checks the original E2 family and an independent constraint-compatible choice with initially uniform longitudinal expansion. [Fig. 24](../figures/Mixed-dipole-panel.pdf) uses the latter with positive amplitude. The physical coefficients, tests and figure must use the same node and derivative order.

The v1.10.1 correction rejects non-finite window inputs and results, empty centre or width vectors, invalid quadrature orders and undefined shear normalisation at zero mean expansion. [Regression checks](../tests/check_windows.py) exercise the physical domain. No solver, tolerance, valid initial state or proper length changed.
