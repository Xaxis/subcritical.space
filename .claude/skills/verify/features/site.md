# Site

subcritical.space: the Next.js site in `site/`,
rendered at build time from `research/` and `data/`, deployed by `tools/site/deploy.sh`.

<!-- covers: page:/, page:/findings, page:/paper, page:/research, page:/research/[slug], page:/notes/[slug], page:/verification/[slug], page:/experiments, page:/numbers, page:/sources, api:GET /apple-icon, api:GET /glossary.json, api:GET /manifest.webmanifest, api:GET /opengraph-image, api:GET /robots.txt, api:GET /sitemap.xml -->

## Sub-features

- `/`: what the work is and what the tests found, in chapters. A hero on a dark stage (the
  `.on-dark` tokens, in both themes; its background is the colour the 3D stage renders empty space
  at, so the canvas has no edge) with the coupled loops in 3D (`Stage` with `step={1}`, a closer
  camera) and four counts computed at build time: claims that passed all six levels (from the
  record), experiments with results (the plan and `data/results/`), ledger numbers, sources. Then:
  the line (D4) and the loop gain (D2) with their figures, the coupled loops (Y3) in 3D at full
  width, the detection bound, which starts from the ledger's inputs and gives E5's fitted discovery
  rate as an upper bound, and, once `research/07-verification.md` exists, "What the tests found":
  `site/components/ClaimCards.tsx` groups the record's claims by standing, each card with its
  standing's detail, its L3 cell and a mark per level (word and shape, never colour alone), and the
  full grid (`VerificationGrid.tsx`) behind a disclosure. `site/lib/verification.ts` parses "## The
  record" (one row per claim, one column per level, each cell opening with a bold status from a
  fixed vocabulary; an unknown status fails the build). Then the pathways as
  `research/02-pathways.md` ranks them (`site/lib/pathways.ts`, columns found by name), and the
  plan's progress as cards, read from which files exist (`site/lib/progress.ts`: written is not
  verified). The memo's pre-survey candidates are no longer on the home page; `/research/memo`
  keeps them.
- `/` also opens, under the hero, with "What the work has found so far": the "In short:" bullets of
  `research/04-claims.md` "## What the tests found" (`parseFindings` in `site/lib/experiments.ts`),
  and the hero's main button goes there. `/findings`: the same bullets, then every claim's standing
  (`ClaimCards`, `StatusLegend`, the grid behind a disclosure) and each experiment's "By
  experiment:" bullet in number order, each linked to its card; first in the nav. A test fails if
  an experiment has results but no finding bullet.
- Reading aids, on every prose page (`Markdown.tsx` with `site/lib/remark-set.ts`): subscripts,
  Greek names and the operators `<= >= != * ->` set as math (`site/lib/math.ts`, never inside
  code, links or identifiers); "Table: ... {#tab:id}" becomes the table's caption; each body cell
  carries its column's name, so below 40rem a table reads as cards; a wide table shows a fade
  while more lies to the right (`TableCues.tsx`); ledger values in e-notation are set as powers of
  ten. Numbers and citations preview on hover or focus (`Tips.tsx`, one `#tip` element: value,
  basis, source or formula; title, authors, year). A focused link keeps its preview through the
  scroll that focusing it starts; Escape hides it until a link is focused again, and on touch the
  first tap previews, the second follows and a scroll puts it away. Long pages: a reading bar, the contents marking the section in
  view, and on a phone a folded contents list plus a button that opens it as a sheet
  (`ReadingAid.tsx`); the phone header steps aside while reading down (`HeaderScroll.tsx`).
  Chapters carry crumbs and a previous/next pager in reading order (`site/lib/outline.ts`, which
  also gives each file its reader's lede; the file's own opening follows under it). Print hides
  the chrome and prints a citation's address.
- Visit counts: every page loads overlook.technology's `s.js` with the site's public key
  (`SITE.analytics`, `site/app/layout.tsx`), and the policy allows that origin in `script-src` and
  `connect-src` (`site/next.config.ts`); the footer says what is counted and how to opt out
  (`?ov_ignore=1`). Overlook (its slug `subcritical`) probes the home page for the h2 "Useful AI or
  weapons-grade, decided by time": renaming that heading breaks its uptime check. Check: the live
  home page has `data-site="ws_` and a visit reads back in Overlook (its
  `.claude/skills/verify/scripts/site-check.mjs subcritical`, run from that repo).
- `/paper`: every `paper/*.md` in order on one page (`paperSections` in `site/lib/docs.ts`; the part
  comes from the file's number: 00 the abstract, 0x the introduction, 1x Part I, 2x Part II, 3x
  Part III, 4x the conclusion, 5x the appendices), each file's title an h2
  anchored by its file name, its own headings shifted down a level with ids prefixed by it
  (`Markdown shift idPrefix`, so sections that share a heading never share an id), with the
  draft's status stated in the lead: Paperwright's desks (the `l5-` report) and every fresh review
  (each `l6-` report in `research/verification/`, ordered by its `-N` suffix, the first having
  none), each linked. Check: the lead links every `l6-` report, numbered in that order. In the
  sitemap once `paper/` has a file. Tables are numbered
  across the whole paper (`tableNumbers`): each caption opens "Table N.", and a Pandoc reference
  `@tab:label` in the text reads "Table N" and links to `#tab-label`; an unknown label stays as
  written (`site/test/tables.test.ts`). Check: every `figure.table-figure` caption on `/paper` is
  numbered in order, every `#tab-` link reads "Table N" and lands on one, and no "@tab:" is left.
- 3D: `site/components/three/` (from corerope.space): `Stage.tsx` loads three.js only near the
  screen, releases it far away, pauses off screen, offers a pause button, holds a still frame under
  reduced motion and says in words what it shows without WebGL; `kit.ts` the renderer and bloom;
  `scenes/loops.ts` five loops stepped by `site/lib/loops.ts` (x' = G x + u, spectral radius).
  Shaders must clamp every `pow()` and `sqrt()` base (a NaN blacks out the bloom on real GPUs and
  not on SwiftShader).
- `/research`: the paper first, then the documents as cards grouped by part (by file number), each
  with its lead as plain text (a card is one link) and a reading time, then the verification reports
  and the survey tracks. `/research/[slug]`: every `research/*.md` except the ledger; `/notes/[slug]`
  the survey notes. Reading pages keep prose at a measure and let tables take the whole column
  (`.page-main` is a size container; `.prose .table-wrap` is `100cqi` wide and scrolls). Ledger links render the model's value as `a.num`, citations `[@key]` link to
  `/sources#key`, links between research files go to their pages (`site/lib/text.ts`). A
  citation's label is the first author's surname or the organisation's name and the year
  (`citeLabel` in `site/lib/text.ts`; affiliations in brackets dropped; a test runs it over every
  source).
- `/verification/[slug]`: each report in `research/verification/` (the levels run by helpers who
  wrote none of the work), listed on `/research`. Its links one level up (`../04-claims.md`,
  `../numbers.md#id`) resolve like any document's, in the site (`docHref`, `ledgerId`) and in
  `tools/check.py`. A report is a record: `make docs` leaves its numbers as written, and the page
  shows them dotted (`Markdown asWritten`), each titled with what the ledger shows now.
- `/experiments`: the plan in `research/04-claims.md` "## Experiments", parsed by
  `site/lib/experiments.ts` (code, title, what it does, CPU or GPU, its script, what it serves),
  in number order within each phase. A map of every experiment by phase (filled: has results;
  parts named, `E4(a, c)`; a pilot named) links to its card. A card with results leads with its
  finding from "## What the tests found". Each card shows,
  the L3 cell of each claim it serves (from the record, labelled as the claim's level 3 on all its
  experiments), then folds what it does and, once `data/results/<script>.json` exists, all its
  numbers through the ledger, its data with sha256 and its seed. Only in the sitemap once the
  claims file exists.
- `/numbers`: first the numbers the paper's introduction and conclusion link, as cards; then
  `data/numbers.json` as one folding group per topic (a part's inputs and what the model derives
  from them together, or one experiment), a row per number (`details#id`: id, label, value;
  opened, its basis, formula, inputs, source, note and where it is defined). `LedgerFilter.tsx`
  (client) searches ids and labels, which unfolds the groups with a match, and filters by basis,
  which only thins rows; a link to `/numbers#id` opens that row and its group and scrolls to it.
  Without script every group still opens by hand. Values in e-notation are set as powers of ten.
  `/sources`: `research/sources.toml`, each entry with where it is cited (the paper's sections and
  the research files), searchable by author, title, year or key and filterable by type
  (`SourceFilter.tsx`): a type chip picks that type alone and fills when chosen, unlike the ledger's
  chips, which hide a kind and strike it out; they share `.lbasis`, so `.sfilter` restyles them.
- Search (`Search.tsx`, in the header; "/" or Ctrl+K): `pnpm build` runs
  `site/scripts/search-index.mjs` after `next build`, which indexes every prerendered page with
  Pagefind's Node API under the site's own address, from either layout Next leaves them in
  (`.next/server/app/`, or `.next/server/route-cache/APP_PAGE/` under a build adapter such as
  Vercel's), into `site/public/pagefind/` (ignored by git) and, under an adapter, into its output
  `.next/output/static/pagefind/` too, since the adapter has copied `public/` already. It fails on
  no home page. To check the adapter's path locally: `NEXT_ADAPTER_PATH=<@vercel/next>/dist/adapter/index.js`
  for `next build`, then the script. Only `<main data-pagefind-body>` is indexed, without crumbs, contents or
  pager; each page carries its nav section as `section` meta. Results link to the site's addresses
  (`.html` stripped) and to headings within a page. A query naming a code or a defined term lists
  where it is defined first (`matchTerms` in `site/lib/terms.ts` over `/glossary.json`, the
  glossary as data); the survey notes and verification reports carry a search weight below 1 and
  their own section label (`Page search`), so the chapters rank above them. The index loads only when the search opens. Pagefind compiles WebAssembly, so the CSP's
  `script-src` carries `'wasm-unsafe-eval'` (`site/next.config.ts`); without it the sheet says the
  index could not be loaded.
- Glossary: the codes D1 to D6, C1 to C12, E1 to E28 and L1 to L6 in prose link to where each is
  defined (`site/lib/glossary.ts`, read from the anatomy chapter's headings, the record and the
  plan; `site/lib/terms.ts` finds them, leaving attack ids like C3.8, assumptions like A1.8 and C*
  alone), and preview their names. Off in the survey notes, which predate the codes.
- Figures draw at their real width (`figures/useWidth.ts`), so their text is the stylesheet's size
  on a phone. The coupled loops sit beside their controls and combined gain, each ring named by an
  HTML label the scene places at the ring each frame (`anchors` in `kit.ts`).
- Share card, home-screen icon, manifest, robots and sitemap; the sitemap lists every page and is
  what `tools/site/shots.ts` checks.

## How to check it

```sh
pnpm lint && pnpm typecheck && pnpm test          # content.test.ts (memo, links, port, loops, ranking, plan, experiments, labels, record, findings) and math.test.ts
cd site && ~/.claude/claude-core/bin/heavy pnpm build && cd ..   # next build, then the Pagefind index
# serve as its own background task: (cd site && npx next start -p 4537); 4527 may be another project's
~/.claude/claude-core/bin/heavy node tools/site/shots.ts --url http://localhost:4537
~/.claude/claude-core/bin/heavy node tools/site/interact.ts --url http://localhost:4537
```

Expect: tests pass (17: content and math); the build lists every page as static and Pagefind
indexes every page but the 404; shots.ts prints `"ok":true` with
each sitemap page at 200 and `/no-such-page` at 404, no scroller that overflows with an opaque
background of its own (it stalls the full-page capture under SwiftShader for a minute or more a
segment; `tools/lib/scrollers.ts` names it, and the fix is to colour the content, as `.table-wrap`
and `.prose pre` do), and writes shots to `out/site-shots/` (look at
the ones you changed, both themes, both widths); interact.ts prints its `ok` lines and exits 0 (among them the 3D stage
drawing with its five labels inside it and apart, turning supercritical together at c = 0.1, the
reduced-motion still frame, the words shown without WebGL, a number's preview on focus and Escape,
the findings page, the site search with its definition first, the source search, and on a phone the header stepping aside and the contents
sheet). For `/numbers`, in a browser: `/numbers#miss-prob-one-channel` opens that
row inside its open group, in view; typing `breakout` leaves only matching rows with their groups
open; switching a basis off thins the rows and leaves groups as they were; clearing folds them.
Stop the server you started afterwards.

Live: `~/.claude/claude-core/bin/heavy tools/site/deploy.sh` (or `--check` for an existing
deploy) runs all of the above against the production address and ends `site ok: <sha> is live`.
