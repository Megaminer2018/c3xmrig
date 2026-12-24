# Configure a flight sheet

In your flight sheet, open **Edit → Custom → Setup Miner Config** for the CPU miner.

![HiveOS Custom configuration for c3xmrig showing the wallet template, C3Pool endpoint, worker password and Extra config arguments field](hiveos-custom-configuration.png)

Paste this full address into **Installation URL**. The screenshot shows only the beginning of the address.

```text
https://github.com/Megaminer2018/c3xmrig/releases/download/v1.1/c3xmrig-6.27.0_C3.tar.gz
```

| Field | Example | Meaning |
| --- | --- | --- |
| Miner name | `c3xmrig` | Exact custom miner name |
| Installation URL | Use the full URL above | Must end in `c3xmrig-6.27.0_C3.tar.gz` |
| Hash algorithm | Leave unselected (`---`) | The wrapper uses `rx/0` (RandomX) |
| Wallet and worker template | `%WAL%` | HiveOS substitutes your selected XMR wallet |
| Pool URL | `auto.c3pool.org:19999` | Plain TCP endpoint in the official tagged configuration |
| Pass | `%WORKER_NAME%` | HiveOS substitutes the rig name. Default is `x` when blank |
| Extra config arguments | Optional CPU and RandomX settings | Paste the suggested profile below, or leave blank for the wrapper defaults |

Use the pool's current connection instructions for TLS. Use `stratum+ssl://HOST:PORT` with the pool's verified TLS port. Port 19999 is documented here for plain TCP. List one endpoint per line for failover. An explicit `pools` array in Extra config replaces the list and must include the actual authorized user and endpoint for each pool. [Official tagged configuration](https://github.com/C3Pool/xmrig-C3/blob/v6.27.0-C3/src/config.json)

Extra config accepts a JSON object or comma-separated JSON members. Use double quotes. Each key can appear once per object. Merge new options into any existing CPU or RandomX object. Save and apply the sheet. To restore a default, remove that member, save and reapply. Do not share the generated config file. It contains pool credentials and the local API token.

## Suggested extra configuration

This optional profile enables huge pages, including 1 GiB RandomX pages, and lets XMRig read and write CPU model-specific registers (MSRs). Large pages require support from the CPU and operating system. MSR writes can affect other workloads on the rig. Use this profile on a rig where you have permission to change those settings.

1. Copy the entire block below into **Extra config arguments**. HiveOS accepts these JSON members without outer braces through the c3xmrig wrapper. If the field already contains a `cpu` or `randomx` section, replace it or merge the settings so each section appears once.
2. Click **Apply Changes**, save the flight sheet and apply it to your worker.
3. Open the CPU miner log. Check the pool, active CPU thread count, huge-page allocation and MSR messages. Confirm that accepted shares increase. A saved setting is a request to the engine; the log shows what the rig applied.

```text
"autosave": true,
"cpu": {
    "enabled": true,
    "huge-pages": true,
    "huge-pages-jit": true,
    "yield": true,
    "asm": true
},
"randomx": {
    "init": -1,
    "init-avx2": -1,
    "mode": "auto",
    "1gb-pages": true,
    "rdmsr": true,
    "wrmsr": true,
    "cache_qos": false,
    "numa": true,
    "scratchpad_prefetch_mode": 1
}
```

For the optional 50% CPU thread hint, add `"max-threads-hint": 50,` on a new line immediately after `"enabled": true,` in the existing `cpu` section. To return to wrapper defaults, clear **Extra config arguments**, save and reapply the flight sheet. [CPU configuration guide](CPU_CONFIGURATION.md)
