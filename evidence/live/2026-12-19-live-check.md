# Live site check, 2026-12-19

Site: <https://sonixz.github.io/rattle-lab/>, deployed by Pages run 50540543093 (commit d08c551, build and deploy jobs: success).
Checked from the maintainer host with Node.js 24.22.3, Playwright 1.66.1 and Chromium headless shell 1260.

## 1. HTTP status of every page (curl)

```text
200 /rattle-lab/
200 /rattle-lab/index.html
200 /rattle-lab/learn.html
200 /rattle-lab/concepts.html
200 /rattle-lab/evidence.html
200 /rattle-lab/research.html
200 /rattle-lab/roadmap.html
200 /rattle-lab/devlog/
200 /rattle-lab/devlog/index.html
200 /rattle-lab/devlog/loop-001.html
200 /rattle-lab/404.html
200 /rattle-lab/assets/css/site.css
200 /rattle-lab/assets/js/site.js
200 /rattle-lab/assets/js/filter.js
200 /rattle-lab/favicon.svg
404 /rattle-lab/labs/no-such-lab/deeper/page
```

## 2. Live link crawl

Command: `npm run build && node scripts/check-live.mjs https://sonixz.github.io/rattle-lab/` (exit 0)

```text
200 https://sonixz.github.io/rattle-lab/404.html
200 https://sonixz.github.io/rattle-lab/assets/css/site.css
200 https://sonixz.github.io/rattle-lab/assets/img/mark.svg
200 https://sonixz.github.io/rattle-lab/assets/js/site.js
200 https://sonixz.github.io/rattle-lab/concepts.html
200 https://sonixz.github.io/rattle-lab/devlog/img/loop-001-concepts-dark.png
200 https://sonixz.github.io/rattle-lab/devlog/img/loop-001-evidence.png
200 https://sonixz.github.io/rattle-lab/devlog/img/loop-001-home-desktop.png
200 https://sonixz.github.io/rattle-lab/devlog/img/loop-001-home-mobile.png
200 https://sonixz.github.io/rattle-lab/devlog/img/loop-001-learn-search.png
200 https://sonixz.github.io/rattle-lab/devlog/img/loop-001-menu-mobile.png
200 https://sonixz.github.io/rattle-lab/devlog/index.html
200 https://sonixz.github.io/rattle-lab/devlog/loop-001.html
200 https://sonixz.github.io/rattle-lab/evidence.html
200 https://sonixz.github.io/rattle-lab/favicon.svg
200 https://sonixz.github.io/rattle-lab/index.html
200 https://sonixz.github.io/rattle-lab/learn.html
200 https://sonixz.github.io/rattle-lab/research.html
200 https://sonixz.github.io/rattle-lab/roadmap.html

19 live URLs checked, 0 not 200.
```

## 3. Playwright, desktop and mobile, with axe, against the live site

Command: `PLAYWRIGHT_BASE_URL=https://sonixz.github.io/rattle-lab/ npx playwright test` (exit 0)

```text
  ✓   3 [desktop] › tests/e2e/site.spec.mjs:22:3 › roadmap.html loads cleanly, fits the screen and passes axe (1.9s)
  ✓   2 [desktop] › tests/e2e/site.spec.mjs:22:3 › research.html loads cleanly, fits the screen and passes axe (2.0s)
  ✓   5 [desktop] › tests/e2e/site.spec.mjs:22:3 › concepts.html loads cleanly, fits the screen and passes axe (2.1s)
  ✓   4 [desktop] › tests/e2e/site.spec.mjs:22:3 › index.html loads cleanly, fits the screen and passes axe (2.3s)
  ✓   1 [desktop] › tests/e2e/site.spec.mjs:22:3 › learn.html loads cleanly, fits the screen and passes axe (2.9s)
  ✓   7 [desktop] › tests/e2e/site.spec.mjs:22:3 › devlog/index.html loads cleanly, fits the screen and passes axe (1.2s)
  ✓   6 [desktop] › tests/e2e/site.spec.mjs:22:3 › evidence.html loads cleanly, fits the screen and passes axe (2.4s)
  ✓   9 [desktop] › tests/e2e/site.spec.mjs:22:3 › 404.html loads cleanly, fits the screen and passes axe (1.5s)
  ✓  12 [desktop] › tests/e2e/site.spec.mjs:107:1 › a search can be shared as a link (699ms)
  ✓  11 [desktop] › tests/e2e/site.spec.mjs:86:1 › the lab filter narrows by words and by status (902ms)
  ✓   8 [desktop] › tests/e2e/site.spec.mjs:22:3 › devlog/loop-001.html loads cleanly, fits the screen and passes axe (1.8s)
  -  15 [desktop] › tests/e2e/site.spec.mjs:144:1 › keyboard: the mobile menu opens and closes with Escape
  ✓  13 [desktop] › tests/e2e/site.spec.mjs:113:1 › the glossary search finds a term (804ms)
  ✓  16 [desktop] › tests/e2e/site.spec.mjs:156:1 › the site still works without JavaScript (514ms)
  ✓  10 [desktop] › tests/e2e/site.spec.mjs:53:1 › a newcomer goes from the home page to a lab's objectives (2.0s)
  ✓  14 [desktop] › tests/e2e/site.spec.mjs:121:1 › keyboard: skip link first, then visible focus in the navigation (949ms)
  ✓  17 [desktop] › tests/e2e/site.spec.mjs:165:1 › a mistyped deep link shows a styled 404 whose buttons lead to real pages (870ms)
  ✓  18 [mobile] › tests/e2e/site.spec.mjs:22:3 › index.html loads cleanly, fits the screen and passes axe (2.1s)
  ✓  20 [mobile] › tests/e2e/site.spec.mjs:22:3 › concepts.html loads cleanly, fits the screen and passes axe (2.2s)
  ✓  21 [mobile] › tests/e2e/site.spec.mjs:22:3 › evidence.html loads cleanly, fits the screen and passes axe (2.1s)
  ✓  22 [mobile] › tests/e2e/site.spec.mjs:22:3 › roadmap.html loads cleanly, fits the screen and passes axe (1.7s)
  ✓  23 [mobile] › tests/e2e/site.spec.mjs:22:3 › research.html loads cleanly, fits the screen and passes axe (1.8s)
  ✓  19 [mobile] › tests/e2e/site.spec.mjs:22:3 › learn.html loads cleanly, fits the screen and passes axe (2.6s)
  ✓  24 [mobile] › tests/e2e/site.spec.mjs:22:3 › devlog/index.html loads cleanly, fits the screen and passes axe (863ms)
  ✓  28 [mobile] › tests/e2e/site.spec.mjs:86:1 › the lab filter narrows by words and by status (588ms)
  ✓  29 [mobile] › tests/e2e/site.spec.mjs:107:1 › a search can be shared as a link (405ms)
  -  31 [mobile] › tests/e2e/site.spec.mjs:121:1 › keyboard: skip link first, then visible focus in the navigation
  ✓  26 [mobile] › tests/e2e/site.spec.mjs:22:3 › 404.html loads cleanly, fits the screen and passes axe (1.1s)
  ✓  30 [mobile] › tests/e2e/site.spec.mjs:113:1 › the glossary search finds a term (474ms)
  ✓  25 [mobile] › tests/e2e/site.spec.mjs:22:3 › devlog/loop-001.html loads cleanly, fits the screen and passes axe (1.3s)
  ✓  32 [mobile] › tests/e2e/site.spec.mjs:144:1 › keyboard: the mobile menu opens and closes with Escape (430ms)
  ✓  33 [mobile] › tests/e2e/site.spec.mjs:156:1 › the site still works without JavaScript (353ms)
  ✓  34 [mobile] › tests/e2e/site.spec.mjs:165:1 › a mistyped deep link shows a styled 404 whose buttons lead to real pages (468ms)
  ✓  27 [mobile] › tests/e2e/site.spec.mjs:53:1 › a newcomer goes from the home page to a lab's objectives (1.9s)
  2 skipped
  32 passed (13.1s)
```

## 4. Phone above the fold

Pixel 7 profile (viewport 412 × 839): the h1 ends at 340 px and the "Start the learning path" button ends at 746 px, so both show without scrolling.
Screenshots: devlog/img/loop-002-live-home-phone.png, loop-002-live-404-phone.png, loop-002-live-home-desktop.png, loop-002-live-evidence-desktop.png.

## 5. Recheck after the second deploy (commit 09707e0)

Pages run 50541300941 and CI run 50541300925 both succeeded. Then, against the live site:

```text
node scripts/check-live.mjs https://sonixz.github.io/rattle-lab/   → 23 live URLs checked, 0 not 200.
PLAYWRIGHT_BASE_URL=https://sonixz.github.io/rattle-lab/ npx playwright test   → 34 passed, 2 skipped (by design)
```
