"""HiveOS integration for the official C3Pool static Linux executable."""
import hashlib
import http.client
import json
import math
import os
from pathlib import Path
import re
import secrets
import shutil
import socket
import subprocess
import sys
import tarfile
import tempfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
VERSION = "6.27.0-C3"
URL = ("https://github.com/C3Pool/xmrig-C3/releases/download/v6.27.0-C3/"
       "xmrig-v6.27.0-C3-linux-Static.tar.gz")
ARCHIVE_SHA = "698ab865d2ae472a81c32705c4c9b64ca3e76907956cf3019adc6afcda845246"
BINARY_SHA = "3c622224e957297fc137b7d1cdc6ab99147021736faccee33c4005cd68514f0b"
SIZE = 3440383


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON member")
        result[key] = value
    return result


def parse_extra(text):
    text = text.strip()
    if not text:
        return {}
    if not text.startswith("{"):
        text = "{" + text + "}"
    return json.loads(text, object_pairs_hook=unique, parse_constant=bad_number)


def bad_number(_):
    raise ValueError("invalid JSON number")


def validate(options, schema, group):
    require(isinstance(options, dict), group + " must be a JSON object")
    for key, val in options.items():
        require(key in schema, "unsupported option in " + group)
        require(type(val) in schema[key], "incorrect JSON type for " + group + "." + key)


def clean_string(s):
    return isinstance(s, str) and s.strip() and all(ord(c) >= 32 for c in s)


def pool(entry):
    validate(entry, {"url": (str,), "user": (str,), "pass": (str,), "algo": (str, type(None)),
                     "keepalive": (bool, int), "tls": (bool,), "rig-id": (str, type(None)),
                     "enabled": (bool,), "tls-fingerprint": (str, type(None)), "nicehash": (bool,),
                     "coin": (str, type(None))}, "pool")
    require(clean_string(entry.get("url")) and clean_string(entry.get("user")), "pool and wallet required")
    require(not re.search(r"%[A-Z_]+%", entry["user"] + entry.get("pass", "")), "unexpanded flight sheet placeholder")
    url = entry["url"].strip()
    address = urlsplit(url if "://" in url else "//" + url)
    require(address.scheme in ("", "stratum+tcp", "stratum+ssl") and address.hostname and
            address.port and not (address.username or address.password or address.path or
                                  address.query or address.fragment or any(c.isspace() for c in url)),
            "expected pool host:port or a supported stratum URL")
    if address.scheme:
        tls = address.scheme == "stratum+ssl"
        require(entry.get("tls", tls) == tls, "conflicting TLS settings")
        entry["tls"] = tls
    entry["url"] = address.netloc
    return entry


BOOL = (bool,)
INT = (int,)
CPU = dict.fromkeys(("enabled", "huge-pages-jit", "yield"), BOOL)
CPU.update({"max-threads-hint": INT, "priority": (int, type(None)), "huge-pages": (bool, int),
            "asm": (bool, str), "memory-pool": (bool, int), "hw-aes": (bool, type(None))})
RX = dict.fromkeys(("1gb-pages", "rdmsr", "cache_qos", "numa"), BOOL)
RX.update({"init": INT, "init-avx2": INT, "mode": (str,), "wrmsr": (bool, int),
           "scratchpad_prefetch_mode": INT})
EXTRA = {"cpu": (dict,), "randomx": (dict,), "autosave": BOOL, "pools": (list,),
         "algo-perf": (dict,), "rebench-algo": BOOL, "bench-algo-time": INT,
         "retries": INT, "retry-pause": INT, "print-time": INT, "colors": BOOL,
         "donate-level": INT}


def settings(env, old, old_key):
    extra = parse_extra(env.get("CUSTOM_USER_CONFIG", ""))
    validate(extra, EXTRA, "extra config")
    cpu = {"enabled": True, "huge-pages": False, **extra.pop("cpu", {})}
    rx = {"rdmsr": False, "wrmsr": False, "cache_qos": False, **extra.pop("randomx", {})}
    validate(cpu, CPU, "cpu")
    validate(rx, RX, "randomx")
    require(cpu["enabled"] and 1 <= cpu.get("max-threads-hint", 100) <= 100, "enable CPU and use a 1–100 thread hint")
    require(rx.get("mode", "auto") in ("auto", "fast", "light"), "invalid RandomX mode")
    require(1 <= extra.get("donate-level", 1) <= 99, "invalid donate-level")
    pools = extra.pop("pools", None)
    if pools is None:
        pools = [dict(url=url, user=env.get("CUSTOM_TEMPLATE", ""), algo=env.get("CUSTOM_ALGO") or "rx/0",
                      **{"pass": env.get("CUSTOM_PASS") or "x"}, keepalive=True)
                 for url in env.get("CUSTOM_URL", "").splitlines() if url.strip()]
    require(pools and len(pools) <= 32, "one to 32 pools required")
    pools = [pool(p) for p in pools]
    require(any(p.get("enabled", True) for p in pools), "enable at least one pool")
    port = int(env.get("CUSTOM_API_PORT") or 18067)
    require(1024 <= port <= 65535, "invalid local API port")
    identity = old.get("api", {}).get("id") or secrets.token_hex(8)
    token = old.get("http", {}).get("access-token") or secrets.token_hex(24)
    key = hashlib.sha256(json.dumps([cpu, rx], sort_keys=True).encode()).hexdigest()
    if extra.get("autosave", True) and key == old_key and old.get("algo-perf"):
        extra.setdefault("algo-perf", old["algo-perf"])
    if "algo-perf" in extra:
        require(all(type(n) in (float, int) and math.isfinite(n) and n >= 0
                    for n in extra["algo-perf"].values()), "invalid algorithm calibration")
    config = dict(autosave=True, background=False, opencl=False, cuda=False, syslog=False,
                  cpu=cpu, randomx=rx, pools=pools, api={"id": identity},
                  http={"host": "127.0.0.1", "port": port, "enabled": True,
                        "restricted": True, "access-token": token})
    config.update(extra)
    return config, key


def atomic(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        name = Path(f.name)
        try:
            f.write(data.encode())
            f.flush()
            os.replace(name, path)
        finally:
            name.unlink(missing_ok=True)


def configure():
    cfg = ROOT / "config.json"
    key_file = ROOT / ".calibration-key"
    old = json.loads(cfg.read_text()) if cfg.exists() else {}
    config, key = settings(os.environ, old, key_file.read_text() if key_file.exists() else "")
    atomic(cfg, json.dumps(config, indent=2, allow_nan=False) + "\n")
    atomic(key_file, key)


def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(262144), b""):
            sha.update(chunk)
    return sha.hexdigest()


def install(archive, target):
    require(archive.stat().st_size == SIZE and digest(archive) == ARCHIVE_SHA, "upstream archive checksum mismatch")
    with tarfile.open(archive, "r:gz") as tar:
        members = tar.getmembers()
        require(sorted(m.name for m in members) == ["config.json", "xmrig"] and
                all(m.isfile() for m in members), "unexpected upstream archive contents")
        out = archive.parent / "verified-engine"
        with out.open("xb") as f, tar.extractfile("xmrig") as src:
            shutil.copyfileobj(src, f)
    require(digest(out) == BINARY_SHA, "engine checksum mismatch")
    out.chmod(0o755)
    version = subprocess.check_output([out, "--version"], timeout=10).decode().splitlines()
    require(version and version[0].strip() == "XMRig " + VERSION, "unexpected engine version")
    os.replace(out, target)


def prepare():
    cfg = json.loads((ROOT / "config.json").read_text())
    local = cfg["http"]
    require(local["host"] == "127.0.0.1" and local["restricted"] and local["enabled"], "regenerate flight sheet config")
    with socket.socket() as listener:
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(("127.0.0.1", local["port"]))
    target = ROOT / "xmrig"
    if target.is_file() and not target.is_symlink() and digest(target) == BINARY_SHA:
        return
    with tempfile.TemporaryDirectory(dir=ROOT, prefix=".fetch-") as temp:
        archive = Path(temp) / "upstream.tar.gz"
        subprocess.run(["curl", "-q", "--fail", "--silent", "--show-error", "--location",
                        "--proto", "=https", "--proto-redir", "=https", "--max-time", "120",
                        "--max-filesize", str(SIZE), "--retry", "2", "--output", archive, URL], check=True)
        install(archive, target)


def rate(arr):
    require(isinstance(arr, list) and arr, "missing rate samples")
    v = arr[0]
    require(v is None or (type(v) in (float, int) and math.isfinite(v) and v >= 0), "invalid rate")
    return v


def stats(data, identity):
    require(data["id"] == identity and data["version"] == VERSION, "different API instance")
    uptime = data["uptime"]
    good, total = (data["results"][key] for key in ("shares_good", "shares_total"))
    require(all(type(n) is int for n in (uptime, good, total)) and uptime >= 0 and 0 <= good <= total, "invalid counters")
    h = data["hashrate"]
    total_rate = rate(h["total"])
    require(total_rate is not None and isinstance(h["threads"], list), "starting")
    hs = [rate(t) for t in h["threads"]]
    obj = dict(hs=hs, hs_units="hs", uptime=uptime, ver=VERSION, algo=data["algo"],
               ar=[good, total-good], bus_numbers=[None] * len(hs))
    return total_rate / 1000, obj


def poll():
    cfg = json.loads((ROOT / "config.json").read_text())
    conn = http.client.HTTPConnection("127.0.0.1", cfg["http"]["port"], timeout=2)
    try:
        conn.request("GET", "/1/summary", headers={"Authorization": "Bearer " + cfg["http"]["access-token"]})
        reply = conn.getresponse()
        require(reply.status == 200, "API unavailable")
        raw = reply.read(2097153)
        require(len(raw) <= 2097152, "API response too large")
        khs, obj = stats(json.loads(raw), cfg["api"]["id"])
        print(khs, json.dumps(obj, separators=(",", ":"), allow_nan=False), sep="\t")
    finally:
        conn.close()


if __name__ == "__main__":
    try:
        {"config": configure, "prepare": prepare, "stats": poll}[sys.argv[1]]()
    except (ValueError, TypeError, KeyError, AttributeError, OSError, http.client.HTTPException,
            subprocess.SubprocessError, tarfile.TarError) as exc:
        if sys.argv[1] != "stats":
            print("c3xmrig:", exc, file=sys.stderr)
        sys.exit(1)
