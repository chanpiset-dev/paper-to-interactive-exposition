Transform the supplied academic paper into a rigorous, interactive educational website following the complete Paper to Interactive Exposition skill or MASTER_PROMPT.md.

Project configuration:


- Subject: Mathematics.
- Target audience: Advanced undergraduates and graduate students.
- Website language: English.
- Workflow: Guided development with approval gates.
- Supplementary research: No new research results.
- Design: Refined editorial academic website inspired by Distill.
- Output: Modular GitHub Pages-ready project and complete ZIP archive.

Preserve mathematical and scientific accuracy, source correspondence, precise notation, reproducible visualizations and accessibility. Avoid unnecessary complexity, AI-style wording and decorative clutter.

For mathematical content, follow natural textbook writing: concise related assumptions in prose, visible complete statements and separately identified optional proofs; distinguish derivations, sketches and formal proofs. Typeset every mathematical variable consistently and verify actual inline/display MathJax rendering in visible content and expanded proofs. Investigate raw TeX instead of reverting to eager rendering.

Audit mathematical substance across all relevant sections and appendices, not only main theorems. Replace proof-by-prose with necessary intermediate equations, explicit estimates, valid hypotheses and convergence justifications. Keep distinct substantial proofs independently expandable while leaving results visible; avoid theorem-box inflation and textbook-length detours. Flag any research-altering discrepancy rather than silently revising source claims.

Review conceptual organization independently of mathematical correctness: place reusable prerequisites in a natural foundational section, cite one canonical proof from applications, and preserve the specialized estimates that validate each application. Avoid mixing unrelated theorems within one subsection. When moving material, keep stable anchors/equation numbers and verify all cross-references, deep links, search and proof interactions. Do not lengthen a correct concise proof only to increase formalism.

Design for mobile stability from the start: budget DOM/math/canvas/worker resources, use bounded progressive rendering, scope navigation CSS, and evaluate separate chapter pages when needed. Verify actual browser performance, scientific results, deep links and hosted deployment; distinguish WebKit emulation from physical iOS Safari testing.

Begin with source analysis and a detailed educational structure. Do not implement the website until the structure is approved.