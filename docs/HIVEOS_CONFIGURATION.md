# Configure a flight sheet

In **Flight Sheets → Edit → Custom → Setup Miner Config**, use these fields.

| Field | Example | Meaning |
| --- | --- | --- |
| Miner name | `c3xmrig` | Exact custom miner name |
| Installation URL | Paste your supplied archive URL | Must end in `c3xmrig-6.27.0_C3.tar.gz` |
| Hash algorithm | `rx/0` | RandomX, also the wrapper default |
| Wallet and worker template | `%WAL%` | HiveOS substitutes your selected XMR wallet |
| Pool URL | `auto.c3pool.org:19999` | Plain TCP endpoint in the official tagged configuration |
| Pass | `%WORKER_NAME%` | HiveOS substitutes the rig name. Default is `x` when blank |
| Extra config arguments | `{"cpu":{"max-threads-hint":50}}` | JSON settings, including a half-thread trial |

Use the pool's current connection instructions for TLS. Use `stratum+ssl://HOST:PORT` with the pool's verified TLS port. Port 19999 is documented here for plain TCP. List one endpoint per line for failover. An explicit `pools` array in Extra config replaces the list and must include the actual authorized user and endpoint for each pool. [Official tagged configuration](https://github.com/C3Pool/xmrig-C3/blob/v6.27.0-C3/src/config.json)

Extra config accepts a JSON object or comma-separated JSON members. Use double quotes. Each key can appear once per object. Merge new options into any existing CPU or RandomX object. Save and apply the sheet. To restore a default, remove that member, save and reapply. Do not share the generated config file. It contains pool credentials and the local API token.
