#!/usr/bin/env bash
set -euo pipefail
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
systemctl --user disable --now t3code-patch-log.service t3code-patch-watch.timer || true
rm -f "$UNITS"/t3code-patch-log.service "$UNITS"/t3code-patch-watch.{service,timer}
systemctl --user daemon-reload
ROOT=$(dirname "$(readlink -f "$0")")
hooks=$(git -C "$ROOT" rev-parse --path-format=absolute --git-path hooks)
for hook in commit-msg pre-push; do
  if [[ $(readlink "$hooks/$hook") == "$ROOT/hooks/$hook" ]]; then rm "$hooks/$hook"; fi
done
