# MeGaMiNeR-CpU-MiNeR v1.1 for Linux x86-64

This standalone launcher downloads the unmodified C3Pool XMRig 6.27.0-C3 engine from its official GitHub release on first use. It verifies both the archive and engine SHA-256. Subsequent starts can use the verified cached executable. Internet access is required to connect to a mining pool.

1. Extract your platform archive into its own writable directory. Open a terminal there. Install Python 3.8+, curl and CA certificates through your distribution if needed.
2. Run `./start-linux --version`. The expected first line is `XMRig 6.27.0-C3`.
3. Run the launcher without arguments once. It creates `config.json` and requests your wallet. Edit that file in a text editor. Set `pools[0].user` to your receiving XMR address, check the pool URL, and change `pass` to the worker name your pool accepts. The example uses C3Pool's plain TCP endpoint. For TLS use a pool-confirmed TLS port and set `tls` to true.
4. Run the launcher with `--dry-run` to check your configuration. Then run it without arguments to start mining. Check the selected pool, active CPU threads, temperatures and accepted shares. Press Ctrl+C to stop. XMRig may calibrate before its first connection.
5. For an upgrade, extract the new archive into a separate directory and copy your own config.json across. Keep the previous directory for rollback.

The example requests a 50% automatic CPU thread hint. It disables GPU use, huge pages and MSR writes. Use a regular user account. Existing config.json files are preserved.

**Verify your download.** Compare `sha256sum ARCHIVE` on Linux to the matching .sha256 release asset.

**Credits and fees.** Thank you to the XMRig team for the engine and the C3Pool team for the fork and official builds. MeGaMiNeR2018 provides the independent launchers. The launcher adds no fee. C3Pool's engine disables its built-in donation when the first valid pool matches its recognized C3Pool hosts. Other pools have an upstream default and minimum of 1%. See CREDITS.md, LICENSE and the [official engine release](https://github.com/C3Pool/xmrig-C3/releases/tag/v6.27.0-C3).
