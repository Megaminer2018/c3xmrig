# MeGaMiNeR2018 C3-XMRig v6.26.0-C7 — HiveOS

CPU mining integration for HiveOS using the official C3Pool XMRig v6.26.0-C7 upstream release.

## Features

- Linux x86-64 CPU mining
- HiveOS custom miner integration
- Configurable wallet, pool and algorithm
- Huge pages and advanced CPU configuration support
- Hashrate and accepted/rejected share reporting
- Automatic upstream binary download with SHA-256 verification
- No hardcoded wallet or mining pool
- No additional developer fee
- Unmodified upstream miner binary

## Installation

Use the attached `c3xmrig-6.26.0_C7.tar.gz` archive as the installation URL in your HiveOS custom miner configuration.

https://github.com/Megaminer2018/c3xmrig/releases/download/v6.26.0-C7/c3xmrig-6.26.0_C7.tar.gz

Custom miner name: `c3xmrig`

First launch requires Internet access to download and verify the official C3Pool executable.


Extra Config Arguments:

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

## Credits

Upstream miner: https://github.com/C3Pool/xmrig-C3

HiveOS wrapper: MeGaMiNeR2018

## Release status

Pre-release. Wrapper configuration and simulated API statistics tested. Live HiveOS mining validation pending.
