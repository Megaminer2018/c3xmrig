# Troubleshooting

- **Download fails.** Check time, DNS, HTTPS and free space. Open the exact tagged GitHub release in a browser. Retry after connectivity recovers. A modified download fails its checksum.
- **Config fails.** Check JSON quoting, spelling and value types. Replace the extra config temporarily with the half-thread example. Check that HiveOS expanded the wallet and worker fields.
- **No pool connection.** Check the host, port, wallet and TCP/TLS setting against your pool instructions. First-start CPU calibration can delay connection.
- **Stats blank.** Wait for a full short hashrate sample. Check the miner log and confirm the loopback API port is free. Authentication failure, missing fields or a different miner instance suppress stats.
- **Thread count unexpected.** Inspect the active algorithm and CPU profile. The thread hint applies to generated profiles and does not cap initialization threads.
- **Huge pages or MSR unavailable.** Check firmware, permissions and existing reservations with the host administrator. Use ordinary pages and disabled MSR writes when appropriate.
- **Upgrade repeats calibration.** A full reinstall replaces local files. Keep the intended settings in the flight sheet.
