# Narration production · ElevenLabs v4 · pilot contract

> Loop 004 · 2026-12-19 · Status: **planned**. No paid call has been made, and no audio exists. Every figure below is either read from a named official page on 2026-12-19, measured by the Loop0 `elevenlabs` expert (0.4.0, 2026-11-17 to 2026-11-19) on another project, or computed here from the editorial branch's files. Facts that only the account can settle are marked **account**.
>
> **Update, Loop 005 (2026-12-19):** the media session reached the account with a key (`am/rattle-lab-media-engineering`, commit `f23a12c`). It settled the **account** rows below: `eleven_v4` is listed for English text to speech, without alpha access, at 100,000 characters a request and a cost multiplier of 1. The plan is **Pro**, active, with about 995,000 credits. Three premade voices were tried on one 180-character line, at 82 credits each (0.456 credit a character, 246 in all, under the owner's 1,000 cap). Settings used: stability 0.40, similarity 0.75. The long episode's estimate is in [ep01-long.md](ep01-long.md#credits).
>
> **Update, Loop 006 (2026-12-20):** the owner chose **Daniel** on `eleven_v4` and set a hard cap of **20,000 credits** for episode 1, retakes included, spent by media only (D25). Media makes the takes outside the repository; the production order is in [ep01-long.md](ep01-long.md#production-order-owners-go-2026-12-19).

The owner decided on 2026-12-19 that the pilot uses no placeholder narration, and that it targets ElevenLabs v4 with no silent substitution of model. This document gathers what must be true before the first paid take. It also sets the contract that the editorial, narration and media work follow.

## 1. What was verified about v4

Official pages were read on 2026-12-19:

- [models](https://elevenlabs.io/docs/overview/models)
- [API pricing](https://elevenlabs.io/pricing/api)
- [pricing](https://elevenlabs.io/pricing)
- [v4 announcement](https://elevenlabs.io/v4)
- [text to speech: convert](https://elevenlabs.io/docs/api-reference/text-to-speech/convert)

| Question                                      | Answer                                                                                                                                                                                                                  | Source                                                         | Level                                                              |
| --------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------ |
| Exact model ID                                | `eleven_v4` (also `eleven_v4_turbo`, a cheaper variant; `eleven_ttv_v4` is voice design, not speech)                                                                                                                    | models page; expert `models` (read from the API on 2026-11-17) | documented, plus measured on another account                       |
| Is it on this owner's account, GA or preview? | No page read states GA, alpha or preview, or a release date                                                                                                                                                             | —                                                              | **account**: `GET /v1/models` (free) gives `requires_alpha_access` |
| English                                       | Listed among 90+ languages                                                                                                                                                                                              | models page                                                    | documented                                                         |
| Text per request                              | **Conflict.** 10,000 characters (API pricing FAQ and v4 FAQ) against 100,000 (models table)                                                                                                                             | the three pages                                                | Use 10,000; our longest block is 256                               |
| Audio tags                                    | Square-bracket directions are the control mechanism; SSML `<break>` is disabled on v4                                                                                                                                   | v4 page                                                        | documented                                                         |
| Voice settings                                | **Conflict.** The generic API schema lists `stability`, `similarity_boost`, `style`, `speed`, `use_speaker_boost`. The expert says v4 takes only `stability` and `similarity_boost`, and the v4 UI shows only those two | convert page; expert `models` and `voices`                     | Send only the two, see section 4                                   |
| Text around a take                            | `previous_text` and `next_text` accepted (generic schema), and measured on v4 by the expert                                                                                                                             | convert page; expert `models`                                  | documented and measured                                            |
| Pronunciation dictionaries                    | Up to 3 per request; still apply on v4                                                                                                                                                                                  | convert page; v4 page                                          | documented                                                         |
| Character times ("with timestamps")           | Not on the pages read. The expert measured the same audio and cost as a plain take                                                                                                                                      | expert `elevenlabs-timed-take`                                 | measured on another account                                        |
| Price                                         | 1 credit per character through the API for v4, v3 and Multilingual v2. In dollars, $0.08 per 1,000 characters (v4 Turbo $0.04)                                                                                          | pricing FAQ; API pricing                                       | documented                                                         |
| Price seen in practice                        | 0.41 credit per character on a Creator plan (211 credits for 512 English characters on v4)                                                                                                                              | expert `credits-and-prices`, 2026-11-18                        | measured once, one account                                         |
| English pace                                  | 14.4 characters a second at the model's own pace                                                                                                                                                                        | expert `models`, 2026-11-18                                    | measured once                                                      |
| Plans                                         | Free $0 and 10k credits a month, no commercial use. Starter $6 and 30k. Creator $22 and 121k. Pro $99 and 600k. Starter and above carry a commercial licence                                                            | pricing page; expert `usage-rights`                            | documented                                                         |
| Parallel speech calls                         | Creator 5, Pro 10 (the page layout was ambiguous)                                                                                                                                                                       | pricing page; expert                                           | documented, low confidence                                         |

Two consequences matter before any spending:

- **The right to publish depends on the plan on the day each take is made**, and content from a **beta** feature is excluded from the commercial licence (expert `usage-rights`). If the account lists v4 as alpha or preview, the pilot can be made but its publication terms must be read again.
- **`eleven_v4_turbo` costs half, but it is not what the owner asked for.** Nothing switches to it without the owner's word.

## 2. Credentials: what exists, without opening anything

Each item was checked by presence only, never by value, on 2026-12-19:

| Place                                          | Finding                                                                                                                                                                             |
| ---------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| This session's environment                     | No `ELEVENLABS_API_KEY` (also no `XI_API_KEY` or `ELEVEN_API_KEY`). Tested with a presence test that prints nothing of the value                                                    |
| This repository and its three studio worktrees | No `.env`, `.env.keys` or `.env.local`                                                                                                                                              |
| `dotenvx`                                      | Installed, 2.38.2                                                                                                                                                                   |
| Other projects of the owner                    | Four hold a dotenvx pair (`.env` and `.env.keys`). Several projects' code reads `ELEVENLABS_API_KEY`. The files were not opened, so which pair holds an ElevenLabs key is not known |
| Media branch                                   | Its adapter reads `ELEVENLABS_API_KEY` from the environment, only with `--allow-paid`, and never writes it                                                                          |

**Missing access:** this session has no ElevenLabs key. The expert's rule for a key in another project is to ask first, so no key was borrowed. The owner chooses one of three ways:

1. **(Recommended)** A new key for this project, restricted to Text to Speech (plus "read user" to check the plan and credits), with a credit quota of about 30,000 and a 30-day expiry. Store it with dotenvx from the owner's own terminal, in the repository root:

   ```sh
   read -rs -p "ElevenLabs key: " k; echo; dotenvx set ELEVENLABS_API_KEY "$k"; unset k
   ```

   `.env.keys` must stay out of git. The repository's `.gitignore` already ignores `.env` and `.env.*` (checked 2026-12-19). Alternatively, put the key in the session's environment through Agent Manager, under the name `ELEVENLABS_API_KEY`, and restart the session.

2. Reuse the key already stored in one of the owner's projects through `dotenvx run --strict -f <that project>/.env -fk <that project>/.env.keys`, never copying it. The owner names the project.
3. No key: the owner supplies recordings, and the media branch's `file` provider takes them.

Once a key is reachable, three free checks come before anything paid:

- `GET /v1/models`: is `eleven_v4` there, and is it alpha?
- `GET /v1/user/subscription`: the plan and the credits left.
- An empty text-to-speech request: the permission. This proves it for speech, as the expert measured.

## 3. Voice options

No voice can be named honestly yet. The account's voices and the library are read through the API with a key, and the expert forbids voice IDs from memory. The procedure, by ear, comes from expert `voices`:

1. **Free:** list premade voices and search the library with `language=en`. Give the owner 4 to 6 previews, by name.

   What the series bible asks for is a calm, adult, explanatory narrator, close to a documentary: not a salesperson, not a character. So the candidate shortlist is:
   - two premade voices, which can be used on every plan and never disappear;
   - two library voices with a long notice period and a `rate` of 1. A rate of 3 cost 2.4 times as much on 2026-11-17.

2. **Paid, small:** the same audition text with each voice the owner keeps. The text is scene s06 (line v05, 256 characters), because it carries the hard names: Rattle, Rust, Anthropic.
3. **Paid, small:** one whole block with the chosen voice, at two stability values (0.45 and 0.6). The owner judges the pace and tone.
4. The chosen voice's name and kind are written in the take records. The voice ID of a premade or library voice may be committed. A clone's ID never is.

A clone of the owner's own voice is possible, with their consent and a few minutes of spontaneous speech (expert `clone-the-persons-voice`). It is not recommended for the pilot unless the owner wants to be the narrator.

## 4. Settings for v4

| Setting                               | Value                                                              | Why                                                                                                  |
| ------------------------------------- | ------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------- |
| `model_id`                            | `eleven_v4`, named in every request                                | Owner's directive; a request without a model gets a default                                          |
| `stability`                           | 0.5 to start, then the value the owner picks from the audition     | Expert default                                                                                       |
| `similarity_boost`                    | 0.75                                                               | Expert default                                                                                       |
| `style`, `speed`, `use_speaker_boost` | Not sent                                                           | The expert says v4 does not take them. If the first real take shows otherwise, record it as a lesson |
| `previous_text` / `next_text`         | The neighbouring lines' spoken copy                                | Keeps the tone joined from take to take                                                              |
| Pronunciation dictionary              | Alias rules for the names in section 5                             | v4 disables SSML breaks; aliases still apply                                                         |
| Output                                | `mp3_44100_128` for takes; the media branch converts to 48 kHz WAV | Allowed on every plan                                                                                |
| Endpoint                              | Text to speech **with timestamps**                                 | Character times give measured cues at no extra cost (expert)                                         |
| One take per block                    | One block is one scene's line                                      | Pace is natural on whole blocks; a retake changes one block only                                     |
| Calls                                 | One after another                                                  | Concurrency is limited and the order keeps the text around stable                                    |

**Audio tags:** none in the first takes. The episode is calm, and a tag wears off after about ten seconds (expert `an-audio-tag-wears-off`). Tags are added only where the owner hears a flat passage. They stay out of the subtitles.

## 5. Episode 1 narration, ready for production except for approval

The words come from the editorial branch: `studio/editorial/episodes/ep01/narration-en-voice.txt` at commit `72b8114` on `am/rattle-lab-editorial-education`, draft 1, **not approved**. Nothing is generated before the owner approves them word for word (gate 2).

Production notes for the editorial agent:

- **Pronunciation, dictated by the owner** before any take, then written as alias rules:
  - Rattle
  - AnTT (if it is said in a later episode)
  - Claude Code
  - Anthropic
  - Rust
  - Linux
  - "gibibytes", or say "gigabytes" for a general audience
- **Numbers.** The spoken copy writes "thirty-two gibibytes" and "fifteen and a half". The expert's experience is that v4 reads figures well. Keep words for these two only if the owner's ear prefers them in the trial.
- **Truth check.** Line v13 ("We have not run Rattle yet … Nothing in this episode was compiled or proved") is still true after Loop 003. AnTT has been built and run, but Rattle has not, and episode 1 shows no checked program. Episode 4 carries the AnTT result.
- The subtitles use the written copy (`narration-en.txt`). The voice reads the spoken copy.

### Scene timing, estimated

The times below are computed from the editorial `scenes.json` and the spoken copy, at 14.4 characters a second. They become **measured** after the takes.

| Scene     | Line     | Characters | Voice, est. s | Planned shot s | Title                                   |
| --------- | -------- | ---------: | ------------: | -------------: | --------------------------------------- |
| s01       | v01      |         81 |           5.6 |            8.0 | Cold open: who checks the agent?        |
| s02       | —        |          0 |           0.0 |            4.0 | Series title                            |
| s03       | v02      |        126 |           8.8 |           10.5 | Meet the architect                      |
| s04       | v03      |        175 |          12.2 |           13.5 | Three roles on a building site          |
| s05       | v04      |        161 |          11.2 |           13.0 | The same roles in software              |
| s06       | v05      |        256 |          17.8 |           19.5 | What Rattle is                          |
| s07       | v06      |        168 |          11.7 |           13.0 | Down to the bytes                       |
| s08       | v07      |        138 |           9.6 |           11.0 | A contract is a spec sheet              |
| s09       | v08      |        195 |          13.5 |           15.0 | A hybrid system                         |
| s10       | v09      |        171 |          11.9 |           13.5 | The wrong building, perfectly inspected |
| s11       | v10      |        183 |          12.7 |           14.5 | What every inspection trusts            |
| s12       | v11      |        165 |          11.5 |           13.0 | Open data as the site survey            |
| s13       | v12      |        161 |          11.2 |           13.0 | The series question                     |
| s14       | v13      |        211 |          14.7 |           17.0 | Where we stand: not run                 |
| s15       | v14      |        140 |           9.7 |           11.5 | Command, output, revision               |
| s16       | v15      |        138 |           9.6 |           11.0 | Next time, and who we are               |
| **Total** | 15 lines |  **2,469** |     **171.5** |      **201.0** | inside the 180–260 s target             |

Every shot already leaves its line room to breathe. After the takes, each scene's length becomes the measured take plus the lead (0.5 s) and the air (0.5 s) of the manifest's defaults. Each cue's anchor word (for example "Who checks" in s01) gets its time from the take's character times.

## 6. The shared contract

```mermaid
flowchart LR
  ed["Editorial<br/>approved words, ids, spoken copy"] --> g2{"Owner gate 2<br/>words approved"}
  g2 --> na["Narration<br/>takes with timestamps, records"]
  na --> ear{"Owner listens<br/>voice, names, pace"}
  ear --> ti["timing.json<br/>measured sentence and cue times"]
  ti --> de["Design<br/>animations on cue times"]
  ti --> me["Media<br/>assembly, subtitles, checks"]
  me --> g3{"Owner gate 3<br/>final cut, no publication"}
```

Editorial hands approved words to narration. The owner listens before the times are measured. Design and media both read the same timing file, so a change in a take moves the picture with it.

| File                                                    | Written by                            | Read by                      | Rule                                                                                                                                                                      |
| ------------------------------------------------------- | ------------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `studio/editorial/episodes/epNN/narration-en-voice.txt` | Editorial                             | Narration                    | One line per id (`vNN \| text`). Header `APPROVED <date> by owner` once gate 2 passes. Words change only with the owner's word, and a change invalidates that line's take |
| `studio/editorial/episodes/epNN/narration-en.txt`       | Editorial                             | Media (subtitles)            | Same ids and words, written form                                                                                                                                          |
| `studio/editorial/episodes/epNN/scenes.json`            | Editorial, then media for times       | Design, media                | `voice.line`, `cues[].anchor`, `timing: estimated` becomes `measured`                                                                                                     |
| `studio/narration/pronunciation.json`                   | Narration, from the owner's dictation | Narration                    | Alias rules: `{ "grapheme": "...", "alias": "..." }`                                                                                                                      |
| Takes `epNN/vNN-<hash>.mp3`                             | Narration                             | Media                        | **Outside git.** Kept in a local folder that is backed up, named by the request hash, never overwritten                                                                   |
| Take records `studio/narration/epNN/vNN-<hash>.json`    | Narration                             | Media, the record of sources | Committed; fields below; never a key                                                                                                                                      |
| `studio/narration/epNN/timing.json`                     | Narration                             | Design, media                | Per line: start, end, sentence times; per cue: anchor time                                                                                                                |

**Take record fields:**

- `line`, `episode`, `textSha256`;
- `model_id`, `voice_name`, `voice_kind` (premade, library or clone), `voice_id` (except a clone);
- `settings`, `dictionary_ids`, `previous_text_sha256`, `next_text_sha256`, `output_format`;
- `endpoint`, `madeAt`;
- `request_id` and `character_cost` from the response headers;
- `durationSec` (ffprobe) and `loudnessLUFS`;
- `plan` and `planReadAt` (from `GET /v1/user/subscription`, or stated by the owner);
- `approvedByEar` (null until the owner listens).

### For the media branch (to apply on its own branch)

Its adapter (`studio/media/lib/narration/elevenlabs.mjs`, commit `88a337a`) mostly matches this contract: no key in files, paid only with `--allow-paid`, takes kept by hash, `previous_text`/`next_text`, the model always named. Three points differ:

1. It sends `style: 0.2` and `use_speaker_boost` with every model. For `eleven_v4`, send only `stability` and `similarity_boost`.
2. It calls the plain endpoint. The contract asks for **with timestamps** and the timing file.
3. Its take records keep the request and cost headers but not the voice name and kind, the plan, the duration or the loudness. Add them.

The placeholder provider can stay as a test tool. It is no longer an option for the pilot.

## 7. Credit estimate, before any call

Method: count the characters actually sent. The upper bound uses ElevenLabs' stated 1 credit per character. The middle figure uses the 0.41 measured once on a Creator plan; it is not promised. The text sent as `previous_text`/`next_text` is assumed not billed; that is **not established**, so the upper bound would rise by at most twice the text if it were.

| Item                                                         |    Characters |    Credits, upper bound |                At 0.41 |
| ------------------------------------------------------------ | ------------: | ----------------------: | ---------------------: |
| Voice previews (premade and library samples)                 |             — |                       0 |                      0 |
| Auditions: 4 voices × block v05                              |         1,024 |                   1,024 |                    420 |
| Settings trial: chosen voice × 2 stability values × v05      |           512 |                     512 |                    210 |
| Episode 1, all 15 lines                                      |         2,469 |                   2,469 |                  1,012 |
| Episode 1 retakes, allowance 50 %                            |         1,235 |                   1,235 |                    506 |
| **Episode 1 total**                                          |         5,240 |               **5,240** |              **2,148** |
| Episodes 2–5, not written yet: 180–260 s each at 14.4 char/s | 10,400–15,000 |           10,400–15,000 |            4,260–6,150 |
| Their retakes, 50 %                                          |   5,200–7,500 |             5,200–7,500 |            2,130–3,080 |
| **Pilot, all 5 episodes**                                    |               | **about 20,800–27,700** | **about 8,500–11,400** |

- A library voice with `rate` above 1 multiplies its lines, so prefer a rate of 1.
- Music and effects are not in this estimate; the owner asked for narration. If wanted later, budget 900 credits a minute for music (stated) and about 200 per effect (stated).
- **Fit:** the Free plan (10k a month) cannot cover the upper bound and gives no commercial use. Starter (30k) covers it with little room. Creator (121k) covers it comfortably. The account's plan and credits left are **account**.
- **Proposed key quota:** 30,000 credits. The first take's real cost header revises the estimate.

## 8. Gates before paid generation

1. The owner chooses the key route (section 2). The free checks pass: `eleven_v4` is listed, the plan and credits are read, and the permission is proven.
2. The owner approves the budget: about 5,300 credits for episode 1 including auditions, or about 28,000 for the pilot.
3. The owner listens to the free previews and keeps 2 to 4 voices. Then the paid auditions run (about 1,500 credits), and the owner picks one voice and a stability value.
4. The owner dictates the pronunciations.
5. The owner approves episode 1's words word for word (gate 2 of the [pilot plan](episodes-pilot.md)).
6. Then the 15 takes, with timestamps, run one after another. Their records are committed, and the owner listens before the timing is used.

Nothing is published, and nothing goes to YouTube. The final cut stays a local file for the owner (gate 3).
