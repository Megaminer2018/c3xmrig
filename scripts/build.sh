#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")/.."
mkdir -p dist
stage=$(mktemp -d dist/stage.XXXXXXXX)
trap 'rm -rf -- "$stage"' EXIT
root=$stage/c3xmrig
mkdir -p "$root/docs" "$root/examples"
install -m 755 h-{config,run,stats}.sh "$root/"
install -m 644 h-manifest.conf integration.py LICENSE README.md CREDITS.md CHANGELOG.md "$root/"
install -m 644 docs/{BUILD_AND_VERIFY,CPU_CONFIGURATION,HIVEOS_CONFIGURATION,INSTALLATION,TROUBLESHOOTING}.md "$root/docs/"
install -m 644 docs/hiveos-custom-configuration.png "$root/docs/"
install -m 644 examples/half-threads.json "$root/examples/"
chmod 755 "$root" "$root/docs" "$root/examples"
archive=c3xmrig-6.27.0_C3.tar.gz
LC_ALL=C tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner -C "$stage" -cf - c3xmrig | gzip -n -9 > "$stage/$archive"
mv "$stage/$archive" dist/
(cd dist && sha256sum "$archive" > "$archive.sha256")
