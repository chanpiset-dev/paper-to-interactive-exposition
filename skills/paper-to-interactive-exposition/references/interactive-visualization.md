# Interactive scientific visualization

## Choose visuals by purpose

Use a diagram for geometry/dependencies, an exact plot for an analytical relationship, a numerical solver for a discretized model, a stochastic experiment for sample-based quantities, an empirical chart for observed data, and a theorem-region diagram for proved classifications. Label conjectural regions as unknown. Avoid decorative or pseudo-scientific motion. If a static figure suffices, keep it static. Do not use image generation to substitute for precise plots or scientific data.

## Figure contract

Use templates/figure-spec.md. State the question before the figure and interpret the outcome nearby. Include the displayed quantity and formula, parameter units, source, fixed values, domain, initial/boundary conditions, legend, normalization and limitations. Distinguish analytical curve, illustrative schematic, precomputed result, live calculation and sample-based estimate. When comparing cases, synchronize time, axes, scales and observation points; label separate scales explicitly. Use fixed absolute scales for temporal magnitude comparisons, optional adaptive/log scales for spatial structure. Show saturation/clipping, and do not silently rescale or normalize away the scientific difference.

Default to one primary control and a meaningful starting state. Time-dependent simulations start at t=0 unless there is a clearly labeled reason not to. Provide Play/Pause, Reset, time scrubbing and useful speed settings where motion helps; no autoplay by default. Group secondary parameters behind one descriptive disclosure. Preserve advanced controls and provide valid parameter ranges, numeric values, units and input validation. Clearly separate physical time and playback speed. Extend simulations only where meaningful and computationally safe; do not claim unlimited computation. Show how settings affect the figure. When a dimension changes an underlying model, explain which quantities change rather than offering arbitrary options.

## Numerical validity

State algorithm and discretization, initial/boundary data, spatial/temporal resolution, stability and positivity restrictions, stopping criteria and regularization. Use actual data or reproducible algorithms; never invent computed output. Check implementation against exact formulas, analytic benchmarks, conservation/balance, signs, symmetry, zero-coupling cases and independent calculations. Separate spatial, temporal, domain, sampling and regularization errors. A single convergence plot is not a proof; report measured orders only for tested cases. Note compatibility assumptions, stochastic standard errors, weight concentration, random seeds and reproducibility when relevant. Compare microscopic and macroscopic models only when they use matching mathematical conditions. For Monte Carlo fields, estimate the correct expectation, not an unrelated particle density.

## Interaction and accessibility

Use accessible labels, keyboard-operable controls, focus indication, textual numerical summaries and meaningful canvas alternatives. Do not encode meaning by color alone. Make legends readable, axes consistent, and labels non-overlapping. On small screens stack comparison plots or offer a clear synchronized selector. Keep controls adjacent to the related figure; preserve settings during inspection. Stop off-screen animations and defer expensive computations if verified safe. Workers should return progress, support cancellation or ignore stale results, and avoid uncontrolled memory growth. Honor reduced-motion settings.

## Test cases per figure

Default load; reset; minimum/maximum/invalid inputs; playback pause and scrub; keyboard and touch; resize; hidden/expanded sections; mathematical invariants; identical-case comparison; error/failure behavior; performance; reference data reproducibility. Run relevant cases, log actual results and mark skipped tests. Avoid claiming all combinations were tested when only representative cases were checked.

## Resource lifecycle contract

Each costly figure must document lazy initialization, bounded display DPR/backing-store memory, resize coalescing, playback suspension, worker cancellation/termination, cache limits, disposal and restoration. Test returning to the figure repeatedly and backgrounding during computation. Distinguish display resolution from scientific resolution; retain seeds and numerical semantics. See `mobile-stability.md` for benchmarks and device checks.
