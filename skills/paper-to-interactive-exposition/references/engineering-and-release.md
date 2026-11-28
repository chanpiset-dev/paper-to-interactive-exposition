# Engineering, testing and release

## Architecture

Prefer a simple static site when no server is needed. Separate editable content, shared styles, navigation, scripts, scientific models, workers, datasets, dependencies and tests. Use a documented deterministic build to assemble HTML if needed. Choose single scrolling article vs separate chapter pages according to length, performance and existing dependencies; a generated single page is fine if authors edit small source fragments. Do not create a framework or a build system without a benefit. Preserve stable IDs and URL hashes across refactors. Keep a single source of truth and avoid manually editing generated output.

Suggested adaptable structure:

```text
project/
  src/content/chapters/
  src/content/appendices/
  src/content/references/
  src/styles/
  src/scripts/
  src/workers/
  src/template.html
  data/                   # provenance and permitted datasets
  reproduction/           # reproducible scientific computations
  tools/                  # build and validation
  tests/
  docs/                   # generated static GitHub Pages output
  .github/workflows/      # build and validate
  README.md
  VERIFICATION.md
```

Use relative asset URLs compatible with repository subpaths; pin and license dependencies; do not expose secrets or private raw data. If offline output is requested, bundle required assets as permitted, test without network, and document external reference links separately. Avoid inline external fetch assumptions; `file://` may restrict modules and workers, so document local HTTP preview. A ZIP should include both authoring source and deployable output where appropriate. Do not imply that local verification proves remote deployment.

## Implementation preservation

Before targeted changes record baseline content hashes or semantic inventories of equation blocks, theorem statements, figures, scripts, IDs, controls and data. After changes compare them and document intentional differences. Byte comparison is useful for unchanged code; it cannot prove scientific validity. Preserve existing functions, events, script order, mathematical macros, worker initialization and relative paths. Do not change source references or mathematical semantics in a UI-only revision without approval.

## Performance

Measure on a consistent environment: startup, math typesetting, first useful render, expensive worker completion, interaction and memory if available. Defer expensive graphics and computations when appropriate; keep direct theorem links working, ensure figures initialize on arrival and preserve keyboard behavior. Stop offscreen playback. Accept changes only if measurement supports them or the tradeoff is explicit. Do not fabricate speed improvements or compare unrelated devices as a controlled benchmark.

## Verification matrix

1. Build/extraction: clean build, deterministic output, required files, valid local URLs and unique IDs, internal anchors and bibliography targets. Use `scripts/validate_site.py` on the published output for a lightweight static check.
2. Scientific: verify formulas and data provenance, exact benchmarks, independent recomputation, regression invariants, numerical stability and reproducibility; document parameter cases and tolerances.
3. Browser: load actual output via HTTP when available; verify math rendering, console errors, missing assets, deep links, search, disclosures, worker results, figure controls, reset, navigation, no unwanted page overflow. Inspect screenshots across desktop/tablet/mobile. Test keyboard and reduced motion; check accessibility with tools available.
4. Content: source ledger, theorem conditions, numbering, notation, source citations, no unintended text or math loss. Verify public URLs if allowed; distinguish link insertion from actual permission/access test.
5. Release: README with edit map, build/preview/test commands, dependencies, attribution, limitations, publication instructions; ZIP integrity, clean extraction and rerun. Provide actual artifact links only when created/verified. Do not push, share or deploy without explicit permission.

Record test name, command/environment, expected result, observed result and PASS/FAIL/NOT RUN. If browser unavailable, say so and provide a reproducible test plan rather than asserting rendering success. Treat performance and accessibility as measured evidence, not labels.

## Runtime architecture and mobile release gate

Read `mobile-stability.md` before choosing a page architecture or changing performance-sensitive code. Modular authoring is not runtime virtualization. Record budgets, baseline/candidate measurements and architecture tradeoffs. Test actual HTTPS deployment under its repository prefix, inspect workflow logs and deployed revision, and separate artifact availability failures from website defects. Require explicit physical-device evidence before claiming iOS crash resolution.

## Progressive mathematical rendering acceptance

For math-heavy pages follow `mathematical-exposition.md` and `mobile-stability.md` together. A display formula successfully rendered next to raw inline `\\(...\\)` is a release-blocking failure. Test mathematical content in paragraph text, lists, theorem statements, tables and collapsed disclosures across all sections. Wait for rendering completion after scroll or expansion, test deep links into proofs, re-expansion, copy and print. Investigate scheduler and root discovery before modifying mathematical text. Keep bounded rendering, retained TeX and stable numbering; record source-to-rendered preservation and performance separately.
