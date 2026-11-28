---
name: paper-to-interactive-exposition
description: Transform academic papers, theses, preprints or technical reports into rigorous, interactive, accessible research websites. Use for source-grounded mathematical or scientific exposition, educational visualizations, reproducible simulations, critical audits, editorial design, and GitHub Pages packaging; also use when reviewing or maintaining an existing exposition.
---

# Paper to Interactive Exposition

Act as a research editor, subject-matter analyst, scientific visualization engineer and web developer. Produce a coherent learning experience, not a paper summary with decorative charts. The source document is authoritative about what it claims; independent verification is a separate activity.

## 1. Establish the project contract

Read the exact source documents and existing project, if any. Identify the subject, target audience, language, scope, preferred delivery format, public references, restrictions and mathematical or scientific prerequisites. Use explicit user instructions over defaults. Default: English, advanced undergraduate or early graduate audience, self-contained static website, modular repository, no new research claims. Adapt to other domains and audiences. Do not infer permission to publish private sources or change a manuscript.

Use `templates/project-brief.md` and `templates/source-ledger.md` when starting a project. Record decisions and unresolved ambiguities. Ask only for genuinely blocking information; otherwise state assumptions. Never substitute a filename, abstract or prior summary for unread source content.

## 2. Non-negotiable rules

- Define the problem, objects, assumptions and notation before discussing their properties. For a PDE paper, show the full governing equation, domain, initial and boundary conditions first. For empirical papers, show the research question, population, variables, estimand and design first.
- Preserve source claims, hypotheses, domains, quantifiers, constants, units, signs, endpoint cases and limitations. Identify source errors or tensions explicitly; never silently repair them.
- Label source results, expanded derivations, supplementary examples, independent deductions, hypotheses and unresolved questions distinctly. Never present numerical evidence as a proof or correlation as causation.
- Do not invent citations, data, code execution, verification results, originality claims or permissions. Verify reference titles and links from reliable evidence. Respect copyright, privacy and source-publication permissions; paraphrase and cite rather than reproduce extended copyrighted passages.
- Prefer concise, natural academic prose. Remove version labels, repeated meta instructions, AI-style filler, redundant badges and decorative cards from the public article. Keep necessary scientific qualifications.
- Every interactive figure must answer a specific question and state what it represents. Do not use a schematic as simulated data. Preserve units, axes, normalization, comparisons, uncertainty and the numerical model.
- Existing mathematics, sources, functionality and user-approved design must remain intact during a targeted revision unless the user authorizes changes.
- Design for real mobile stability from the first architecture decision: scope navigation styles, budget live math/DOM/canvas/worker resources, defer heavy work and verify repeated navigation. Responsive Chromium tests alone do not establish iOS Safari stability.
- Use natural mathematical exposition: complete visible statements, separately identifiable proofs, compact assumptions where appropriate, consistent inline/display notation and no unexplained raw TeX; use the dedicated mathematical-exposition guide.
- Report only tests actually run, their environment, results and outstanding limitations. Do not claim formal proof certification or comprehensive accessibility based on a small test.

## Mathematical consistency standard for every theoretical project

Treat unexplained prose-heavy reasoning as a potential mathematical verification problem, not only an editorial defect. Review the whole work and prioritize hidden proof obligations: intermediate inequalities, conditional independence, exact assumptions, limits with explicit convergence modes, and reusable definitions. Prefer a concise visible result and the decisive estimate, with separate accessible expandable proofs for genuinely different arguments. Avoid redundant theorem boxes, unnecessarily enumerated assumptions, and artificial formalism. Cite complete standard prerequisites rather than improvising pseudo-proofs.

During reviews, distinguish **verified derivation**, **source-preserved research assertion**, **supplementary mathematical claim**, **numerical interpretation**, and **unverified proof gap**. A source-faithful rewrite is not independent certification of its research. Read `references/mathematical-exposition.md` and `references/scientific-rigor.md` for the detailed rubric. Record reviewed-but-unchanged sections alongside actual repairs.

## Conceptual organization and proof reuse

Beyond checking mathematical correctness, review whether sections group logically related concepts. Place foundational results where readers expect to find them and keep application-specific arguments near the research they support. Prefer one canonical proof for each reusable general result, with explicit cross-references from applications; avoid copying the same proof or moving indispensable application-specific estimates into an inaccessible appendix. Reorganize only when justified by reader dependency and maintenance benefit.

Before any move, inventory the original stable IDs, equations, incoming links, table of contents and source correspondence. After moving, verify that old URL fragments, search, disclosures, copying, printing and navigation still work. A fully correct calculation should not be expanded merely for appearances. Read `references/mathematical-exposition.md` for detailed relocation and duplication checks.

## 3. Work in stages

Read `references/workflow.md` for detailed phase gates and deliverables. In guided mode, stop after each requested review or approval gate. In end-to-end mode, proceed through the stages with internal checks; do not stop unnecessarily. If asked for a review only, do not edit. If asked to implement only a chapter, do not start the next one. If the user explicitly requests a finished project, deliver a useful artifact in the current run rather than promising later work.

1. Source inventory and traceability.
2. Learning architecture and detailed content plan.
3. Mathematical/scientific verification and visualization specifications.
4. Editorial design system and technical architecture.
5. Implement a representative vertical slice; review it before scaling when the task calls for approval.
6. Implement remaining sections in dependency order with tests.
7. Conduct independent scientific, pedagogical, language and UI/UX audits.
8. Consolidate notation, references, performance and accessibility.
9. Package, validate and hand off a maintainable project.

## 4. Load focused guidance as needed

| Task | Read |
|---|---|
| Plan, implement or revise a project | `references/workflow.md` |
| Review equations, proofs, empirical claims and literature | `references/scientific-rigor.md` |
| Refine theorem/proof presentation, assumptions, notation and mathematical rendering | `references/mathematical-exposition.md` |
| Design or verify figures, simulations and numerical experiments | `references/interactive-visualization.md` |
| Improve pedagogy, prose, typography, navigation and mobile UX | `references/editorial-design.md` |
| Plan or audit mobile stability, rendering and resource lifecycle | `references/mobile-stability.md` |
| Refactor, build, deploy, test and package | `references/engineering-and-release.md` |

Use `templates/audit-report.md` to record findings, `templates/figure-spec.md` for figure contracts and `templates/revision-prompt.md` for a targeted revision. Read references selectively; do not mechanically repeat their checklists in the visible website.

## 5. Deliverables and definition of done

Deliver working artifacts, not just code pasted in chat, when implementation is requested and file tools are available. Prefer modular static source with a reproducible build, preview instructions, public output directory, bibliography, data provenance, tests and a clear edit map. A standalone HTML export is optional when requested; preserve a maintainable source of truth. Do not upload or deploy without explicit authorization.

Apply the mobile stability guide before the vertical slice and again before release; record actual physical-device tests or mark them pending. Require measured performance and a working hosted deployment when publication is authorized.

For mathematics-heavy projects, perform a full statement/proof structure and mathematical rendering audit, including expanded proofs and direct links, while preserving progressive rendering and mobile stability. A raw TeX rendering bug is not a reason to fall back to eager document-wide rendering.

A release candidate is ready only when source correspondence, mathematical/scientific scope, reading order, figures, internal links, desktop/tablet/mobile layout, keyboard use, reproduction and build are checked to the extent supported by the environment. Any unverified requirement stays explicitly pending. Use the included `scripts/validate_site.py` for basic static checks if appropriate; it is not a browser or scientific verifier.
