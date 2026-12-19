# Contributing to Rattle Lab

Thank you for helping. This lab values **accuracy over volume**: a corrected claim is worth more than a new page.

## Ground rules

- **Evidence for every result.** A result is measured only with its command, output and upstream revision in `evidence/` (see [methodology](docs/methodology.md)). Never invent outputs, timings or proof results.
- **Label code.** Quoted from upstream (name the file) or "sketch, not compiled or checked".
- **Stay independent.** Do not imply affiliation with Anthropic or the Rattle authors. Quote upstream briefly and attribute it.
- **Nothing private.** No secrets, tokens, user names, home paths or host names in commits, issues or evidence.
- **Be kind.** Assume good faith; review the claim, not the person.

## Workflow

1. Open an issue first for anything larger than a typo, so the change can be discussed.
2. Create a branch from `main`: `feat/…`, `fix/…`, `docs/…`.
3. Make the change. Run `npm run check` (see [docs/setup.md](docs/setup.md)); it runs the same checks as CI.
4. Open a pull request. Describe what changed, how you checked it, and any evidence added.
5. A maintainer reviews. CI must be green. The project owner merges.

Work by coding agents follows [LOOP.md](LOOP.md): one mission per loop, saved in `loops/`, with a report and a devlog page.

## Commit messages: Conventional Commits

Every commit follows [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/):

```text
<type>(<optional scope>): <description>

[optional body]

[optional footer(s)]
```

Types used here: `feat`, `fix`, `docs`, `test`, `ci`, `build`, `refactor`, `style`, `chore`. Scopes: `site`, `labs`, `preflight`, `evidence`, `docs`, `ci`. Examples:

```text
docs(labs): clarify the requires clause in lab 03
feat(preflight): report the Bazel version when present
fix(site): keep the hero from overflowing on 320 px screens
```

Breaking changes add `!` after the type and a `BREAKING CHANGE:` footer.

## Adding evidence

- Run the command; save the raw output under `evidence/` as `YYYY-MM-DD-description.ext`.
- Add it to [evidence/README.md](evidence/README.md) with the command and date.
- Never edit a recorded output; re-run and add a new file.

## Style

- English, short sentences, active voice.
- Markdown: one H1, fenced code blocks with a language, Mermaid diagrams with a title, scope, "Last reviewed" line and an explanation.
- HTML: semantic elements, labels for every input, visible focus, AA contrast. The browser tests and axe will tell you.
- Formatting is Prettier's job: `npm run format`.

## Versioning

[SemVer](https://semver.org/) for the repository, starting at 0.1.0. Notable changes go in [CHANGELOG.md](CHANGELOG.md).
