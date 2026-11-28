# Mathematical exposition and proof presentation

## Purpose and scope

Use for mathematically dense papers, theorems, proofs, mathematical appendices, equation-heavy captions or repairs to mathematical rendering. Adapt depth to the target reader. A professional mathematical article favors precise statements, economical prose and transparent proofs—not maximum enumeration, maximum display math or mechanical theorem boxes. The same principles can be adapted to formal statistics and theoretical computer science; do not impose them on empirical sections where claims are supported by data rather than proofs.

## Statement, proof and application

- Give a formal theorem, lemma, proposition or corollary an identifiable, complete statement with all necessary hypotheses, quantifiers, domain, regularity, parameter range, conclusion and endpoint qualifications **visible without opening anything**. Preserve stable IDs/numbering and primary-source attribution.
- Separate proof reasoning from the statement; a proof may be visible when short and essential or individually expandable when lengthy, standard/prerequisite or technical. Never hide essential hypotheses or conclusions.
- Label **Proof**, **Proof sketch**, **Proof idea** and **Derivation** accurately. A complete proof must justify every nontrivial implication and limiting step; do not relabel an incomplete outline as a proof. If a gap is found, flag it and do not silently assert a repair.
- Keep the principal proof roadmap visible; link later or earlier proofs from the theorem. Place brief specific applications and remarks after the result rather than embedding them in the formal statement. Cite precise chapters, propositions or equations rather than "used throughout".
- Theorem, definition, remark and example hierarchy should mostly be typographic. Avoid repetitive colored cards, boxed minor identities and artificial labels like "Assumptions" or "Conclusion" on every small result.
- For appendices, present standard results as reusable precise references, with short proof or expandable complete proof where useful; avoid a running essay that mixes statement, proof and application in a single paragraph.

## Natural assumptions and formula placement

Prefer compact prose for several short, related hypotheses. Example (in source HTML): `Let \\(p,q>1\\) satisfy \\(p^{-1}+q^{-1}=1\\). If \\(f\\in L^p\\) and \\(g\\in L^q\\), then ...` rather than three separate roman-numbered lines. Enumerate substantial independent hypotheses, alternatives, reusable conditions or assumptions referred to individually. Do not force enumeration to count conditions.

Use inline mathematics for variables, elementary conditions and brief expressions; display principal conclusions, governing equations, substantive identities, integral formulas, significant estimates and multi-step deductions. Align a calculation only when its progression needs explanation. Do not split a natural sentence into many displays or pack a technical multi-step proof into dense inline TeX.

For a differential Grönwall statement, natural prose can name the assumptions, then display the differential inequality and the final estimate. Put the integrating-factor calculation in a separate **Proof** section. For a Hölder statement, a single sentence can state conjugate exponents and function-space membership, followed by the displayed conclusion. These are editorial examples, not authority to change a source theorem.

## Mathematical notation and source editing

Use the project's supported MathJax/KaTeX delimiters consistently (for example `\\(...\\)` for inline and `\\[...\\]` for display). Every mathematical variable in prose, theorem headings and mathematical captions should be properly typeset when the target supports it. Use `\\(L^q\\)`, not Unicode superscript substitutes or plain `L^q` in mathematical prose. Preserve original definitions, spelling of symbols, normalizations, macro conventions and equation tags. Canvas labels, plain-native selects, program code and accessibility text may need another safe representation; **do not insert unsupported LaTeX blindly**. Differentiate code examples or literal source from typesetting failures. Never do indiscriminate regex replacements over HTML, JavaScript, attributes, bibliography or existing TeX.

Audit each statement, proof and appendix for undefined symbols, missing mathematical structure, inconsistent notation, vague transitions, over-enumerated short conditions, excessive text and the exact status of auxiliary claims. When a sentence says "by standard arguments" or "the estimate follows", identify which argument or estimate and show or link it if a target reader genuinely needs it. Retain appropriate intuition, cautions and meaningful qualifications rather than optimizing for shortness alone.

## Progressive mathematical rendering: reliability first

Visible **raw TeX** is a P0 defect when math was expected to render; a rendered display equation does not prove adjacent inline formulas were processed. Reproduce at the precise anchor, viewport and scroll/expand sequence before changing source. Investigate source escaping and HTML parsing, MathJax/KaTeX configuration, text-node discovery, queue scheduling, root containment, nested DOM, IntersectionObserver root observation, render/unobserve races, and deferred/hidden proof nodes. A hidden or collapsed proof can be rendered on expansion; an explicit deep link must open ancestors and prioritize math inside. Check dynamically inserted navigation, tables, captions and search labels where mathematical notation is supported.

Preserve a bounded progressive math queue: avoid eager full-document conversion merely to hide unrendered TeX. Ensure no overlapping math jobs, missed inline segments, duplicate typesetting, stale roots or equation-reference numbering regressions. Make rendering idempotent for revisit and repeated disclosure; retain original TeX for copy controls. Ensure deep-link scroll restoration, print/full rendering, focus and accessibility. A robust system distinguishes **not yet approached** from **visible but rendered incorrectly**; tests must synchronize on rendering completion, not assert success immediately after page load.

## Expandable proofs and navigation

Use semantic `<details><summary>Proof</summary>...</details>` (or an equivalently accessible control) for independently optional proofs. Keep each argument as a meaningful unit; avoid excessive nesting and avoid collapsing the entire main reasoning. The proof toggle must work by keyboard, pointer and touch; give it a visible focus state and accurate expanded semantics. Reopening must not leak observers, rerender already processed math or change equation numbers.

Test links to equations, statements and proof steps inside closed disclosures: open ancestor details, queue visible math, restore the correct scroll offset, work on history navigation and preserve copy functionality. Print mode must include the intended complete proof content and mathematics, without silently hiding it. If proofs are mounted/unmounted rather than hidden, maintain stable anchors and an index.

## Concrete before-and-after patterns

### Grönwall
Avoid a paragraph that interleaves hypotheses, a differential integrating-factor proof and its conclusion while showing raw `\\(y\\ge0\\)`. Prefer: "Let \\(y\\) be absolutely continuous on \\([0,T]\\), \\(g\\in L^1(0,T)\\) and \\(C\\in\\mathbb R\\). If \\(y'(t)\\le Cy(t)+g(t)\\) for almost every \\(t\\), then" followed by the displayed bound. Place multiplying by \\(e^{-Ct}\\) and integrating in a separate proof. In the browser, verify that **both** this inline math and the displayed formula have rendered.

### Hölder
Avoid a three-item roman-numbered list for \\(p,q>1\\), conjugacy and two function-space memberships. Prefer: "Let \\(p,q>1\\) satisfy \\(p^{-1}+q^{-1}=1\\). For \\(f\\in L^p(X,\\mu)\\) and \\(g\\in L^q(X,\\mu)\\), ..." then the displayed inequality. Keep proof separate and optionally expandable.

### Convergence lemmas
Do not put a monotone convergence assertion, its simple-function argument and an application to boundary regularization in the same `<dd>`. State \\(f_n\\uparrow f\\) and the integral conclusion in a visible result, then provide the simple-function proof in a distinct proof, then give a precise application link. Likewise separate Fatou's \\(g_m=\\inf_{n\\ge m}f_n\\) argument and dominated convergence's integrable majorant argument.

## Source-preservation and test gate

Start with the **exact current canonical source** and existing scientific audit, not just screenshots, filenames or previous code. Record result/assumption IDs, theorem numbering, math expressions (including original TeX), equation tags, links, bibliography, simulation algorithms, data and figures. Compare before/after and explain intentional reformatting. Do not introduce research results, silently fix proofs, shorten mathematical conditions, change scientific claims or discard content. Test the real built site over HTTP/HTTPS and at its deployed subpath.

Check every chapter and appendix in a complete sweep; inspect mathematical prose, expanded and collapsed proofs, deep links, notation and rendered DOM. Test raw-TeX failures by scrolling actual sections into view and waiting for MathJax to finish, excluding deliberate code examples and hidden source stores. Test keyboard/touch proof toggles, print, search, copy, equation numbering, navigation, mobile overflow and repeat visits. Benchmark rendering/memory against the baseline on the same environment; keep the mobile-stability guide's requirements. Distinguish actual WebKit/iOS from Chromium emulation. Report PASS/FAIL/NOT RUN with evidence; static checks and a single screenshot do not certify all formulas or proofs.

## Conceptual placement, dependency structure and non-duplicative proofs

A passage can be **mathematically correct yet editorially misplaced**. In an independent structural pass, ask whether adjacent results belong to the same subject, whether their order follows logical prerequisites, and whether the reader can discover each result in the expected location. Avoid grouping unrelated theorems merely because the same later application uses them.

Use a general pattern when appropriate: foundational integration and measurability in measure-theoretic preliminaries; normed-space completeness and abstract contraction in functional analysis; model-specific operator estimates and applications in the research chapter. This is an **example of a dependency principle**, not mandatory appendix numbering or a rule confined to PDEs. Reorganize only when the clarity gain outweighs changes to the user's established structure.

### Cross-section proof ownership

Give each nontrivial reusable abstract theorem one clear **canonical home**. A later chapter should cite that result and prove only its application-specific hypotheses and estimates. In particular, do not copy a full contraction proof into every weighted fixed-point application, nor repeat a generic integration-measurability proof in several operator sections. Conversely, do not remove model-specific estimates essential to establishing that the abstract theorem applies.

Before moving content, record (a) its logical prerequisites, (b) where it is used, (c) the original stable anchors and numbered equations, and (d) all incoming links from chapters, glossary, catalogue, navigation and search. Keep existing fragment IDs on the relocated result whenever possible. Update section labels, headings and links consistently; verify direct URL fragments, back/forward navigation, search, proof expansion and print after relocation. Do not create duplicate IDs or silently break saved links. If retaining a lightweight forwarding note provides the safest navigation, make it concise and avoid duplicating the entire proof.

### Precision without theorem inflation

The *importance and reusability* of a fact—not its physical location—should determine whether it needs a named statement. Retain a compact derivation for a short application. For a general theorem, make the assumptions and conclusion readily visible and the nontrivial proof independently inspectable. If a correct proof already shows its decisive Cauchy, geometric-series or integration estimate, preserve it rather than lengthening it. A polished result has a clear purpose, a verifiable justification and no redundant narration.

### Structural review questions

- Do definitions and prerequisite theorems appear before their applications, or have dependable links?
- Does one section silently mix logically unrelated results?
- Does the same abstract proof appear in multiple places instead of having a canonical reference?
- Are the problem-specific assumptions and inequalities still checked at each application?
- Would relocation actually improve the learning sequence, or merely shuffle content?
- Can the author move the statement without changing mathematical meaning, numbering, link targets or existing design?
- Are proof disclosures individually accessible and are relocated links still functional on narrow mobile browsers?

Classify the decision as **retain**, **relocate**, **cross-reference instead of repeat**, or **needs author review**. Record why the action improves reader understanding, not just that it changes a heading.

## Mathematical consistency and rigor pass

Treat *proof readability* as a mathematical quality issue, not merely copyediting. A long paragraph may be grammatically clear while hiding several distinct proof obligations. Review the entire article, including appendices, instead of assuming previously edited sections are complete. For each consequential passage, identify its precise role and use the least formal structure that makes the mathematics inspectable.

A recommended sequence is **definition (if needed) → hypotheses and visible conclusion → decisive displayed estimate → individually expandable proof → brief interpretation**. This is a preference, not a fixed template: elementary identities and physical intuition rarely require a boxed proposition. Preserve concise natural prose where it helps readers understand equations.

### Intermediate estimates and logical checkpoints

Where a derivation claims a limit, bound, cancellation, independence, density, or comparison, expose the *decisive* intermediate mathematical step, not simply a final formula and a verbal assertion. Typical checkpoints include:

- The actual inequality, with constants, domains, quantifiers and parameter dependencies. Check indexing, the direction of inequalities, endpoints and normalization.
- A named sequence and convergence mode (pointwise, almost everywhere, in probability, weak, strong, `L^p`, uniform), with the topology of the conclusion.
- For dominated convergence, a concrete integrable majorant and the domain on which it dominates; for monotone convergence, the appropriate order and sign; for Fubini, a valid integrability condition (or Tonelli's nonnegative setting).
- For stochastic/empirical calculations, conditioning or sampling assumptions, covariance/independence justification, and explicit differentiation between exact law, approximation, estimator variance and bias.
- For completeness or fixed-point arguments, the Cauchy estimate, completeness invoked, limiting identity and uniqueness comparison.
- For boundary or operator problems, trace conditions, sign conventions, function spaces and operator domains.

When a prerequisite is standard and external to the work's scope, **cite its precise version and verify applicability** instead of presenting an incomplete proof. A concise derivation can cite one foundational theorem while fully proving the application-specific coefficients and bounds.

### Individual proof units

Separate independent results into independent semantic proof disclosures, rather than one enormous `<details>` containing unrelated theorems. Examples: stochastic isometry vs extension by completion vs localization; reflection principle vs exponential moments; an operator contraction vs product-measure measurability. Keep all assumptions and conclusions outside disclosures; title each proof descriptively. Do not proliferate toggles for one-line consequences or split logically inseparable computations.

### Mathematics before/after checklist

1. **Exact source:** Did the edit preserve the research claim, assumptions, evidence status and relevant bibliography?
2. **Statement:** Is every meaningful object defined, with a correct conclusion and scope?
3. **Proof:** Is every important equality, bound and limit justified or supported by a precise cited prerequisite?
4. **Consistency:** Do symbols, constants, signs, units and normalization agree with prior sections, figures and appendices?
5. **Conciseness:** Did formalization eliminate redundant narration rather than add unnecessary length?
6. **Rendering:** Are newly visible formulas correct at desktop and mobile widths, when proofs are independently opened, linked to, searched, copied and printed?
7. **Disclosure:** Can each substantive proof be reached and expanded on its own, without depending on an unrelated disclosure?
8. **Evidence:** Is the performed mathematical review distinguishable from independent verification of every original research theorem?

Keep a per-section inventory marking *revised*, *reviewed unchanged*, and *unresolved/needs source verification*. Do not replace a questionable foundational research theorem without authorization: report the precise discrepancy and its consequences.
