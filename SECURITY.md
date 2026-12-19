# Security policy

## Scope

Rattle Lab is an educational repository and a static website. It runs no server, stores no data, uses no secrets and makes no external requests from its pages. The only code a reader runs is `scripts/preflight.sh`, which is read-only.

**This lab gives no security assurance about Rattle or AnTT.** Upstream describes both as research previews that are not security audited and must not be used to verify untrusted or malicious code. Report vulnerabilities in Rattle or AnTT to their upstream project, not here.

## Reporting a problem in this repository

Examples: a script that writes or sends something it should not, a page that leaks data, a committed secret, a supply-chain issue in our dev tooling.

- Use GitHub's **private vulnerability reporting** for this repository if it is enabled (Security tab → "Report a vulnerability").
- Otherwise open an issue that says only "security contact requested", without details, and a maintainer will reply.
- Please do not post exploit details publicly before a fix.

We aim to acknowledge reports within a week. This is a volunteer project; there is no bug bounty.

## Practices

- No secrets in the repository; `.env*` files are ignored; CI runs a gitleaks secret scan over the full history.
- GitHub Actions are pinned to commit SHAs and run with least privilege (`contents: read`; Pages deploy adds only `pages: write` and `id-token: write`).
- Dev dependencies are pinned exactly in `package.json` and locked in `package-lock.json`. `npm audit` results are recorded in each loop report.
- Evidence files are reviewed for private data (user names, paths, host names) before commit.

## When you build Rattle

Follow upstream's advice: do not share AnTT or Bazel caches with people or jobs you do not trust, treat upstream's `tools` and `tests` scripts as trusted-input only, and build outside this repository.
