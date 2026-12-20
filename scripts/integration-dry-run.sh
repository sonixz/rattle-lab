#!/usr/bin/env bash
# Integration dry-run for the studio branches. Read-only for every branch and for this worktree:
# it merges the branches, in the order of docs/integration.md, into a temporary detached worktree
# made from main, runs every check there, prints a Markdown summary, and removes the worktree.
# Nothing is committed to a branch, pushed, published or paid for.
#
# Usage: bash scripts/integration-dry-run.sh [--out FILE] [--keep] [branch ...]
#   default branches: am/rattle-lab-editorial-education am/rattle-lab-studio-design
#                     am/rattle-lab-media-engineering
#   --keep            keep the temporary worktree and its logs (path printed)
#   --frozen DIR      a folder under studio/ whose copies of editorial's files are a frozen test
#                     fixture (repeatable): its drift is reported as "frozen", not as a failure
#   GITLEAKS=path     gitleaks binary (otherwise looked up in PATH; the scan is not_run without it)
#   PRIVACY_PATTERN   extended regex for private strings (default: home paths and e-mail addresses)
# SPDX-License-Identifier: Apache-2.0
set -euo pipefail

OUT=""
KEEP=0
BRANCHES=()
FROZEN=()
while [ $# -gt 0 ]; do
  case "$1" in
    --out) OUT="$2"; shift 2 ;;
    --keep) KEEP=1; shift ;;
    --frozen) FROZEN+=("${2%/}"); shift 2 ;;
    -h | --help) sed -n "2,/^# SPDX/p" "$0"; exit 0 ;;
    *) BRANCHES+=("$1"); shift ;;
  esac
done
if [ ${#BRANCHES[@]} -eq 0 ]; then
  BRANCHES=(am/rattle-lab-editorial-education am/rattle-lab-studio-design am/rattle-lab-media-engineering)
fi

ROOT="$(git rev-parse --show-toplevel)"
BASE="$(git -C "$ROOT" rev-parse --short main)"
WT="$(mktemp -d "${TMPDIR:-/tmp}/rattle-integration.XXXXXX")"
LOGS="$WT.logs"
mkdir -p "$LOGS"
PRIVACY_PATTERN="${PRIVACY_PATTERN:-/home/[a-z]|/Users/[A-Za-z]|/mnt/[a-z]/|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.(com|org|net|io)}"

ROWS=()
FAILED=0
row() { ROWS+=("| $1 | $2 | $3 |"); [ "$2" = "failed" ] && FAILED=1; return 0; }
# run NAME LOG -- command...: records passed or failed, never stops the script.
run() {
  local name="$1" log="$2"; shift 3
  if (cd "$WT" && "$@") >"$LOGS/$log" 2>&1; then row "$name" passed "\`$log\`"; else row "$name" failed "\`$log\`"; fi
}

cleanup() {
  if [ "$KEEP" -eq 0 ]; then
    git -C "$ROOT" worktree remove --force "$WT" >/dev/null 2>&1 || true
    rm -rf "$LOGS"
  fi
}
trap cleanup EXIT

git -C "$ROOT" worktree add -q --detach "$WT" main
ln -s "$ROOT/node_modules" "$WT/node_modules"

# 1. Merge in order, as the integrator would (--no-ff), with a throwaway identity.
for b in "${BRANCHES[@]}"; do
  if ! git -C "$ROOT" rev-parse -q --verify "$b^{commit}" >/dev/null; then
    row "branch $b" not_run "not found"; continue
  fi
  head="$(git -C "$ROOT" rev-parse --short "$b")"
  counts="$(git -C "$ROOT" rev-list --left-right --count "main...$b")"
  pushed="$(git -C "$ROOT" ls-remote --heads origin "$b" 2>/dev/null | wc -l | tr -d ' ')"
  outside="$(git -C "$ROOT" diff --name-only "main...$b" | grep -vc '^studio/' || true)"
  note="head $head; behind ${counts%%[[:space:]]*}, ahead ${counts##*[[:space:]]}; pushed: $([ "$pushed" = 1 ] && echo yes || echo no); files outside studio/: $outside"
  if git -C "$WT" -c user.name=dry-run -c user.email=dry-run@localhost merge -q --no-ff --no-edit "$b" >"$LOGS/merge.log" 2>&1; then
    row "merge $b" passed "$note"
  else
    row "merge $b" failed "$note; conflicts: $(git -C "$WT" diff --name-only --diff-filter=U | tr '\n' ' ')"
    git -C "$WT" merge --abort || true
  fi
done

# 2. Root checks, as in CI.
run "root npm run check" root-check.log -- npm run check

# 3. Each area's own tests, when the area is present.
[ -d "$WT/studio/editorial/tests" ] && run "editorial tests" editorial.log -- node --test "studio/editorial/tests/*.test.mjs"
for m in "$WT"/studio/editorial/episodes/*/scenes.json; do
  [ -f "$m" ] || continue
  ep="$(basename "$(dirname "$m")")"
  run "editorial validate $ep" "validate-$ep.log" -- node studio/editorial/tools/validate-manifest.mjs "studio/editorial/episodes/$ep/scenes.json"
done
if [ -f "$WT/studio/media/package.json" ]; then
  ln -s "$ROOT/node_modules" "$WT/studio/media/node_modules"
  run "media typecheck and tests" media.log -- sh -c 'cd studio/media && npx tsc -p jsconfig.json && node --test "tests/*.test.mjs"'
fi
[ -f "$WT/studio/design/playwright.config.mjs" ] && run "design deck tests (1080p)" design.log -- npx playwright test -c studio/design/playwright.config.mjs
# Episode decks with their own test suite (the cinematic deck of episode 1, for one).
for cfg in "$WT"/studio/design/episodes/*/playwright.config.mjs; do
  [ -f "$cfg" ] || continue
  d="$(basename "$(dirname "$cfg")")"
  if [ -f "$WT/studio/design/episodes/$d/jsconfig.json" ]; then
    run "deck $d typecheck" "deck-$d-tsc.log" -- npx tsc -p "studio/design/episodes/$d/jsconfig.json"
  fi
  run "deck $d tests" "deck-$d.log" -- npx playwright test -c "studio/design/episodes/$d/playwright.config.mjs"
done

# 4. Drift: copies of editorial's files kept by another area must match the originals.
for copy in "$WT"/studio/design/episodes/*/inputs/*; do
  [ -f "$copy" ] || continue
  ep="$(basename "$(dirname "$(dirname "$copy")")")"
  f="$(basename "$copy")"
  orig="$WT/studio/editorial/episodes/$ep/$f"
  [ -f "$orig" ] || continue
  frozen=0
  for z in "${FROZEN[@]+"${FROZEN[@]}"}"; do [ "studio/design/episodes/$ep" = "$z" ] && frozen=1; done
  if cmp -s "$copy" "$orig"; then row "copy studio/design/episodes/$ep/inputs/$f" passed "same as editorial"
  elif [ "$frozen" = 1 ]; then row "copy studio/design/episodes/$ep/inputs/$f" frozen "frozen fixture (--frozen); differs from studio/editorial/episodes/$ep/$f"
  else row "copy studio/design/episodes/$ep/inputs/$f" failed "differs from studio/editorial/episodes/$ep/$f"; fi
done

# 5. What the merge would add: no media files, no secrets, no private strings.
media="$(git -C "$WT" diff --name-only "main..HEAD" | grep -ciE '\.(mp3|wav|m4a|aac|flac|mp4|webm|mov|mkv)$' || true)"
if [ "$media" = 0 ]; then row "no audio or video files added" passed "0 files"; else row "no audio or video files added" failed "$media files"; fi
GL="${GITLEAKS:-$(command -v gitleaks || true)}"
if [ -n "$GL" ]; then
  run "gitleaks on merged commits" gitleaks.log -- "$GL" git . --log-opts="main..HEAD" --no-banner --redact
else
  row "gitleaks on merged commits" not_run "gitleaks not found (set GITLEAKS)"
fi
hits="$( (git -C "$WT" diff --name-only "main..HEAD" | (cd "$WT" && xargs -r grep -lIE "$PRIVACY_PATTERN" 2>/dev/null) || true) | wc -l | tr -d ' ')"
if [ "$hits" = 0 ]; then row "privacy scan of added files" passed "0 files match"; else row "privacy scan of added files" failed "$hits files match"; fi

SUMMARY="$(
  echo "## Integration dry-run · main at $BASE · $(date -u +%Y-%m-%dT%H:%MZ)"
  echo
  echo "Branches, in merge order: ${BRANCHES[*]}. Temporary worktree, removed afterwards; nothing pushed."
  echo
  echo "| Check | Result | Notes |"
  echo "| --- | --- | --- |"
  printf '%s\n' "${ROWS[@]}"
)"
echo "$SUMMARY"
[ -n "$OUT" ] && echo "$SUMMARY" >"$OUT"
[ "$KEEP" -eq 1 ] && echo "kept: $WT and $LOGS" >&2
exit "$FAILED"
