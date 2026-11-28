# Mobile stability and performance

Mobile stability is a release requirement, not a cosmetic breakpoint check. Apply this guidance to mathematics, empirical articles, simulations and any long interactive exposition.

## Architecture and budgets (before building)

Estimate document length, DOM nodes, math expressions, plot count, raster dimensions, data size, worker buffers and animation count. Define a representative low-memory phone, supported browsers and measurable startup/interaction/resource budgets with the project brief. Keep authoring fragments modular regardless of publication architecture. A split source tree does not by itself reduce runtime DOM or memory.

Compare a single article with deferred rendering, mounted sections with explicit teardown, and separate static pages. Prefer separate pages for very long or expensive articles when a bounded live DOM matters; use a lightweight prototype and comparable measurements rather than a fixed chapter-count threshold. Preserve a global index of stable anchors, equation numbering, citations, search, previous/next navigation, history and legacy entry URLs. An offline single-file export may be offered separately if requested, with its limitations stated.

## Responsive layout and Safari

Scope fixed/sticky drawer CSS to a dedicated selector such as nav#toc, not all nav landmarks. Audit CSS specificity and computed styles at each breakpoint: chapter navigation must stay in normal flow even if another rule restores display:flex. Check drawer/backdrop stacking, actual header height, independently scrollable contents, focus return, Escape, outside dismissal, safe-area insets, dynamic toolbar heights and viewport-unit fallbacks. Avoid locking page scrolling permanently after resize or orientation change. Test plots according to available container width; locally scroll wide equations/tables. Ensure touch targets, keyboard interaction, contrast, labels and reduced motion.

## Progressive mathematics

Render the visible and nearby math first, using a bounded queue and one typesetting operation at a time; prioritize explicit anchor navigation and expanded proofs. Preserve the original TeX, macros, stable IDs, numbering, reference semantics and copy controls. Do not assume independent MathJax batches are safe when labels, automatic numbering or cross-references depend on global order; resolve these at build time or use a verified equivalent. Avoid duplicate work, race conditions, raw-TeX overflow and disruptive scroll shifts. Support print/full rendering and accessible mathematical content. Deferred SVGs can accumulate over a long session; measure that growth and choose page boundaries or safe disposal if needed.

## Figures, canvas and computation

- Reserve layout space before initialization; show a meaningful lightweight static/text alternative. Initialize only near the viewport or on explicit request. Register observers once; coalesce redraws and avoid document-wide resize/disclosure redraws.
- Limit display DPR and backing-store dimensions on constrained devices based on measurements. Estimated RGBA memory is width × height × 4 bytes per backing store (physical pixels), excluding GPU/compositor and other overhead. Release off-screen backing stores where safe and redraw from retained model state. Never reduce scientific discretization, sample size, precision or reported accuracy silently to improve display performance.
- Default to no autoplay. Pause off-screen/background playback and polling; bound concurrent animation loops. Respect reduced motion. Restore the selected frame, settings and meaningful interaction state without duplicated listeners.
- Start workers and expensive jobs on demand; cap concurrency, cache sizes and snapshot histories. Cancel stale requests, terminate completed/obsolete workers, release buffers, handle errors and distinguish persistent solver state from finite jobs. Chunk long main-thread jobs and yield between chunks; do not change seeds, sample counts or accumulation semantics without scientific validation.
- Teardown observers, timers, event handlers and detached nodes when disposing a figure or section. Keep lifecycle idempotent. Test rapid parameter changes and revisit behavior. Preserve algorithms, numerical invariants and reference outputs; compare hashes or tolerance-based benchmarks as appropriate.

## Evidence and acceptance

Measure baseline and candidate on the same browser/device, viewport, DPR, network/CPU conditions, cache policy, and scripted navigation; repeat runs and report spread where possible. Record load/DOM-ready, first readable content and first usable figure, initial/peak rendered math and DOM count, initialized canvases and estimated backing stores, live workers/loops, long tasks, JS heap if available, and retained memory after repeated visits and a full reading session. Heap and backing-store estimates are not total browser process memory. Record deferred initialization cost and tradeoffs.

Test actual HTTP/HTTPS output and hosted subpath, not just injected markup. Cover Chromium, Firefox and WebKit where available; distinguish desktop WebKit, responsive emulation and physical iOS Safari. Use widths such as 320, 375, 390, 430, 768, 1024 and 1440 CSS px. Test cold reload, direct late anchors, search, drawer/backdrop, previous/next links, history, proof expansion, copy, touch, resize/orientation, background/foreground, rapid scrolling, repeated visits, all sections and representative expensive simulations. Inspect computed positioning and screenshots. Confirm scientific results match baseline. Require no reproducible crashes, blocking overlays, lost content, missing assets or uncaught errors in supported environments. A crash report is evidence of failure, not proof of a particular cause; investigate memory/main-thread pressure and browser-specific behavior separately.

For physical iPhone acceptance, record device/iOS/browser versions and build URL, test Safari and a relevant in-app browser, cold loads, toolbar transitions, portrait/landscape, deep links, drawer, long reading session, simulations and backgrounding. If device access is unavailable, explicitly mark physical-device verification NOT RUN and provide these steps to the owner; do not claim Safari stability from Chromium alone. If deferred single-page rendering still crashes or grows unacceptably, prototype page splitting with measured comparison before release.

## Deployment reliability

Verify clean build and exact published directory, including hidden files when needed, asset paths under the repository prefix and external references. GitHub Pages branch publishing supports root or root-level docs; a nested output directory needs a configured Actions artifact path or another supported layout. Keep workflow permissions minimal and use supported action versions verified against official documentation when implementing. Check actual workflow conclusion and deployed commit/URL; a merge is not proof of publication. For artifact-not-found after successful upload, inspect logs and artifact metadata, distinguish transient availability from wrong artifact names, paths or permissions, and use bounded readiness polling/retry or a documented short delay only when supported by evidence. Avoid repeated blind reruns. Verify the live page and report unresolved deployment failures separately from site bugs. Do not publish or merge without authorization.

## Math and proof disclosure interactions

Defer math inside closed proofs when possible, but guarantee inline and display math are typeset when revealed, with parent/child roots tracked correctly. Opening a deep link must reveal ancestor details and prioritize the target; repeated opening/closing must be idempotent. A visibility queue that handles `.eq` containers but misses inline text in `dd`, `p` or mixed prose is not correct. Check narrow viewport scroll reflow, print and memory accumulation when many proofs are expanded. See `mathematical-exposition.md`.
