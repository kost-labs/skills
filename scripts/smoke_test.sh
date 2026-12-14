#!/usr/bin/env bash
# Install every plugin on each agent CLI found on PATH and check that each host
# gets exactly that plugin's skills. Uses throwaway home folders, so it never
# touches your real setup. Usage: scripts/smoke_test.sh [source]
#   source: a local path (default: this repo) or owner/repo[#branch] for Claude/Codex/Copilot.
# Hosts: claude, codex, copilot, gemini, npx (skills). Missing CLIs are skipped.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="${1:-$ROOT}"
MARKET=kostlabs
WORK="$(mktemp -d "${TMPDIR:-/tmp}/kostlabs-smoke.XXXXXX")"
trap 'rm -rf "$WORK"' EXIT
export DISABLE_TELEMETRY=1 DO_NOT_TRACK=1
fail=0
results=()

plugins() { python3 -c 'import json,sys;[print(p["name"]) for p in json.load(open(sys.argv[1]))["plugins"]]' "$ROOT/.claude-plugin/marketplace.json"; }
expected() { find "$ROOT/plugins/$1/skills" -mindepth 2 -maxdepth 2 -name SKILL.md | wc -l | tr -d ' '; }
record() { # host plugin want got
  local mark=ok; [ "$3" = "$4" ] || { mark=FAIL; fail=1; }
  results+=("$(printf '%-8s %-20s want %3s got %3s  %s' "$1" "$2" "$3" "$4" "$mark")")
}
fresh_home() { local h="$WORK/$1"; mkdir -p "$h/.codex"; echo "$h"; }
count_in() { find "$1" -name SKILL.md 2>/dev/null | wc -l | tr -d ' '; }

if command -v claude >/dev/null; then
  H=$(fresh_home claude)
  HOME=$H claude plugin marketplace add "$SRC" >/dev/null 2>&1 || { record claude marketplace 1 0; }
  for p in $(plugins); do
    before=$(count_in "$H/.claude/plugins")
    HOME=$H claude plugin install "$p@$MARKET" >/dev/null 2>&1
    record claude "$p" "$(expected "$p")" $(( $(count_in "$H/.claude/plugins") - before ))
  done
else results+=("claude   skipped (not installed)"); fi

if command -v codex >/dev/null; then
  H=$(fresh_home codex)
  HOME=$H CODEX_HOME=$H/.codex codex plugin marketplace add "$SRC" >/dev/null 2>&1 || { record codex marketplace 1 0; }
  for p in $(plugins); do
    HOME=$H CODEX_HOME=$H/.codex codex plugin add "$p@$MARKET" >/dev/null 2>&1
    record codex "$p" "$(expected "$p")" "$(count_in "$H/.codex/plugins/cache/$MARKET/$p")"
  done
else results+=("codex    skipped (not installed)"); fi

if command -v copilot >/dev/null; then
  H=$(fresh_home copilot)
  HOME=$H copilot plugin marketplace add "$SRC" >/dev/null 2>&1 || { record copilot marketplace 1 0; }
  for p in $(plugins); do
    out=$(HOME=$H copilot plugin install "$p@$MARKET" 2>&1)
    got=$(printf '%s' "$out" | sed -n 's/.*Installed \([0-9][0-9]*\) skill.*/\1/p' | head -1)
    record copilot "$p" "$(expected "$p")" "${got:-0}"
  done
else results+=("copilot  skipped (not installed)"); fi

if command -v gemini >/dev/null && [ -d "$SRC" ]; then
  H=$(fresh_home gemini)
  for p in $(plugins); do
    before=$(count_in "$H/.gemini/skills")
    HOME=$H gemini skills install "$SRC/plugins/$p/skills" --scope user --consent >/dev/null 2>&1
    record gemini "$p" "$(expected "$p")" $(( $(count_in "$H/.gemini/skills") - before ))
  done
else results+=("gemini   skipped (not installed, or source is not a local path)"); fi

if command -v npx >/dev/null; then
  H=$(fresh_home npx)
  total=$(find "$ROOT/plugins" -path '*/skills/*/SKILL.md' | wc -l | tr -d ' ')
  (cd "$H" && HOME=$H npx -y skills add "$SRC" --skill '*' -a codex -y >/dev/null 2>&1)
  record npx all "$total" "$(count_in "$H/.agents/skills")"
else results+=("npx      skipped (not installed)"); fi

printf '%s\n' "${results[@]}"
exit $fail
