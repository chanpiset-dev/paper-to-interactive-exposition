# Targeted revision prompt

Implement [version / revision name] using the approved findings [IDs].

Base version: [path or commit].
Scope: [specific chapters, figures, files or design elements].
Approved changes: [list].
Preserve: [source results, assumptions, proofs, equation numbers, links, data, numerical algorithms, controls, theme, language, bibliography exclusions].
Do not: [unapproved research claims, unrelated redesign, next chapter, deployment].

Before editing, inspect the actual base and relevant sources. Record a preservation baseline. Implement the approved changes, test the actual output, compare with the baseline and document any intentional differences. Report actual test results, failures, untested cases and remaining limitations. Deliver the updated artifact and clear next steps. Keep the prior version intact unless explicitly instructed otherwise.

For mobile/performance revisions, read the mobile stability guide, record a comparable baseline, distinguish confirmed causes from hypotheses, preserve scientific results and test repeated visits, direct anchors and real devices where available. Report resource measurements and any unverified iOS behavior. Do not claim deployment success until the workflow and hosted output are verified.

For mathematical-exposition revisions, read `references/mathematical-exposition.md`: separate complete visible formal statements from proof reasoning; use expandable proofs selectively; avoid numbered lists for short assumptions; make inline LaTeX reliable under progressive rendering. Record the exact raw-TeX reproduction, diagnose the root cause, and verify every chapter/appendix, links, print/copy and mobile regressions. Preserve research claims and provide a separate list of substantive proof gaps rather than silently fixing them.
