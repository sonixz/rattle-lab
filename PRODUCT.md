# PRODUCT · Rattle Lab

> The problem, the users and how the product serves them. [VISION.md](VISION.md) says why it exists. Last reviewed: 2026-12-19 · Loop: loop-001

## Problem

Rattle and AnTT are new, experimental and dense. Upstream's documentation is written for people who will build the compiler and write proofs. A curious developer today has to read a long guide, a threat model and a proof-assistant primer, then discover that building the toolchain takes hours and 32 GiB of memory, before they know whether any of it is for them. Claims about the project circulate without the caveats upstream itself gives.

## Users

| Who                                        | Situation                                        | What they need                                                   |
| ------------------------------------------ | ------------------------------------------------ | ---------------------------------------------------------------- |
| Rust developer, curious about verification | Heard of Rattle; has an evening                  | The ideas in plain words, in order, without installing anything  |
| Student or teacher                         | Wants material for a course or a study group     | Progressive labs with objectives and exercises                   |
| Practitioner evaluating Rattle             | Must decide whether to invest time or hardware   | Honest prerequisites, a host check, the trusted base spelled out |
| Contributor                                | Wants to help validate the labs on real hardware | Reproducible commands, an evidence format, clear statuses        |

_These users are assumptions from the owner's brief; none has been interviewed yet._

## Value proposition

The shortest honest path into verified systems programming with Rattle: ten labs in order, a one-second host check before a multi-hour build, and a status on every claim.

## User journey

```mermaid
---
title: User journey — first visit
---
flowchart LR
  need["Need: understand Rattle without wasting an evening"] --> land["Lands on README or site"]
  land --> path["Follows the learning path to a lab"]
  path --> check["Runs the preflight, compares with recorded evidence"]
  check --> decide["Knows what is proven, trusted or planned"]
  decide --> benefit["Benefit: decides to learn, build, or contribute, with eyes open"]
```

_Scope: the first visit of a newcomer, current version. Last reviewed: 2026-12-19._ The step that must feel effortless is finding the learning path and a lab's objectives: one click from the home page. The product deliberately does not offer an online playground or a prebuilt toolchain: there is none upstream, and building one is out of scope.

## Goals

| Goal                                                                                          | How we will know                                              | Target                    |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------- |
| A newcomer finds setup, curriculum, glossary, sources, status and methodology from the README | Links present and checked by `npm run test:links`             | 100% of those, Loop 001   |
| Every lab has objectives, exercises and an honest status                                      | Lab READMEs reviewed against the template                     | 10 of 10, Loop 001        |
| The site is usable on desktop and phone, by keyboard                                          | Playwright desktop and mobile flows, axe with zero violations | pass, every loop          |
| Claims trace to evidence                                                                      | No `measured` without a file in `evidence/`                   | always                    |
| Labs move from outlined to measured                                                           | Builds accepted by the checker, recorded                      | labs 01–05 after Loop 003 |

## Non-goals

- Security assurance or production advice for Rattle.
- Redistributing or forking upstream code.
- Benchmarks without a published method.
- A hosted service, accounts, analytics or comments.

## Principles

- **Evidence before claims.** A plan is labelled as a plan.
- **Readable first.** Every page works without JavaScript and without installing anything.
- **Independent and respectful.** Cite upstream precisely, quote briefly, never imply affiliation.
- **Small and honest beats big and vague.** Two accurate diagrams over twelve decorative ones.

## Assumptions and risks

| Assumption                                                       | Status     | Cheapest test                                                                            |
| ---------------------------------------------------------------- | ---------- | ---------------------------------------------------------------------------------------- |
| Newcomers want a guided path more than upstream's reference docs | assumption | Ask two or three independent readers to try lab 00 and 03 and report where they got lost |
| The labs stay useful before any toolchain build                  | assumption | Same readers: can they do the exercises on paper?                                        |
| Upstream stays available at the pinned revision                  | assumption | `git ls-remote` in each loop                                                             |
| Someone can provide a 32 GiB host                                | unknown    | Owner decision for Loop 003                                                              |
