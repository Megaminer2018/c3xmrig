# Install, upgrade or roll back

1. Download the [MeGaMiNeR-CpU-MiNeR HiveOS archive](https://github.com/Megaminer2018/c3xmrig/releases/download/v1.1/c3xmrig-6.27.0_C3.tar.gz) and its [SHA-256 checksum](https://github.com/Megaminer2018/c3xmrig/releases/download/v1.1/c3xmrig-6.27.0_C3.tar.gz.sha256). In a terminal in the download folder run `sha256sum -c c3xmrig-6.27.0_C3.tar.gz.sha256`. Continue when it prints **OK**.
2. In HiveOS, open your farm and **Flight Sheets**. Duplicate the working sheet if upgrading so you can switch back.
3. In the CPU miner entry select **Custom → Setup Miner Config**. Paste the complete archive URL, including the filename, into **Installation URL**. Use the [flight sheet screenshot and copyable settings](HIVEOS_CONFIGURATION.md) to fill in the fields. Keep any separate GPU miner entry as configured.
4. Save the flight sheet and apply it to your chosen worker. Changes to the flight sheet may restart other miners according to HiveOS behavior. Select an approved test window.
5. Open the CPU miner console. On a fresh installation GitHub must be reachable over HTTPS. Each launch verifies the cached executable. The first start may spend time calibrating algorithms before connecting.
6. Check the selected pool and CPU thread count, wait for an accepted share and confirm hashrate and share counters in HiveOS. Review CPU temperature and power during the test.

For a clean stop or restart use the worker's CPU miner controls. Check the selected miner before acting on a rig with more than one miner. A forced HiveOS reinstall can delete the entire custom-miner directory. Save settings in your flight sheet. After reinstall HiveOS regenerates the configuration, the wrapper downloads the engine again, and upstream calibration may repeat. Manual edits and local calibration are disposable.

To roll back, reapply your saved sheet with the previous archive URL and check that the console reports the previous engine version. [Previous stable wrapper archive](https://github.com/Megaminer2018/c3xmrig/releases/download/v1.0/c3xmrig-6.26.0_C7.tar.gz)
