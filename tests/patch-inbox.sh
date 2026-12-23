#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
state=$(mktemp -d)
trap 'rm -rf "$state"' EXIT
export T3_CLI=$state/t3
echo project=test >"$state/autofix"
echo '{"a":{"changed":["one"]},"b":{"changed":["two"]}}' >"$state/upstream.json"
inbox() { bin/patch-inbox "$state" "$@"; }
inbox a:1 official-changed A first
inbox b:2 official-changed B second
[[ ! -e $state/events.jsonl ]]
if inbox 2>/dev/null; then exit 1; fi
cat >"$T3_CLI" <<'CLI'
#!/usr/bin/env bash
[[ $1 == thread && $2 == start && $3 == test ]] || exit 1
cat >>"$T3_CLI.calls"
CLI
chmod +x "$T3_CLI"
inbox
inbox a:1 official-changed A first
inbox
grep -q 'first.*second' "$T3_CLI.calls"
[[ $(grep -c 'Automatic T3' "$T3_CLI.calls") == 1 ]]
inbox held update-held Held blocked
echo '{"state":"ready"}' >"$state/update-status.json"
inbox
inbox pr pr-merged Merged accepted
inbox
inbox pr pr-merged Merged accepted
inbox
[[ $(grep -c 'Automatic T3' "$T3_CLI.calls") == 2 ]]
! grep -q '"blocked"' "$T3_CLI.calls" || exit 1
[[ $(grep -c pr-merged "$state/events.jsonl") == 1 ]]
