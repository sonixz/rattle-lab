# Pages and blog integration plan

> 2026-12-21 · loop 007, updated in loop 008 · **Proposed, partly built.** How episode articles and a blog join the public site on GitHub Pages without breaking its rules. Loop 008 built the skeleton and a first lab note, under the owner's authorization to publish code, blog and site after the secret checks (D33). The decisions it needs are D29 and D30 in [DECISIONS](../DECISIONS.md), and the owner approves every publication.

## In two minutes

- **Before loop 008 the site had no blog** ([audit](../evidence/audit/2026-12-21-branches-and-deliverables.md#deliverables)). It is plain HTML in `public/`, copied as-is with `devlog/` by [`scripts/build-site.mjs`](../scripts/build-site.mjs), and deployed by [`pages.yml`](../.github/workflows/pages.yml) on **every push to `main`**. Merging to `main` is publishing.
- **`studio/` is never served.** The build copies `public/` and `devlog/` only, so studio files stay off the site even after a merge. They do become readable in the public repository.
- **Proposal:** articles are written by editorial in `studio/editorial/`, on a page template from design in `studio/design/`, and the integrator ports each approved article into `public/blog/` in a loop, with tests. No area edits `public/` (D29). The blog lives at `/blog/`, linked from Watch and the footer; the four-item main navigation stays (D30).
- **No video** on the site until the owner picks a host and approves the film (P4).

## What exists and what does not

| Item                                                                                                                                          | State                                                                                                                       |
| --------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| 10 pages in `public/`, devlog 001–006a, live and checked (35 of 35 URLs)                                                                      | **exists, measured**                                                                                                        |
| Checks: html-validate, markdownlint, links and anchors, Playwright desktop and mobile with axe, landing under 350 words                       | **exists**, in `npm run check` and CI                                                                                       |
| Watch page with the pilot list and "No episode is published yet"                                                                              | **exists**; still names "Briefing the Contractor" as episode 2 (E4)                                                         |
| `public/blog/index.html`, one lab note, a "Lab notes" footer link on every page, a unit test of the blog's rules and of no media in `public/` | **exists** (loop 008)                                                                                                       |
| An article template from design, a feed                                                                                                       | **not done**                                                                                                                |
| Design's page and deck templates for the site                                                                                                 | **in progress** on `am/rattle-lab-studio-design` (owner's request of 2026-12-21), nothing committed in `studio/design/` yet |
| Editorial's site texts, blog structure, EP02 article                                                                                          | **in progress** on `am/rattle-lab-editorial-education`, nothing committed yet                                               |

## How an article reaches the site

```mermaid
---
title: From an area's draft to a published article
---
flowchart LR
  ed["Editorial: article in studio/editorial/, claims and sources"] --> int["Integrator loop: port to public/blog/, tests"]
  de["Design: article template in studio/design/templates/"] --> int
  int --> dry["Dry-run and npm run check exit 0"]
  dry --> own{"Owner approves this publication?"}
  own -->|yes| main["Commit to main: Pages deploys"]
  own -->|no| wait["Stays on the branch, unpushed"]
  main --> live["check-live: every URL answers 200"]
```

_Scope: one article, from draft to live. Last reviewed: 2026-12-21._ Areas write in their own folders; only the integrator writes `public/`, and only after the checks pass and the owner says yes, because the commit to `main` is the publication. Left out: the merge of the studio branches themselves, which follows [integration](integration.md#merge-order) and may happen before or after an article.

## Layout (proposed)

| Path                                   | What                                                                                                              |
| -------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `public/blog/index.html`               | list of articles, newest first, each with date and status line                                                    |
| `public/blog/<yyyy-mm-dd>-<slug>.html` | one article: the shared header and footer, a status line ("what is established, what is not"), sources at the end |
| `public/blog/feed.xml`                 | Atom feed, hand-kept or generated by the build; later, only if the owner wants one                                |
| `public/assets/css/`                   | the existing stylesheet; design's template adds rules there through the integrator, no second stylesheet          |

Each article carries the lab's rules: claims tied to evidence or quoted sources, "not yet" said plainly, upstream links at the pin, no speed claim without a measured run.

## Tests to add with the first article

1. The e2e `PAGES` list in [`tests/e2e/site.spec.mjs`](../tests/e2e/site.spec.mjs) gets `/blog/` and each article: desktop, mobile, axe.
2. A unit test: every article has a date, a status line and a "Sources" section, and links only to upstream at the pin.
3. A unit test: no `<video>`, `<audio>`, media file or video-host `<iframe>` in `public/` until the owner confirms a video host (P4).
4. The existing links checker and html-validate cover the rest; the landing page keeps its 350-word cap (the blog link goes in the footer and on Watch, not on the landing).

## Order of work (proposed loops)

1. **Owner decides** D28 (episode 2's subject), D29 (who writes `public/`), D30 (blog place and navigation).
2. **Blog skeleton**: `public/blog/index.html` with no article ("No article is published yet"), links from Watch and the footer, the tests above. Publishing an empty index still needs the owner's yes.
3. **First article**: the one editorial and design deliver for episode 2 (or episode 1's notes), ported, checked, approved, then committed.
4. **Watch page**: updated when an episode is approved for publication and its host is chosen.

## Risks

- **Two areas writing site files.** Editorial and design both received site work on 2026-12-21. If either writes `public/`, merges stop being conflict-free. D29 keeps them in `studio/`.
- **A merge publishes.** Studio branches merged to `main` deploy the site at once; with D29 that changes nothing on the site, but the repository shows the studio files (8.1 MB of PNG images, M5).
- **Drift from the approved words.** An article that quotes an episode must quote the approved text; the integrator diffs it against editorial's files before porting.
