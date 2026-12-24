#!/usr/bin/env bash
# Installs and starts the log receiver and the watcher. Run again after moving the checkout.
set -euo pipefail
ROOT=$(dirname "$(readlink -f "$0")")
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
dirs=$(for tool in claude node git python3 systemctl notify-send; do
  if path=$(command -v "$tool"); then dirname "$path"; fi
done | awk '!seen[$0]++' | paste -sd: -)
mkdir -p "$UNITS"
{
  cat "$ROOT/t3code-patch-log.service"
  printf 'ExecStart="%s/patch-log"\n\n[Install]\nWantedBy=default.target\n' "$ROOT"
} >"$UNITS/t3code-patch-log.service"
{
  cat "$ROOT/t3code-patch-watch.service"
  printf 'Environment="PATH=%s:/usr/local/bin:/usr/bin:/bin"\nExecStart="%s/patch-watch"\n' "$dirs" "$ROOT"
} >"$UNITS/t3code-patch-watch.service"
cp "$ROOT/t3code-patch-watch.timer" "$UNITS/"
# Hold the agent's fixes back until they are approved.
hooks=$(git -C "$ROOT" rev-parse --path-format=absolute --git-path hooks)
mkdir -p "$hooks"
for hook in commit-msg pre-push; do
  if [[ -e $hooks/$hook && ! -L $hooks/$hook ]]; then echo "$hooks/$hook already exists; merge it by hand"; exit 1; fi
  ln -sfn "$ROOT/hooks/$hook" "$hooks/$hook"
done
systemctl --user daemon-reload
systemctl --user enable t3code-patch-log.service t3code-patch-watch.timer
systemctl --user restart t3code-patch-log.service t3code-patch-watch.timer
echo "Running. What it has seen: $ROOT/patch-watch status"
