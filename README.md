# MeGaMiNeR-CpU-MiNeR

MeGaMiNeR-CpU-MiNeR is an independent HiveOS integration for the C3Pool fork of XMRig. Run the official C3Pool XMRig CPU miner alongside your GPU miner. Choose your own wallet and pool in a HiveOS flight sheet, set how much CPU capacity to use and see your thread hashrates and accepted shares in HiveOS.

| Component | Version or requirement |
| --- | --- |
| HiveOS integration | v1.1 |
| C3Pool XMRig | 6.27.0-C3, official static Linux x86-64 build |
| Custom miner archive | `c3xmrig-6.27.0_C3.tar.gz` |
| Runtime tools | Bash, Python 3.8+, curl with HTTPS and CA certificates, flock |
| Local statistics | Restricted, authenticated HTTP on loopback port 18067 |
| Added wrapper fee | 0% |

For a standalone Linux x86-64 system, extract the launcher package into a writable folder and run `./start-linux --version`. On first use it downloads the official engine and verifies its checksum. [Linux download](https://github.com/Megaminer2018/c3xmrig/releases/download/v1.1/MeGaMiNeR-CpU-MiNeR-v1.1-linux-x86_64.tar.gz) · [SHA-256](https://github.com/Megaminer2018/c3xmrig/releases/download/v1.1/MeGaMiNeR-CpU-MiNeR-v1.1-linux-x86_64.tar.gz.sha256) · [Linux setup guide](standalone/README.md)

**Windows x64 launcher.** Microsoft Defender quarantined the official engine during the Windows 11 check with detection `Trojan:Win64/HashvaultMiner.A`. Engine startup and live mining on Windows remain unverified. [Windows ZIP](https://github.com/Megaminer2018/c3xmrig/releases/download/v1.1/MeGaMiNeR-CpU-MiNeR-v1.1-windows-x64.zip) · [SHA-256](https://github.com/Megaminer2018/c3xmrig/releases/download/v1.1/MeGaMiNeR-CpU-MiNeR-v1.1-windows-x64.zip.sha256) · [Windows guide](standalone/windows/README.md)

**Quick start.** Select your XMR wallet, choose **Custom** in your flight sheet, and enter `c3xmrig` as the miner name. Paste the HiveOS package URL below in **Installation URL**. Set wallet template to `%WAL%`, pool to `auto.c3pool.org:19999`, and password to `%WORKER_NAME%` if you use your worker name as the pool password. Save and apply to your test worker. The first start downloads and checks the engine. [Installation and rollback](docs/INSTALLATION.md) · [HiveOS screenshot and suggested extra config](docs/HIVEOS_CONFIGURATION.md)

**HiveOS installation URL**

```text
https://github.com/Megaminer2018/c3xmrig/releases/download/v1.1/c3xmrig-6.27.0_C3.tar.gz
```

[Download SHA-256 checksum](https://github.com/Megaminer2018/c3xmrig/releases/download/v1.1/c3xmrig-6.27.0_C3.tar.gz.sha256)

For a half-thread trial, enter `{"cpu":{"max-threads-hint":50}}` in **Extra config arguments**. On an existing sheet add the member inside its existing CPU object. Look for the selected CPU mining profile and thread count in the miner log. [CPU options](docs/CPU_CONFIGURATION.md)

**Statistics.** The wrapper reads fresh data from the running instance. Total hashrate uses kH/s and individual CPU threads use H/s. Accepted and rejected shares come from the miner's response counters. Startup and missing API data can temporarily leave the statistics blank.

**Fees.** The wrapper adds no donation or payout destination. In this fork, selecting its recognized C3Pool host as the first valid pool disables the engine's built-in donation. For other pools the upstream default and minimum are 1%. Your pool can have its own fees. [C3Pool donation logic](https://github.com/C3Pool/xmrig-C3/blob/v6.27.0-C3/src/base/net/stratum/Pools.cpp)

## Credits

Thank you to the **XMRig developers and contributors** for the mining engine and the **C3Pool developers and contributors** for the fork and official build. **MeGaMiNeR2018** maintains the independent HiveOS integration. [XMRig](https://github.com/xmrig/xmrig) · [C3Pool release](https://github.com/C3Pool/xmrig-C3/releases/tag/v6.27.0-C3) · [Credits and attribution](CREDITS.md)

[Build and checksums](docs/BUILD_AND_VERIFY.md) · [Troubleshooting](docs/TROUBLESHOOTING.md) · [Release notes](CHANGELOG.md) · [Public release downloads](https://github.com/Megaminer2018/c3xmrig/releases)
