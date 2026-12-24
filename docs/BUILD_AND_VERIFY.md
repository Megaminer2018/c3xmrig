# Build and verify

Run `bash scripts/build.sh` on Linux with GNU tar and gzip. The builder packages a fixed file list with normalized ownership and timestamps. Run `python3 -m unittest discover -s tests` and `bash scripts/check-package.sh dist/c3xmrig-6.27.0_C3.tar.gz`. Verify `sha256sum -c c3xmrig-6.27.0_C3.tar.gz.sha256` from the dist directory.

The first launch retrieves the official static Linux x86-64 engine from the [C3Pool tagged release](https://github.com/C3Pool/xmrig-C3/releases/tag/v6.27.0-C3). Its archive is 3,440,383 bytes. The wrapper verifies the complete archive before reading members, then checks and identifies the executable before atomic installation. The upstream sample config stays in the archive.

| Object | SHA-256 |
| --- | --- |
| Upstream Linux static archive | `698ab865d2ae472a81c32705c4c9b64ca3e76907956cf3019adc6afcda845246` |
| Installed upstream xmrig executable | `3c622224e957297fc137b7d1cdc6ab99147021736faccee33c4005cd68514f0b` |

Run `sha256sum /hive/miners/custom/c3xmrig/xmrig` to compare the installed executable. Its version line is `XMRig 6.27.0-C3`. The upstream source revision is `19697b24c63e638f17d581d8de57332d7580981c`. Each wrapper distribution carries a separate checksum for its own archive.
