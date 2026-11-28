# Editorial design and pedagogy

## Reading comes first

Aim for an academic article that feels authored rather than templated. Lead with the problem, define the model and notation, explain the motivating question, provide a concrete example, then present results and proofs/evidence. Distinguish mathematical correctness from learning accessibility. Give each section a reason to exist. Avoid repetition between introduction, foundations and formal definitions; retain concise reminders or links when necessary. Introduce prerequisites just in time, with appendix links. A complete derivation may live in an expandable region, but the reader must not need to open every disclosure to follow the main argument.

Use concise academic English or the requested language. Avoid repeated “in this chapter”, generic motivational filler, badges, version metadata, defensive wording and verbose captions. Explain ambiguous phrases directly. For instance, rather than an unexplained statement that a boundary condition is not imposed pointwise at a singularity, specify that its coefficient is undefined there and the equation is written away from that point. Do not omit mathematical qualifications for brevity. Show the actual equations of models being compared, not just their names.

## Visual language

Default to restrained paper/ink colors and a small scientific accent palette; choose accessible contrast. Use a readable editorial serif for narrative and a compatible sans-serif for controls, or deliberately use a coherent system stack. Do not claim embedded fonts unless present; respect licenses. Choose line length and spacing for sustained reading (roughly 65–80 characters is a useful starting point, not a requirement). Allow equations and essential figures wider space when justified. Use a clear typographic hierarchy, subtle rules and generous whitespace. Reserve colored emphasis for important results or meaningful statuses. Avoid decorative gradients, glass effects, excessive round cards, dashboard KPI grids, repeated full-width separators and unnecessary motion. Do not force identical layouts on every chapter.

Definitions, lemmas, propositions, theorems, proofs, examples and remarks need consistent numbering and visual hierarchy; distinguish principal results without enclosing every paragraph in a box. Use equation numbers only where needed, stable anchors, proof endings and semantic references. Maintain notation consistent with the source; distinguish overloaded symbols, define recurring notation at first use, and keep a concise reference glossary.

## Navigation

For long articles use a contextual table of contents: current part/chapter expanded, active section visible, direct links, search by concept or theorem, previous/next navigation and chapter-level progress if useful. For shorter articles avoid a permanent sidebar when it adds clutter. Mobile/tablet drawer must be dismissible with keyboard and outside interaction, return focus to trigger, and not leave hidden controls in the tab order. Account for sticky header offsets, direct URL hashes, back/forward navigation, opening enclosing disclosures and resizing. Use real links and semantic headings.

## Responsive and accessible reading

Check actual rendered views at representative widths (e.g. 1440, 1024, 768, 390 and 320 CSS px). Breakpoints must respond to available plot space, not arbitrary device categories. Preserve readable chart labels, table headings and equation line breaks; locally scroll wide math/tables instead of causing page overflow. Provide visible focus, sensible tab order, meaningful accessible names, high contrast, reduced motion and adequate touch targets (around 44px where practical). Do not assume a viewport fit proves usability or accessibility compliance. Check screen-reader behavior if tools permit, and report if not tested. Provide print styles when useful.

## Editorial review

Read actual screenshots and the article in order. Identify concrete instances of premature concepts, missing motivation, redundant annotations, competing visual emphasis, excessive settings and tiny plots. Prioritize fixes with evidence and preserve design decisions already approved. Do not redesign simply to make another version look different.

## Mobile stability beyond responsive styling

Scope drawer-specific selectors to the contents landmark (e.g. `nav#toc`); previous/next landmarks remain in normal flow. Inspect computed styles, not just CSS, across breakpoints. Test safe areas, sticky-header offsets, dynamic browser toolbars, orientation, backdrop dismissal and focus restoration on Safari/WebKit when available. See `mobile-stability.md`; viewport screenshots alone are insufficient.

## Mathematical textbook voice and proof hierarchy

Use `mathematical-exposition.md` for formal mathematical content. Prefer one sentence for short conjugacy, function-space and parameter assumptions instead of a three-item roman-numbered list. Keep major conclusions and theorem hypotheses visible, with proofs separately structured and expandable when that helps reading. Avoid forcing identical colored blocks for every result. Choose inline math for short conditions and display math for conclusions and substantive derivations. Fix raw TeX rendering before treating screenshots as typographic approval.
