#!/usr/bin/env bash
# Rattle Lab preflight: a read-only check of whether this host can build the
# Rattle toolchain from source. It installs nothing, downloads nothing and
# writes nothing unless --out is given.
#
# Usage: bash scripts/preflight.sh [--json] [--out FILE]
#
# Thresholds come from the upstream build instructions at the pinned revision
# (see evidence/upstream-pin.md). They are requirements reported by upstream,
# not measurements made by this lab.
#
# Copyright 2026 Rattle Lab contributors
# SPDX-License-Identifier: Apache-2.0

set -u

UPSTREAM_REPO="https://github.com/anthropics/rattle"
UPSTREAM_REV="3237c1496bb7566637d2bacf51c67d8c984d4e56"
REQ_MEM_GIB=32
REQ_CORES=12
REQ_DISK_GIB=20 # lab estimate, not an upstream figure: a shallow clone alone is about 1 GiB
REQ_BASH="4.4"
REQ_COREUTILS="8.31"

FORMAT="text"
OUT=""
while [ $# -gt 0 ]; do
  case "$1" in
    --json) FORMAT="json" ;;
    --out)
      shift
      OUT="${1:-}"
      ;;
    -h | --help)
      sed -n '2,8p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *)
      echo "preflight: unknown option: $1" >&2
      exit 2
      ;;
  esac
  shift
done

# version_ge A B: true when version A >= version B (dotted numbers).
version_ge() {
  [ "$(printf '%s\n%s\n' "$2" "$1" | sort -V | head -n1)" = "$2" ]
}

RESULTS=()
FAILS=0
WARNS=0

# record ID STATUS OBSERVED REQUIRED NOTE
record() {
  RESULTS+=("$1|$2|$3|$4|$5")
  case "$2" in
    fail) FAILS=$((FAILS + 1)) ;;
    warn) WARNS=$((WARNS + 1)) ;;
  esac
}

# --- Platform ---------------------------------------------------------------
os="$(uname -s 2>/dev/null || echo unknown)"
arch="$(uname -m 2>/dev/null || echo unknown)"
if [ "$os" = "Linux" ] && [ "$arch" = "x86_64" ]; then
  record platform pass "$os $arch" "Linux x86_64" "Upstream targets x86-64 Linux only."
else
  record platform fail "$os $arch" "Linux x86_64" "Upstream targets x86-64 Linux only."
fi

# --- CPU features (x86-64-v3 implies AVX2, BMI2, FMA) -----------------------
if [ -r /proc/cpuinfo ]; then
  flags="$(grep -m1 '^flags' /proc/cpuinfo || true)"
  missing=""
  for f in avx2 bmi2 fma; do
    case " $flags " in *" $f "*) ;; *) missing="$missing $f" ;; esac
  done
  if [ -z "$missing" ]; then
    record cpu_x86_64_v3 pass "avx2 bmi2 fma present" "x86-64-v3" "The threat model assumes an x86-64-v3 processor for running verified programs."
  else
    record cpu_x86_64_v3 warn "missing:$missing" "x86-64-v3" "The threat model assumes an x86-64-v3 processor for running verified programs."
  fi
else
  record cpu_x86_64_v3 warn "unknown" "x86-64-v3" "/proc/cpuinfo is not readable."
fi

# --- Cores ------------------------------------------------------------------
cores="$(nproc 2>/dev/null || getconf _NPROCESSORS_ONLN 2>/dev/null || echo 0)"
if [ "$cores" -ge "$REQ_CORES" ] 2>/dev/null; then
  record cpu_cores pass "$cores" ">= $REQ_CORES (upstream reference machine)" "Fewer cores still work, only slower."
else
  record cpu_cores warn "$cores" ">= $REQ_CORES (upstream reference machine)" "Fewer cores still work, only slower."
fi

# --- Memory -----------------------------------------------------------------
mem_kib="$(awk '/^MemTotal:/ {print $2}' /proc/meminfo 2>/dev/null || echo 0)"
mem_gib="$(awk -v k="${mem_kib:-0}" 'BEGIN { printf "%.1f", k / 1048576 }')"
if awk -v m="$mem_gib" -v r="$REQ_MEM_GIB" 'BEGIN { exit !(m + 0.5 >= r) }'; then
  record memory pass "${mem_gib} GiB" ">= ${REQ_MEM_GIB} GiB" "Upstream bootstrap reference: 32 GiB."
else
  record memory fail "${mem_gib} GiB" ">= ${REQ_MEM_GIB} GiB" "Below the upstream bootstrap reference; do not start a full bootstrap here."
fi

# --- Disk -------------------------------------------------------------------
disk_gib="$(df -Pk . 2>/dev/null | awk 'NR == 2 { printf "%d", $4 / 1048576 }')"
disk_gib="${disk_gib:-0}"
if [ "$disk_gib" -ge "$REQ_DISK_GIB" ]; then
  record disk_free pass "${disk_gib} GiB free here" ">= ${REQ_DISK_GIB} GiB (lab estimate)" "Lab estimate, not an upstream figure."
else
  record disk_free warn "${disk_gib} GiB free here" ">= ${REQ_DISK_GIB} GiB (lab estimate)" "Lab estimate, not an upstream figure."
fi

# --- Bash and coreutils -----------------------------------------------------
bash_ver="${BASH_VERSINFO[0]}.${BASH_VERSINFO[1]}"
if version_ge "$bash_ver" "$REQ_BASH"; then
  record bash pass "$bash_ver" ">= $REQ_BASH" "Required by bootstrap.sh."
else
  record bash fail "$bash_ver" ">= $REQ_BASH" "Required by bootstrap.sh."
fi

cu_ver="$(ls --version 2>/dev/null | head -n1 | grep -o 'coreutils) [0-9.]*' | awk '{print $2}')"
if [ -z "$cu_ver" ]; then
  record coreutils fail "not GNU coreutils" ">= $REQ_COREUTILS" "GNU command line tools are required."
elif version_ge "$cu_ver" "$REQ_COREUTILS"; then
  record coreutils pass "$cu_ver" ">= $REQ_COREUTILS" "GNU command line tools are required."
else
  record coreutils fail "$cu_ver" ">= $REQ_COREUTILS" "GNU command line tools are required."
fi

# --- Tools ------------------------------------------------------------------
tool_check() {
  # tool_check ID COMMAND REQUIRED-TEXT NOTE MISSING-STATUS
  local id="$1" cmd="$2" req="$3" note="$4" miss="$5" ver
  if command -v "$cmd" >/dev/null 2>&1; then
    ver="$("$cmd" --version 2>/dev/null | head -n1 | tr -d '|')"
    record "$id" pass "${ver:-present}" "$req" "$note"
  else
    record "$id" "$miss" "missing" "$req" "$note"
  fi
}
tool_check git git "any recent git" "Needed to fetch the pinned upstream revision." fail
tool_check rustup rustup "rustup" "Upstream builds AnTT with Cargo through rustup (toolchain nightly-2026-08-15)." fail
tool_check bazel bazel "bazel or bazelisk (upstream pins 9.3.1)" "Needed to build crates; bootstrap may fetch its own. Optional for this preflight." warn

# --- Verdict ----------------------------------------------------------------
if [ "$FAILS" -eq 0 ]; then
  verdict="ready"
  verdict_text="This host meets the reported prerequisites. A full bootstrap still takes hours: get approval before starting it."
else
  verdict="not_ready"
  verdict_text="This host does not meet the reported prerequisites. Do not start a full bootstrap here."
fi

json_escape() {
  printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g'
}

emit_json() {
  printf '{\n'
  printf '  "schema": "rattle-lab.preflight/1",\n'
  printf '  "upstream": { "repo": "%s", "revision": "%s" },\n' "$UPSTREAM_REPO" "$UPSTREAM_REV"
  printf '  "checkedAt": "%s",\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  printf '  "verdict": "%s",\n' "$verdict"
  printf '  "failures": %d,\n' "$FAILS"
  printf '  "warnings": %d,\n' "$WARNS"
  printf '  "checks": [\n'
  local n=${#RESULTS[@]} i=0 id st ob rq nt
  for row in "${RESULTS[@]}"; do
    IFS='|' read -r id st ob rq nt <<<"$row"
    i=$((i + 1))
    printf '    { "id": "%s", "status": "%s", "observed": "%s", "required": "%s", "note": "%s" }' \
      "$id" "$st" "$(json_escape "$ob")" "$(json_escape "$rq")" "$(json_escape "$nt")"
    [ "$i" -lt "$n" ] && printf ','
    printf '\n'
  done
  printf '  ]\n}\n'
}

emit_text() {
  printf 'Rattle Lab preflight (read-only)\n'
  printf 'Upstream: %s @ %s\n\n' "$UPSTREAM_REPO" "${UPSTREAM_REV:0:12}"
  local id st ob rq nt
  for row in "${RESULTS[@]}"; do
    IFS='|' read -r id st ob rq nt <<<"$row"
    printf '  [%-4s] %-14s %s  (required: %s)\n' "$st" "$id" "$ob" "$rq"
  done
  printf '\nVerdict: %s. %s\n' "$verdict" "$verdict_text"
  printf 'Failures: %d, warnings: %d\n' "$FAILS" "$WARNS"
}

if [ "$FORMAT" = "json" ]; then
  output="$(emit_json)"
else
  output="$(emit_text)"
fi

if [ -n "$OUT" ]; then
  printf '%s\n' "$output" >"$OUT"
fi
printf '%s\n' "$output"

# Exit 0 when the check itself ran; the verdict is in the output.
exit 0
