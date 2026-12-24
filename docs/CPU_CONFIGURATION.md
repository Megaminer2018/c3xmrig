# Choose how much CPU to use

Open the CPU miner's **Extra config arguments** field in the flight sheet. Set `"max-threads-hint":50` inside `"cpu"`. This asks XMRig's automatic profile generator to use approximately half the logical CPU threads. It is a percentage hint, not an OS-wide CPU quota. Cache capacity, algorithm and topology affect the result. Verify the mining thread count in the CPU profile log entry. The upstream default hint is 100. Remove the setting and reapply to restore it. [Copyable example](../examples/half-threads.json)

| JSON member | Purpose and examples |
| --- | --- |
| `cpu.yield` | `true` lets other applications share CPU time |
| `cpu.huge-pages` | `true` requests large memory pages. The wrapper defaults to false. A privileged miner may reserve system pages |
| `cpu.huge-pages-jit` | `true` requests large pages for generated code |
| `randomx.1gb-pages` | `true` requests 1 GiB pages for the RandomX dataset. Requires hardware and OS support |
| `randomx.numa` | `true` enables NUMA-aware dataset placement. Multiple nodes can increase RAM use |
| `randomx.init` | `-1` selects the initialization thread count automatically. Set a smaller positive count to limit dataset initialization separately |
| `randomx.mode` | `"auto"`, `"fast"` or `"light"` selects the upstream dataset mode |
| `randomx.rdmsr` and `randomx.wrmsr` | Both default to false in this wrapper. Enabling writes asks the engine to change processor registers and can affect other workloads. Use only with explicit host-owner approval |
| `autosave` | `true` by default. The fork can save its algorithm calibration locally |

Monitor CPU package temperature, cooling, power and accepted shares before increasing load. A lower hint can improve coexistence with other workloads. No specific hashrate or power reduction is guaranteed. GPU mining backends stay disabled.
