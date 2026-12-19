# Integration on main

How parallel work lands on `main` without anyone's work being overwritten. Written in Loop 002 (2026-12-19), when the owner authorised parallel branches for studio design, the media pipeline and editorial. **Status: proposed by the integrator, not yet confirmed by the owner.**

## In two minutes

1. **Write only in your own folder** (table below). Need a change outside it? Ask the integrator in your branch's handoff note.
2. **Keep your branch current** with `git merge origin/main`. Do not rebase a branch you have pushed, and never force-push.
3. **Before asking for a merge**, run `npm run check` at the root plus your area's own tests, and push. CI runs on every push to every branch.
4. **Say you are ready** in `studio/<area>/HANDOFF.md`: the commit, what changed, the commands you ran and their results, and anything left `not_run`.
5. **The integrator merges** with `git merge --no-ff`, runs the full check again, then pushes `main`. A push to `main` redeploys the website, but the website publishes only `public/` and `devlog/`, never `studio/`.

## Who owns what

| Area                                                     | Branch                              | Owns (writes freely)         | Its loops                 |
| -------------------------------------------------------- | ----------------------------------- | ---------------------------- | ------------------------- |
| Core lab: labs, docs, site, CI, project documents        | `main` (the integrator's session)   | everything outside `studio/` | `loops/NNN-*`             |
| Studio design: tokens, slide and scene templates         | `am/rattle-lab-studio-design`       | `studio/design/`             | `studio/design/loops/`    |
| Editorial and education: episodes, scene manifest schema | `am/rattle-lab-editorial-education` | `studio/editorial/`          | `studio/editorial/loops/` |
| Media engineering: HTML-to-video pipeline                | `am/rattle-lab-media-engineering`   | `studio/media/`              | `studio/media/loops/`     |

**Shared files** are changed only by the integrator, on request: `README.md`, `CHANGELOG.md`, `STATUS.md`, the project documents at the root, `package.json` and `package-lock.json`, `.github/`, lint and format configs, `public/`, `devlog/`, `loops/`. This is what keeps merges free of conflicts: when areas don't overlap, any merge order works.

## Merge order

When several branches are ready together, they merge in the order of their contract. Editorial defines the scene manifest, design renders scenes from it, and media turns them into video.

```mermaid
flowchart LR
  ed["Editorial<br/>studio/editorial<br/>scene manifest schema"] --> de["Studio design<br/>studio/design<br/>templates, tokens"]
  de --> me["Media<br/>studio/media<br/>capture, narration, render"]
  me --> main["main<br/>full check, CI green"]
  main --> pages["Pages deploy<br/>public/ and devlog/ only"]
```

The order only matters where one area uses another's output: a schema change in editorial must merge before the design or media change that relies on it. Each merge is checked alone. If one fails, the next one waits; the failing one is never fixed by editing it on `main`.

## Checks before a merge

The integrator runs these on the merge result, before pushing `main`:

- [ ] The branch's last CI run is green, and the handoff note gives the commit it describes.
- [ ] The branch changes only its own folder: `git diff --name-only origin/main...BRANCH` lists nothing outside it, unless the handoff asked for it.
- [ ] `npm run check` passes on the merge result. Prettier, markdownlint, the Mermaid checker and the link checker already cover `studio/**/*.md`.
- [ ] The area's own tests pass. Once the area is merged, its command is added to CI. Tests that need tools CI lacks (FFmpeg, for example) skip with a printed reason; they do not fail silently.
- [ ] No secret, key, personal path, user name or private session content. The gitleaks scan in CI runs over the full history.
- [ ] No rendered video or audio and no large binaries in git. Recipes, manifests and small fixtures belong in git; renders do not.
- [ ] No paid call (narration API credits, cloud rendering) was made without the owner's approval for spending.

## Hard stops

The integrator stops and asks the owner before:

- **Publishing a video or audio file anywhere**: Pages, a release, a video site.
- **Any external spending**: API credits, larger runners, cloud machines, paid plans.
- **Changing repository settings**, beyond the Pages source enabled in Loop 002.
- **Rewriting history** on any shared branch.

## Loop ids across areas

Each area keeps its own loop files in its own folder, so files never collide. Loop **ids** can still clash: the media branch's mission is numbered `loop-002`, the same as the core Loop 002. Proposal, for the owner to confirm: before merging, an area's report uses the project number plus a letter for its area, such as `loop-002m` (media), `loop-002d` (design, already used) and `loop-002e` (editorial, already used). Its folder and file names stay as they are.

## Episodes pilot

The first joint work of the three areas is a pilot of 5 episodes, described in [episodes-pilot.md](episodes-pilot.md): editorial writes, design builds the scenes, media renders, and the owner approves at three gates. Nothing is published.

## Conflicts

- **In an area's own folder**, the area's version wins, always.
- **In a shared file**, both sides are kept, and the integrator writes down what was combined in the merge commit message.
- If a branch edited a shared file without asking, the integrator does not merge it. They report it in the branch's handoff note and in the loop report.

## Where things stand (2026-12-19)

| Branch                              | Commits ahead of `main` | Pushed | Ready |
| ----------------------------------- | ----------------------- | ------ | ----- |
| `am/rattle-lab-studio-design`       | 0 (work not committed)  | no     | no    |
| `am/rattle-lab-editorial-education` | 0 (work not committed)  | no     | no    |
| `am/rattle-lab-media-engineering`   | 1 (its mission)         | no     | no    |

Nothing has been merged yet. All three branches start from `cc566da`; `main` has moved ahead with Loop 002, and since the areas don't overlap, merging `origin/main` into each branch should be conflict-free.

## Narration contract

The files that editorial, narration, design and media exchange for the pilot's voice (approved words, pronunciation, take records, `timing.json`) are defined in [narration-production.md](narration-production.md#6-the-shared-contract). Generated audio stays out of git; records are committed. No paid call without the owner's approval.
