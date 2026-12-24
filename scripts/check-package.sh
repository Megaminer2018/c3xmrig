#!/usr/bin/env bash
set -euo pipefail
archive=$(realpath "$1")
base=$(basename "$archive" .tar.gz)
name=${base%-*}
version=${base##*-}
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
python3 - "$archive" "$name" <<'PY'
import sys, tarfile
from pathlib import PurePosixPath
with tarfile.open(sys.argv[1]) as tf:
    paths = set()
    for m in tf:
        path = PurePosixPath(m.name)
        assert path.parts[0] == sys.argv[2] and ".." not in path.parts
        assert (m.isdir() or m.isfile()) and path not in paths
        paths.add(path)
PY
tar -xzf "$archive" -C "$tmp"
cd "$tmp/$name"
# shellcheck source=/dev/null
source ./h-manifest.conf
[[ $name == "$CUSTOM_NAME" && $version == "$CUSTOM_VERSION" && $CUSTOM_NAME == c3xmrig ]]
for script in h-{config,run,stats}.sh; do
    [[ -x $script ]]
    bash -n "$script"
done
[[ -f LICENSE && -f CREDITS.md && -f integration.py && ! -e xmrig && ! -e config.json ]]
# shellcheck disable=SC2089
CUSTOM_URL=pool.invalid:3333 CUSTOM_TEMPLATE=fixture CUSTOM_USER_CONFIG='{"cpu":{"max-threads-hint":50}}'
# shellcheck disable=SC2090
export CUSTOM_URL CUSTOM_TEMPLATE CUSTOM_USER_CONFIG
# shellcheck source=/dev/null
source ./h-config.sh
python3 -c 'import json; c=json.load(open("config.json")); assert c["cpu"]["max-threads-hint"]==50 and c["pools"][0]["user"]=="fixture"'
# shellcheck source=/dev/null
source ./h-stats.sh
# Set by sourced HiveOS stats callback.
# shellcheck disable=SC2154
[[ $khs == 0 && $stats == null ]]
