# Package verification

- PASS: static validator on a two-page fixture with working local assets and anchors.
- PASS: static validator rejects a fixture containing a duplicate ID, missing anchor and missing script.
- PASS: archive integrity and file presence verified after packaging.
- Scope: this is a reusable instruction package, not a generated scientific website. No actual paper-conversion run, agent installation, browser evaluation or cross-platform compatibility test was performed for this skill. Each future project must conduct its own scientific and browser verification.
- The master prompt is assembled from the skill instructions, reference guides and templates; it can be used without loading those separate files. The optional Python validator is distributed separately.

## Mobile stability guidance revision

This documentation revision incorporates lessons from the heat-equation exposition's mobile performance audit. It adds design-time resource budgets, lifecycle and architecture guidance, and a physical-device/hosted-release checklist. These are requirements for future projects, not a claim that this instruction package has itself been tested on iOS or that its use guarantees crash-free sites.

## Mathematical exposition guidance revision

This is a prompt/skill-documentation change. The new mathematical-exposition guide specifies theorem/proof separation, natural assumptions, inline/display LaTeX, progressive-rendering failure investigation, expandable proof semantics and full browser regression. The guide and standalone master prompt are reviewed for content agreement; no paper transformation or browser testing has been executed as part of this documentation-only change. Do not infer an iOS, MathJax or theorem-correctness certification for a future generated website.
