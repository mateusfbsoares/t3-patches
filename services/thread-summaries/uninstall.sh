#!/usr/bin/env bash
# Stops the service and removes what it generated. Rows go back to the latest message.
set -euo pipefail
DATA=${XDG_DATA_HOME:-$HOME/.local/share}
systemctl --user disable --now t3code-thread-summaries.service || true
rm -f "${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user/t3code-thread-summaries.service"
systemctl --user daemon-reload
rm -f "$DATA/t3code-custom-ui/frontend/"{thread-summaries,thread-search,thread-search-base}.json "$DATA/t3code-custom-ui/frontend/thread-summaries.version"
rm -f "$DATA/t3code-thread-summaries/"{summaries,native-titles,schema}.json
