# Loop 003 — A concise public site, an AnTT-only build, and an episode pilot plan · Rattle Lab

> Mission rendered by loop0 · 2026-12-19 · save as `loops/003-mission.md` before building
> Project: `rattle-lab` · Loop: `loop-003` · Repository: existing — inspect before changing · Size: medium

## Objective
Make the public site a short, fast, editorial front door: why the lab exists, why designing agentic systems with Claude Code alongside formal verification is worth learning, what is proven versus planned, and three entry points (Experiments, Watch, Learn) with detail one click deeper. Measure performance before and after in a real browser on desktop and throttled mobile. Run the AnTT-only build as a capped, low-resource experiment and record its real result. Prepare a 4-5 episode pilot plan with the studio branches, publishing nothing.

## Context
- Loops 001 and 002 delivered; site live at https://sonixz.github.io/rattle-lab/ and deployed from main on push (D12, kept as the reversible default).
- Owner feedback: the site feels slow and overly complex and exposes too much model-generated material.
- Pages are small on disk (home 13.7 KB HTML, 17 KB CSS); the feeling of slowness has to be measured, not guessed.
- Upstream AnTT alone builds in about 15 min with about 9 GiB (antt/README.md at the pin); host has 12 cores, 15.5 GiB, about 12 GiB available; rustup not installed.
- Editorial branch has a proposed 12-episode roadmap and an episode 1 draft; design branch has an episode template; media branch a pipeline mission; none pushed.

## Request (user’s words)
> Owner feedback: public site feels slow and overly complex, exposing too much model-generated material. Start next site simplification loop now: preserve rich docs in repo, make public landing concise, fast, editorial, explain why lab exists, value of designing agentic systems with Claude Code and formal verification, what is proven vs planned, 3 clear entry points (experiments, watch, learn), progressive disclosure, no huge generated content on landing. Measure actual performance before/after with browser and mobile; avoid claiming speed gains without evidence. Keep Pages deploy on main for now as reversible default. Also plan and if feasible run AnTT-only build as low-resource experiment, but do not start full compiler, alter WSL settings or spend money. Coordinate with studio agents and prepare 4–5 episode pilot plan; no YouTube publishing. Report blockers.

## The promise — mandatory
The product's promise makes these mandatory. They are in scope even if the loop is small.

- Evidence first: proven means a recorded checker or command result; everything else is labelled planned.
- Independent lab: no upstream affiliation implied.
- No speed claim without before/after measurements.

## Decisions
### Confirmed by the user — requirements
- **Deploy:** Keep Pages deploy on push to main as the reversible default. — Owner: 'Keep Pages deploy on main for now as reversible default.'
- **Landing structure:** Three entry points: Experiments, Watch, Learn; progressive disclosure. — Owner's words in this loop.
- **AnTT experiment limits:** AnTT only, memory-capped, no WSL change, no spending, no full compiler. — Owner's words in this loop.

### Assumed — revisit if the environment says otherwise
- **rustup install:** Install rustup user-locally (~/.rustup, ~/.cargo) from the checksum-verified official installer, without editing shell profiles; removable with rustup self uninstall. — Needed to run the AnTT build the owner asked for; reversible and free.
- **Where the rich content goes:** Keep learn, concepts, research and evidence pages one click deeper, trimmed of repetition; the repository docs stay unchanged. — Owner: preserve rich docs in repo; no huge generated content on landing.

## Carried over — not finished
These items were not completed according to the previous report. They are not done.

- Owner acceptance of Loops 001 and 002.
- Confirm D13 integration rules and area loop ids.
- Merge studio branches when pushed and ready.
- Independent reader test.
- Owner answers on build options (second machine, WSL2 limits).
- Read the AnTT primer and the Verus guide.
- 4 low-severity dev-only npm audit findings.
- Confirm English and Apache-2.0; copyright holder in LICENSE and NOTICE.

## Scope
- scripts/measure-perf.mjs: median of 5 cold-cache runs per page, desktop and throttled mobile (Pixel 7, 150 ms RTT, 1.6 Mbit/s, CPU 4x); FCP, LCP, load, bytes, requests, DOM nodes, words, page length in screens; before (live) and after (local and live) in evidence/perf/.
- New landing page: short editorial hero, why the lab exists, why agentic design plus formal verification, a small proven/planned panel linked to evidence, three entry points (Experiments, Watch, Learn), details behind links or <details>.
- Simpler navigation on every page (Experiments, Watch, Learn, About); Experiments and Watch pages; long lists one click deeper; the rich docs stay in the repository.
- AnTT-only build: rustup installed user-locally from a checksum-verified installer, cargo build of antt and antt-core at the pin under a memory cap (systemd scope), outside the repository; one upstream example checked; commands, duration, peak memory and verdict in evidence/.
- docs/episodes-pilot.md: 4-5 pilot episodes drawn from the editorial roadmap, with what each can show today, owners per workstream, gates, and no publication.
- Update integration doc, STATUS, README status, CHANGELOG, DECISIONS, report and devlog.

## Out of scope
- The full Rattle compiler bootstrap.
- Changing WSL settings (.wslconfig) or any system configuration.
- Any spending: paid runners, cloud machines, API credits.
- Publishing videos to YouTube or anywhere else.
- Merging studio branches that are not pushed and marked ready.
- Rewriting the lab READMEs or docs in the repository (they are preserved).

## Loop contract
Follow the loop described in `LOOP.md` at the repository root: **Mission** → **Discover** → **Plan** → **Build** → **Validate** → **Document** → **Report**. If `LOOP.md` is missing, say so in your report and follow these steps anyway.

For this loop:
- **Discover:** Measure the live site before any change. Read the editorial roadmap and the design template before planning the pilot.
- **Validate:** Same perf script after the change, locally and live; compare medians. Real-browser walk of the three entry points on desktop and phone with screenshots.
- **Document:** evidence/perf/ and evidence/antt/ records; episodes pilot plan; devlog with before/after screenshots.

## Acceptance criteria
- [ ] Experience: A first-time visitor understands in under 30 seconds what the lab is and where to click.
- [ ] Experience: A phone visitor sees the headline and the first entry point without scrolling.
- [ ] Experience: Someone who wants detail finds it one click away, never on the landing page.
- [ ] Experience: The Watch page says plainly that no episode is published yet.
- [ ] The landing page states why the lab exists, the value of agentic design with formal verification, and proven vs planned, and offers exactly three primary entry points: Experiments, Watch, Learn.
- [ ] On a phone, the hero and the three entry points are reachable within about two screens; the landing has far fewer words than before (measured).
- [ ] Before and after performance records exist for desktop and throttled mobile with the same script and settings; any speed claim in docs cites them, and differences within noise are called noise.
- [ ] Every page passes html-validate, the link check, Playwright desktop + mobile with axe, locally and live after deploy.
- [ ] AnTT experiment: either a recorded successful build plus one upstream example checked, or a recorded stop with the reason; no full bootstrap, no WSL change, memory capped.
- [ ] docs/episodes-pilot.md lists 4-5 pilot episodes with readiness from evidence and states that nothing is published.
- [ ] npm run check passes; CI and Pages green; report validated; Brain journal proposed.
- [ ] Real use: every form and main flow done in a real browser, as a user would (not only through tests that call the code directly), with screenshots or transcripts in the devlog; what is handed to the user to use (a link, a command, a password) is tried exactly as it is written to them; if that cannot run here, the check is `not_run`, carried over and named in the summary.
- [ ] This mission is saved as `loops/003-mission.md` and the report as `loops/003-report.json`.
- [ ] The project documents listed in `LOOP.md` and their diagrams are updated wherever this loop changed what they describe.
- [ ] If the devlog standard is on: `devlog/loop-003.html` tells this loop and is linked from `devlog/index.html`.

## Risks and unknowns
- The AnTT build competes for memory with other agents on the same host; a cgroup cap and a watch on available memory limit the harm.
- Perf numbers on a shared machine are noisy; medians of 5 runs and same settings before and after.
- Cutting content can hide honest caveats; the proven/planned panel and links to evidence keep them one click away.

## Honest reporting
The honest reporting rules in `LOOP.md` apply: a test is `passed` only if you ran it and saw it pass; anything not executed is `not_run`. Only the user accepts a loop.

## Report
Write `loops/003-report.json` (format in `LOOP.md`), starting from these values, then give the user a short summary. Do not add a status or acceptance field.

```json
{
  "schemaVersion": "loop0.report/1",
  "projectId": "rattle-lab",
  "loopId": "loop-003"
}
```
