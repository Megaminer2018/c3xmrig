#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
# shellcheck source=h-manifest.conf
source ./h-manifest.conf
umask 077
exec 9>.run.lock
flock -n 9 || { echo 'c3xmrig is already running' >&2; exit 1; }
python3 -IB ./integration.py prepare
mkdir -p -- "$(dirname -- "$CUSTOM_LOG_BASENAME")"
exec ./xmrig "--config=$CUSTOM_CONFIG_FILENAME" "--log-file=$CUSTOM_LOG_BASENAME.log"
