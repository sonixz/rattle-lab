# Episodes pilot plan

A first run of 5 short episodes, made to test the whole studio pipeline (editorial → design → media → owner review) before any longer series. Written in Loop 003, 2026-12-19. **Status: proposed. Nothing is published, and nothing will be published without the owner's approval of each final cut. YouTube publishing is out of scope.**

The episodes come from the editorial branch's proposed roadmap (`studio/editorial/episode-roadmap.md` on `am/rattle-lab-editorial-education`; not merged yet) and keep its numbering and titles. Two things changed since that roadmap was written: the AnTT proof checker was built on the maintainer host in Loop 003, and the owner asked for an emphasis on designing agentic systems with Claude Code.

## The five pilot episodes

| #   | Working title                    | The question                                            | What it shows, all from recorded evidence                                                                                                                           | Readiness                                                       |
| --- | -------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| 1   | The Spec Sheet and the Inspector | If an agent writes the software, who checks it?         | The three roles (specification, agent, checker), quoted upstream text, the lab's concepts page                                                                      | Draft storyboard and narration written on the editorial branch  |
| 2   | Briefing the Contractor          | How do you give an agent a brief it cannot misread?     | This lab's own brief files (`CLAUDE.md`, `LOOP.md`, a loop mission and its report) as real captures; how the loops are run                                          | Ready to write; showing a real session needs the owner's choice |
| 3   | Can My Machine Build It?         | What does it take to set up the inspector's office?     | The read-only preflight and its `not_ready` verdict; the build options, free and paid; the AnTT-only build with its time and memory ([evidence](../evidence/antt/)) | Ready to write                                                  |
| 4   | The Inspector at Work            | What does it look like when a checker says yes, and no? | `antt check` accepting an upstream fixture and refusing another, real output ([evidence](../evidence/antt/)); clearly AnTT, not Rattle                              | Ready to write if the Loop 003 AnTT records stand               |
| 5   | What a Verified Build Rests On   | What does the inspector trust without checking?         | The trusted base: kernel, toolchain, caches, the specification itself; upstream's threat model, quoted                                                              | Ready to write                                                  |

Order: 1, 2, 3, 4, 5. Episode 1 asks the question. Episode 2 is about designing with an agent, which matches the owner's emphasis. Episodes 3 and 4 show real runs. Episode 5 says honestly where the guarantee stops.

What the pilot never shows: a Rattle program compiled or checked, because none has been yet. It also never shows a benchmark, or a claim without a recorded source. Each episode ends on the same honest status line as the [landing page](../public/index.html).

## Who does what

```mermaid
flowchart LR
  ed["Editorial<br/>story, narration, claims with sources"] --> g1{"Owner gate 1<br/>story"}
  g1 --> g2{"Owner gate 2<br/>words"}
  g2 --> de["Design<br/>scenes from the lab's visual system"]
  de --> me["Media<br/>capture, narration, subtitles, render"]
  me --> g3{"Owner gate 3<br/>final watch"}
  g3 -->|"approved"| keep["Kept in the lab, not published"]
  g3 -.->|"separate owner decision"| pub["Publication: out of scope"]
```

_Scope: one pilot episode, from script to approved cut. Last reviewed: 2026-12-19._ Each workstream works on its own branch and folder ([integration rules](integration.md)). The owner has three gates: the story, the exact words, and the final watch. Even an approved cut stays in the lab; publishing it anywhere is a separate decision the owner has not made. Left out: release dates, which depend on the gates.

| Workstream | Branch and folder                                        | Delivers for each episode                                                   |
| ---------- | -------------------------------------------------------- | --------------------------------------------------------------------------- |
| Editorial  | `am/rattle-lab-editorial-education`, `studio/editorial/` | Storyboard, narration, scene manifest, claims table with a source per claim |
| Design     | `am/rattle-lab-studio-design`, `studio/design/`          | A deck of 1920×1080 scenes built from the manifest                          |
| Media      | `am/rattle-lab-media-engineering`, `studio/media/`       | Captured frames, narration track, subtitles, the rendered file, checks      |
| Core lab   | `main`                                                   | The evidence the episode cites, this plan, integration                      |

Episode 1 is now a **10–12 minute** documentary of about 30 compositions (owner, 2026-12-19). Its contract between editorial, Fable design and media is [ep01-long.md](ep01-long.md).

## Rules for the pilot

- **Every claim cites a source** in the claims table: an upstream file at the pinned commit, or a record in `evidence/`. If a claim has no source, it is cut.
- **Voice:** real narration with ElevenLabs `eleven_v4`, no placeholder (owner's directive, 2026-12-19). No model is substituted without the owner's word. Every paid call waits for the owner's approval of the budget, the voice and the words, and no key ever goes into git. The contract, the verified facts, the estimate and the gates are in [narration-production.md](narration-production.md).
- **Renders stay out of git.** The recipe and manifest are committed; the video file is not.
- **No publication.** No upload to YouTube or any other site, and no player on the lab's website. The [Watch page](../public/watch.html) says plainly that nothing is published.

## Hand-offs between branches

1. Editorial: merge `origin/main` and confirm episode 1 still matches the evidence. Then draft episodes 2 to 5 in the order above.
2. Design: build episode 1's deck from the editorial manifest.
3. Narration and media: after the gates of [narration-production.md](narration-production.md), make episode 1's takes with timestamps, write `timing.json`, render, and run the automated checks. The media branch applies the three adapter changes listed there.
4. When a branch is ready, it writes `studio/<area>/HANDOFF.md` and the integrator merges it ([integration](integration.md)).

## Open questions for the owner

- Should episode 2 show a real Claude Code session, cleaned of private data, or only the brief files?
- Who is the audience? The editorial bible targets building architects who do not program, while the landing page now speaks to people designing agentic systems. Can the pilot serve both, or should it pick one?
- Narration (decided: ElevenLabs v4): which key route, which budget, which voice? See [narration-production.md](narration-production.md#8-gates-before-paid-generation).
- After the pilot: publish, keep private, or stop?
