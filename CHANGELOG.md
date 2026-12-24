# Release notes

## MeGaMiNeR-CpU-MiNeR v1.1

HiveOS integration for C3Pool XMRig 6.27.0-C3. Existing flight sheets continue to use the custom miner name `c3xmrig`.

- Fetches the pinned official static Linux x86-64 engine and verifies archive and executable hashes.
- Supports multiple flight sheet pool lines, explicit TLS endpoints, CPU thread hints and opt-in RandomX settings.
- Reports process uptime and CPU thread samples from the authenticated loopback API. Uses accepted and total shares to calculate rejections.
- Uses foreground process handling and verified offline cache reuse.
- Preserves flight sheet settings across a fresh install. Local benchmark data can require regeneration.

Thank you to the XMRig team for the engine and to the C3Pool team for the fork and official release. MeGaMiNeR2018 provides the independent HiveOS wrapper and documentation. [Credits](CREDITS.md)

## v1.0

Previous HiveOS wrapper for C3Pool XMRig 6.26.0-C7. [Release](https://github.com/Megaminer2018/c3xmrig/releases/tag/v1.0)
