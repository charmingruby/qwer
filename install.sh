#!/bin/sh
set -eu

if [ "$#" -eq 0 ]; then
    set -- codex opencode
fi

exec npx skills add charmingruby/qwer --skill '*' --agent "$@" --global --yes
