# Site performance, before and after Loop 003

Owner feedback (2026-12-19): the site "feels slow and overly complex". This folder records what was measured, before and after the Loop 003 redesign, with one script and one set of settings. **No speed claim goes beyond what these numbers show.**

## Method

- Script: [`scripts/measure-perf.mjs`](../../scripts/measure-perf.mjs). It runs Playwright 1.66.1 with Chromium headless shell 1260, on a new browser context for every run, with the cache disabled. Each page is run 5 times and the median is kept.
- **desktop:** 1366×900, no throttling. **mobile:** the Pixel 7 profile with Lighthouse-like throttling: 150 ms round trip, 1.6 Mbit/s down, 750 kbit/s up, CPU slowed 4 times.
- Measures: first and largest contentful paint (FCP, LCP), load event, transferred KB, requests, DOM nodes, words visible in `<main>` (closed `<details>` are not counted), page length in screens, and the 95th-percentile frame interval while scrolling for 2 s.
- Limits: a shared host, so the numbers are noisy. Headless Chromium is not a real phone's GPU, and no real phone was measured. A local server sends files uncompressed, while GitHub Pages compresses them, so KB can only be compared within one source.

## Findings

1. **Already fast to load before.** On the live site, before any change, every page was about 11–14 KB in 5 requests. Content painted in about 0.2 s on desktop and about 0.7 s on the throttled phone profile. Scrolling had no frame over 34 ms. The measurements did not reproduce the feeling of slowness as load time or scroll jank.
2. **Long and dense before.** On a phone the home page was 7.9 screens and 621 words, and the Learn page 17.2 screens and 1,592 words. That is the "overly complex" part, and it is what this loop changed.
3. **After, locally, compared with the same server:**
   - The home page went from 621 to 244 visible words, from 7.9 to 3.4 phone screens, and from 224 to 118 DOM nodes.
   - The Learn page went from 1,592 to 282 visible words and from 17.2 to 5.5 phone screens. Its detail is one click away.
   - **Load timings changed within noise:** mobile FCP 592 → 568 ms for the home page and 620 → 588 ms for Learn, differences under 35 ms on a profile with a 150 ms round trip. This is not reported as a speed gain.
4. **After, live (commit 37c79d4), compared with before, live.** On the throttled phone profile, first paint came about 100 to 130 ms earlier on every page measured: home 688 → 560 ms, Learn 732 → 572 ms, Evidence 700 → 588 ms. **But Concepts, whose content barely changed, moved by the same amount (660 → 564 ms).** So the gain does not come from the shorter content. It may come from the CSS change (the blur removed, unused rules dropped), or from network and CDN variance between two runs about 30 minutes apart; this was not isolated. The local comparison showed no meaningful change. **Conclusion: no speed gain is claimed.** The measured change is the length of the pages.

## Before, live (<https://sonixz.github.io/rattle-lab/>, commit 90e0c51)

[2026-12-19-before-live.json](2026-12-19-before-live.json)

| Profile and page      | FCP ms | LCP ms | load ms | KB   | requests | DOM nodes | visible words | phone/desktop screens | scroll p95 frame ms |
| --------------------- | ------ | ------ | ------- | ---- | -------- | --------- | ------------- | --------------------- | ------------------- |
| desktop index         | 188    | 188    | 155     | 11.2 | 5        | 224       | 621           | 3.9                   | 17.2                |
| desktop learn.html    | 176    | 176    | 150     | 14.2 | 5        | 429       | 1592          | 7.5                   | 17.1                |
| desktop concepts.html | 176    | 176    | 147     | 12.1 | 5        | 236       | 812           | 4.2                   | 17.1                |
| desktop evidence.html | 184    | 184    | 154     | 10.9 | 5        | 234       | 466           | 3.4                   | 17.2                |
| mobile index          | 688    | 688    | 865     | 11.2 | 5        | 224       | 621           | 7.9                   | 19.4                |
| mobile learn.html     | 732    | 732    | 908     | 14.2 | 5        | 429       | 1592          | 17.2                  | 18.8                |
| mobile concepts.html  | 660    | 660    | 841     | 12.1 | 5        | 236       | 812           | 8.8                   | 19                  |
| mobile evidence.html  | 700    | 700    | 871     | 10.9 | 5        | 234       | 466           | 6                     | 19.9                |

## Before, local (commit 90e0c51, local server)

[2026-12-19-before-local.json](2026-12-19-before-local.json)

| Profile and page      | FCP ms | LCP ms | load ms | KB   | requests | DOM nodes | visible words | phone/desktop screens | scroll p95 frame ms |
| --------------------- | ------ | ------ | ------- | ---- | -------- | --------- | ------------- | --------------------- | ------------------- |
| desktop index         | 92     | 92     | 59      | 36.0 | 5        | 224       | 621           | 3.9                   | 17.2                |
| desktop learn.html    | 72     | 72     | 47      | 53.3 | 5        | 429       | 1592          | 7.5                   | 17.2                |
| desktop concepts.html | 76     | 76     | 53      | 39.3 | 5        | 236       | 812           | 4.2                   | 17.2                |
| desktop evidence.html | 72     | 72     | 46      | 34.8 | 5        | 234       | 466           | 3.4                   | 17.3                |
| mobile index          | 592    | 592    | 759     | 36.0 | 5        | 224       | 621           | 7.9                   | 17.9                |
| mobile learn.html     | 620    | 620    | 801     | 53.3 | 5        | 429       | 1592          | 17.2                  | 18                  |
| mobile concepts.html  | 592    | 592    | 763     | 39.3 | 5        | 236       | 812           | 8.8                   | 18                  |
| mobile evidence.html  | 608    | 608    | 781     | 34.8 | 5        | 234       | 466           | 6                     | 17.9                |

## After, local (Loop 003 working tree, local server)

[2026-12-19-after-local.json](2026-12-19-after-local.json)

| Profile and page         | FCP ms | LCP ms | load ms | KB   | requests | DOM nodes | visible words | phone/desktop screens | scroll p95 frame ms |
| ------------------------ | ------ | ------ | ------- | ---- | -------- | --------- | ------------- | --------------------- | ------------------- |
| desktop index            | 68     | 68     | 51      | 30.8 | 5        | 118       | 244           | 1.8                   | 17.6                |
| desktop learn.html       | 76     | 76     | 58      | 57.5 | 5        | 456       | 282           | 3.2                   | 17.6                |
| desktop concepts.html    | 72     | 72     | 54      | 40.5 | 5        | 232       | 812           | 4.2                   | 17.6                |
| desktop evidence.html    | 72     | 72     | 55      | 36.9 | 5        | 242       | 526           | 3.5                   | 17.5                |
| desktop experiments.html | 64     | 64     | 49      | 31.6 | 5        | 120       | 304           | 2.3                   | 17.2                |
| desktop watch.html       | 64     | 64     | 47      | 29.4 | 5        | 104       | 129           | 1.7                   | 17.5                |
| desktop about.html       | 60     | 60     | 40      | 29.9 | 5        | 102       | 306           | 2.3                   | 17.3                |
| mobile index             | 568    | 568    | 755     | 30.8 | 5        | 118       | 244           | 3.4                   | 18                  |
| mobile learn.html        | 588    | 588    | 770     | 57.5 | 5        | 456       | 282           | 5.5                   | 17.9                |
| mobile concepts.html     | 616    | 616    | 790     | 40.5 | 5        | 232       | 812           | 8.8                   | 18                  |
| mobile evidence.html     | 592    | 592    | 770     | 36.9 | 5        | 242       | 526           | 6.5                   | 18.1                |
| mobile experiments.html  | 560    | 560    | 740     | 31.6 | 5        | 120       | 304           | 3.7                   | 17.8                |
| mobile watch.html        | 568    | 568    | 740     | 29.4 | 5        | 104       | 129           | 2.7                   | 17.9                |
| mobile about.html        | 576    | 576    | 752     | 29.9 | 5        | 102       | 306           | 3.6                   | 17.9                |

## After, live (<https://sonixz.github.io/rattle-lab/>, commit 37c79d4)

[2026-12-19-after-live.json](2026-12-19-after-live.json)

| Profile and page         | FCP ms | LCP ms | load ms | KB   | requests | DOM nodes | visible words | phone/desktop screens | scroll p95 frame ms |
| ------------------------ | ------ | ------ | ------- | ---- | -------- | --------- | ------------- | --------------------- | ------------------- |
| desktop index            | 164    | 164    | 138     | 10.0 | 5        | 118       | 244           | 1.8                   | 17.5                |
| desktop learn.html       | 180    | 180    | 176     | 14.6 | 5        | 456       | 282           | 3.2                   | 17.5                |
| desktop concepts.html    | 168    | 168    | 142     | 12.4 | 5        | 232       | 812           | 4.2                   | 17.5                |
| desktop evidence.html    | 164    | 164    | 139     | 11.4 | 5        | 242       | 526           | 3.5                   | 17.5                |
| desktop experiments.html | 156    | 156    | 127     | 10.2 | 5        | 120       | 358           | 2.4                   | 17.5                |
| desktop watch.html       | 168    | 168    | 161     | 9.6  | 5        | 104       | 129           | 1.7                   | 17.5                |
| desktop about.html       | 156    | 156    | 146     | 10.0 | 5        | 102       | 306           | 2.3                   | 17.4                |
| mobile index             | 560    | 560    | 717     | 10.0 | 5        | 118       | 244           | 3.4                   | 18.1                |
| mobile learn.html        | 572    | 572    | 728     | 14.6 | 5        | 456       | 282           | 5.5                   | 17.9                |
| mobile concepts.html     | 564    | 564    | 727     | 12.4 | 5        | 232       | 812           | 8.8                   | 17.9                |
| mobile evidence.html     | 588    | 588    | 761     | 11.3 | 5        | 242       | 526           | 6.5                   | 17.9                |
| mobile experiments.html  | 556    | 556    | 708     | 10.2 | 5        | 120       | 358           | 3.9                   | 18                  |
| mobile watch.html        | 540    | 540    | 694     | 9.6  | 5        | 104       | 129           | 2.7                   | 18                  |
| mobile about.html        | 544    | 544    | 703     | 10.0 | 5        | 102       | 306           | 3.6                   | 18                  |
