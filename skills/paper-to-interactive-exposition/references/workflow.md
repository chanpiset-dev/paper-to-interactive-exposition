# Workflow and approval gates

## Phase 0 — Contract and sources

Inspect uploads, exact revisions and any existing files. Record title, author, year, DOI or approved public URL, version, pages, equations, tables and figures. Distinguish accessible source material from unavailable references. Extract source claims into a ledger; if text is garbled inspect the original page image. Ask before exposing private files, copyrighted figures or personal data. For empirical work, record dataset permissions and the distinction between raw, processed, simulated and unavailable data.

## Phase 1 — Learning architecture

Design the sequence by intellectual dependency, not automatically by paper section order. Identify the central question, intended reader, prerequisites, primary claims, proof or evidence mechanisms and limitations. Give each chapter a unique role. Use a dependency map to detect cycles, missing lemmas and premature notation. Choose chapter count based on the paper; never force a fourteen-chapter structure.

A useful adaptable progression: problem and model → concrete intuition → precise definitions → principal results → proof/evidence and mechanisms → alternative interpretations and experiments → extensions and limitations → references. A short paper may fit one article with sections. A survey may instead use thematic chapters. First explain the governing equation or study design; then compare models. Preview results in plain language only after the reader knows what the claims concern.

Deliver a detailed outline with objective, prerequisites, key equations/claims, proof/evidence, examples, figures, source mapping and dependencies for each section. Review scope before implementation in guided mode.

## Phase 2 — Scientific content design

For each section, specify first-use definitions, theorem assumptions or empirical methods, mathematical derivations, examples, citations, limitations and appendix material. Reconstruct missing intermediate steps without pretending that new deductions were in the paper. If proof repair is requested, show the original issue and explicitly label the correction. Use a source-to-website claim ledger. Verify claims independently where possible. Read scientific-rigor.md.

## Phase 3 — Visualization design

Prepare a figure contract for each visual. Select figures by educational necessity; do not aim for a quota. Specify exact equations or data, dimensions, units, defaults, range, algorithms, time handling, expected behavior, accessibility and validation. Classify schematic, exact, numerical, stochastic, empirical or theorem classification. Choose one primary interaction and hide advanced controls. Read interactive-visualization.md.

## Phase 4 — Design system and architecture

Create a representative article layout with prose, display math, theorem/proof or evidence, figure, navigation and mobile view. Choose typography, spacing, color, graph standards, disclosure and accessibility conventions. Distill-inspired means integrating exposition and figures, not reproducing its design or adding animations for decoration. Decide static modular architecture early to avoid a monolithic source. Record fonts and dependencies and their licenses. Read editorial-design.md and engineering-and-release.md.

## Phase 5 — Vertical slice

Implement a complete representative section with real content and working interactions, not placeholders presented as final. Open/render the actual artifact, check mathematical rendering, default controls and responsive layout. Review against the exact source. In guided mode wait for approval; in end-to-end mode fix blocking problems and proceed. Version deliverables and preserve previous work.

## Phase 6 — Remaining content

Build in dependency order, updating shared symbols, theorem IDs, figure IDs, navigation, cross-references and source ledger. Reuse shared code. Test each batch. Do not repeatedly rewrite approved chapters. Add meaningful transition paragraphs rather than templated chapter labels. Recompute numerical results from documented inputs; if data are unavailable, label demonstrations as synthetic or illustrative.

## Phase 7 — Separate audits

Perform distinct passes, not a single generic review:

- Scientific: inspect every principal claim, its assumptions, proof or evidence, endpoints, limiting steps, source correspondence and supplementary claims. Review dependency chains and source discrepancies. Verify externally when requested; absence of a matching search hit is not novelty evidence.
- Pedagogical: read in order as a first-time target reader. Flag equations introduced too late, undefined symbols, unexplained claims, missing motivation, duplicate material and unjustified prerequisites.
- Language: replace ambiguous phrases with precise explanations; remove unnecessary metadata, filler, revision history and repetitive captions; preserve qualifications.
- UI/UX: inspect actual screenshots and interactions at desktop, tablet and mobile widths; identify visual clutter and readability issues, not just CSS properties.
- Engineering: run build, static checks, browser regression, scientific checks, reproduction and performance measurements. Record skipped or failed tests.

Use severity P0 (invalid claim, broken interaction, lost content, publication/privacy issue), P1 (important usability or proof clarity), P2 (polish). For review-only requests produce the report and a prioritized implementation brief, not modified files. Fix P0 before release. After approval implement only selected changes and run regression checks.

## Cross-section mathematical consistency checkpoint

For mathematics-heavy or theoretical-science work, include a dedicated pass after the scientific audit and before consolidation:

1. Inventory every main and appendix section, including material already considered polished; classify statements and proofs, and mark unchanged sections explicitly.
2. Rank missing assumptions, unexplained estimate transitions, inconsistent definitions, improperly claimed convergence, and prose mixing distinct arguments by severity.
3. Correct local exposition issues with precise intermediate mathematics and short readable transitions. Preserve source-level research theorems and flag substantive contradictions for author review.
4. Split substantial independent proofs into independently accessible disclosures where the UI supports it; keep statements and hypotheses visible.
5. Cross-check notation, normalizations, coefficients and citations across chapters, appendices and interactive models.
6. Re-test actual expanded proofs, deep links, keyboard/touch, search, math rendering, print, equations and mobile layouts. Distinguish simulated viewport tests from physical-device tests.

This gate is not permission to add theorem counts, repeat textbook chapters or inflate the monograph. Its goal is **greater mathematical verifiability with less redundant prose**.

## Cross-section conceptual organization checkpoint

After the mathematical rigor pass, verify that the **location and reuse** of results are coherent:

1. Build a dependency map of general definitions and theorems versus their specialized applications.
2. Identify sections mixing unrelated topics and abstract proofs duplicated across chapters. Do not presume either is incorrect mathematically.
3. Consider moving a reusable result to its natural foundational home; choose *retain* if relocation would disrupt the established learning flow without clear benefit.
4. Preserve one canonical proof; leave application-specific verification and nontrivial estimates in the research chapter, with links to prerequisites.
5. Build a before/after map of equation/fragment IDs, incoming links, theorem catalogue, notation, contents and search labels; retain old link targets wherever possible.
6. Regression-test direct old links, history, moved-proof disclosure, math typesetting, search, print, keyboard/touch and mobile width. Document any intentionally changed link and unavoidable limitation.

This checkpoint improves *logical architecture*, not theorem count. A concise, correct proof is a positive result and should generally remain unchanged.

## Phase 8 — Consolidate

Keep original theorem statements identifiable. Centralize repeated arguments and notation without losing context. Add a theorem/claim index when useful. Match visible headings, navigation labels and semantic cross-references. Confirm bibliographic records and publication statuses; remove internal filenames and references the user explicitly excludes. Do not claim external access unless tested. Preserve meaningful limitations of numerical and empirical evidence.

## Phase 9 — Handoff

Deliver ZIP or repository patch plus README, source map, build commands, data provenance, tests and verification report. Include generated static pages if useful. Explain the source of truth, what was tested, any decisions made, and what remains pending. Do not silently publish or mutate remote repositories. If the user wants a standalone file, build an offline export when feasible; distinguish it from the editable project.

## Cross-phase mobile stability gate

In phases 0–1 record target devices and resource budgets; in phases 3–4 estimate figure allocation and choose publication architecture using `mobile-stability.md`. In phase 5 test a representative heavy slice at phone/tablet widths and WebKit if available; in phase 6 measure cumulative growth as sections are added. In phases 7–9 run the mobile acceptance matrix, scientific regression and hosted deployment checks. Treat reproducible crashes, blocking overlays and content loss as P0. Physical iPhone tests unavailable to the agent remain explicitly pending, not passed.

## Cross-phase mathematical exposition gate

During phases 1–2 inventory principal results, proof dependencies, source notation and supplemental prerequisite results. Use `mathematical-exposition.md` to select a natural, not mechanical, statement/proof style before the vertical slice. Phase 5 must render both inline and display math within prose, theorem blocks and a closed/reopened proof. Phase 6 should preserve a separate visible statement and a complete, independently reachable proof for each formal result. Phase 7 must audit every section/appendix for vague or overlong arguments, short hypotheses unnecessarily enumerated, raw TeX, nested rendering and proof disclosure semantics. Phase 8–9 must verify all math by scrolling the built site and waiting for progressive rendering, not by merely checking source delimiters.
