# Scientific rigor and source correspondence

## Claim discipline

Assign stable IDs to major claims, definitions, results and figures. Map each to the precise source location (document version, section, page, equation/table). Use these statuses in internal notes and in the article when meaningful:

- Source result: faithfully restated with citation and assumptions.
- Expanded derivation: intermediate reasoning supplied to explain a source result; identify any extra prerequisites.
- Supplementary proved result: independently derived, with complete proof and scope; not automatically novel.
- Illustrative example: explicitly constructed for explanation.
- Numerical/empirical observation: computation or data, not proof.
- Conjecture/open question: unproved, with known bounds or obstacles.

Do not add research theorems without authorization. If exploring new results is authorized, prove them fully, check counterexamples and edge cases, distinguish literature verification from novelty claims, and flag peer review as necessary. Do not claim independent review by an external person if the review is by the same assistant.

## Mathematics and theoretical science

Check domains, regularity, dimensions, units, boundary/initial conditions, sign conventions, quantifiers, positivity, uniqueness class, equality cases, local versus global claims, exact versus asymptotic identities. Define the solution concept before presenting uniqueness or existence. Separate formal calculations from justified weak/integral/classical statements. When invoking a theorem, state the relevant version and verify its assumptions.

For limits, specify the sequence, topology, uniform bounds, dominating integrable function or compactness mechanism and order of limits. Justify trace passage, differentiating under integrals, exchanges of sums and integrals, and endpoint continuity where used. Avoid assuming the property being proved. Show why the key estimate is needed before deriving it. For a long proof, use meaningful steps, intermediate lemmas and a dependency diagram if useful.

For a PDE example, establish the exact model first, distinguish boundary and interior terms, explain normal orientation and distinguish the moving coefficient from a moving domain. A regularized finite computational domain is not the original singular infinite-domain problem. A bound on a coefficient is not a bound on the solution. Numerical growth is not a mathematical nonexistence proof.

## Empirical and applied papers

Define the question, population, sampling, design, variables, comparison and estimand. Distinguish association, identification assumptions and causal conclusions. Preserve uncertainty intervals, missing-data treatment, sample sizes, denominators, baseline, units, effect sizes and model selection/evaluation details. Do not invent individual records from aggregate results. If digitizing graphs, document approximate extraction and its uncertainty. For ML studies, distinguish train/validation/test, data leakage, baselines, calibration, metrics and out-of-distribution limits. Do not imply a toy model reproduces a published trained model.

## References and provenance

Read exact supplied sources; cite their actual titles/authors/year and publication status. Use the user-approved URLs or verified DOI/repository links. Retain separate citations for distinct versions when authorized; remove excluded references and update prose, numbers, anchors, tooltips and catalogue entries together. Never substitute an unrelated paper. Use external research when the task needs verification, with appropriate attribution; if full text is inaccessible, limit claims to what is available. Source claims and external context must stay distinguishable.

## Scientific review checklist

For every result: identify statement, prerequisites, evidence or proof, edge cases, limitations and dependencies. Classify as supported, conditional, unclear, contradicted, or unverified. For every discrepancy report exact location, why it matters, evidence, proposed correction and whether the correction alters a source claim. Never resolve contradictory manuscripts silently. For publication, explain that source review, numerical reproduction and peer review are different activities.

## Independent mathematical consistency audit

A correct-looking final formula does not certify the argument that leads to it. In a dedicated rigor pass, review *each section and appendix* for unstated hypotheses, hidden intermediate steps, inconsistent recurring definitions and unsupported limit transitions. Classify every significant claim: source theorem, cited prerequisite, derived identity, proved supplementary result, conditional result, numerical/empirical claim, interpretation or open question. Mark sections inspected but unchanged, rather than only reporting revisions.

For nontrivial algebra, present at least the decisive intermediate equality or inequality; verify constants, sign, indexing, normalization, parameter ranges and dimensions. For a limit, identify the exact convergence mode, measurability/integrability and compactness or domination requirement. For integration against a parameter, check product measurability and the conditions under which positive/negative parts and Fubini/Tonelli may be used. For random processes, distinguish conditional from unconditional independence, exact finite-dimensional laws from whole-path laws, and stochastic sampling error from discretization bias. For fixed-point theorems, check the geometric tail, completeness, and the scope of uniqueness.

When a cited general theorem is a prerequisite, give its statement and applicable assumptions accurately; deriving a context-specific normalization is usually more valuable than a broad, incomplete textbook proof. Do not quietly replace a foundational research theorem to resolve a proof concern; document the precise issue and escalate research-altering corrections to author review.

Distinct nontrivial proof obligations should be independently inspectable. Display claims with assumptions, keep essential estimates visible, and make lengthy proofs individually expandable if the host supports accessible disclosure. These requirements address mathematical substance, not ornamental theorem count.

## Correctness versus mathematical organization

A derivation may be correct while its chapter placement, duplication or dependency order is poor. Audit these independently: first verify the actual mathematics, then evaluate whether each result belongs in a foundational section or in its application. Preserve a single complete abstract proof at its canonical location; link to it rather than repeatedly restating it. In a subsequent research application, **retain the specialized assumptions, operator estimates, domains and constants**, because citing a general theorem does not prove its hypotheses.

When moving any result, preserve source attribution and the scope of its claim. Update incoming citations and verify all stable anchors, equation references and links. Treat relocation as an editorial change that still requires mathematical preservation and browser regression. Do not assume that moving a proof fixes a missing hypothesis or that a valid source proof certifies a stronger result.

## Complete statements and distinct proof obligations

Use `mathematical-exposition.md` to distinguish statements, complete proofs, proof sketches, remarks and applications. Auditing an appendix is a mathematical task, not only a styling task. Verify every hypothesis, nontrivial inference and cited standard result; do not silently bridge research proof gaps by plausible text. A proof placed in `details` must remain complete and verifiable, while the visible statement retains its full scope. Differentiate correction of presentation from correction of a mathematical claim and record both.
