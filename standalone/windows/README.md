# MeGaMiNeR-CpU-MiNeR v1.1 for Windows x64

The ZIP contains a command-line launcher and a sample CPU mining configuration. On first use the launcher downloads C3Pool XMRig 6.27.0-C3 from the official release, checks the ZIP and executable SHA-256 values, and extracts only `xmrig.exe`. Future launches recheck the cached executable. [Official engine release](https://github.com/C3Pool/xmrig-C3/releases/tag/v6.27.0-C3)

**Windows validation.** During the Windows 11 check, Microsoft Defender detected the upstream executable as `Trojan:Win64/HashvaultMiner.A` and quarantined it. The download matched the official release. Windows engine startup and live mining remain unverified. If your system quarantines it, stop there.

## Install and configure

1. Download the Windows x64 ZIP and its matching `.sha256` file. In PowerShell, run `Get-FileHash -Algorithm SHA256 .\MeGaMiNeR-CpU-MiNeR-v1.1-windows-x64.zip` and compare the hash with the checksum file.
2. Extract the ZIP into a writable folder. Open Command Prompt in the extracted folder. Use a regular user account with Windows PowerShell, curl.exe and tar.exe available.
3. Run `start-windows.cmd`. On first launch it creates `config.json` and asks for a wallet. Open that file in a text editor. Replace `REPLACE_WITH_YOUR_XMR_ADDRESS` in the pool's `user` field with your receiving address. Check the pool address and set `pass` to the worker name your pool expects.
4. To check the engine version, run `start-windows.cmd --version`. To validate the configuration, run `start-windows.cmd --dry-run`. If both succeed, run `start-windows.cmd` to mine. Check the active threads, temperatures and accepted shares. Ctrl+C stops the miner.

The example uses a 50% CPU thread hint, disables GPU mining and disables MSR writes. It uses the C3Pool TCP endpoint. For TLS, select a port confirmed by your pool and enable TLS in the pool entry. Back up your own config.json before upgrading.

Thank you to the XMRig developers for the mining engine and C3Pool for the official fork. MeGaMiNeR2018 maintains this independent launcher. It adds no fee. See CREDITS.md and LICENSE. [Upstream donation behavior](https://github.com/C3Pool/xmrig-C3/blob/v6.27.0-C3/src/base/net/stratum/Pools.cpp)
