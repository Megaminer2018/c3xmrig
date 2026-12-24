import io
import json
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile
import unittest
from unittest import mock
import integration as m


class Config(unittest.TestCase):
    env = {"CUSTOM_URL": "stratum+tcp://pool.invalid:1234\nstratum+ssl://backup.invalid:3456",
           "CUSTOM_TEMPLATE": "example", "CUSTOM_PASS": "worker"}

    def settings(self, text=""):
        return m.settings(dict(self.env, CUSTOM_USER_CONFIG=text), {}, "")[0]

    def test_failover_and_tls(self):
        c = self.settings()
        self.assertEqual([p["tls"] for p in c["pools"]], [False, True])
        self.assertTrue(all((p["user"], p["pass"]) == ("example", "worker") for p in c["pools"]))
        self.assertFalse(c["opencl"] or c["cuda"] or c["randomx"]["wrmsr"])

    def test_legacy_member_syntax(self):
        c = self.settings('"cpu":{"huge-pages":true,"max-threads-hint":50},"randomx":{"1gb-pages":true,"numa":true}')
        self.assertEqual(c["cpu"]["max-threads-hint"], 50)
        self.assertTrue(c["randomx"]["1gb-pages"])
        self.assertEqual(c["http"]["host"], "127.0.0.1")
        self.assertTrue(c["http"]["restricted"] and c["http"]["access-token"])

    def test_pool_override(self):
        c = self.settings('{"pools":[{"url":"example.invalid:123","user":"manual","tls":true}]}')
        self.assertEqual(len(c["pools"]), 1)
        self.assertEqual(c["pools"][0]["user"], "manual")

    def test_invalid_input(self):
        for text in ('[]', '{"cpu":false}', '"cpu":{"max-threads-hint":true}', '"cpu":{"max-threads-hint":101}',
                     '"http":{"enabled":false}', '"background":true', '"cpu":{},"cpu":{}',
                     '"log-file":"/tmp/file"', '"pools":[{"url":"https://x:123","user":"w"}]',
                     '"pools":[{"url":"stratum+tcp://a:2","tls":true,"user":"w"}]',
                     '{"pools":[]}', '$(false)', '"randomx":{"numa":"on"}'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.settings(text)

    def test_calibration_invalidation(self):
        cfg, key = m.settings(self.env, {}, "")
        cfg["algo-perf"] = {"rx/0": 1200}
        self.assertEqual(m.settings(self.env, cfg, key)[0]["algo-perf"], cfg["algo-perf"])
        self.assertNotIn("algo-perf", m.settings(dict(self.env, CUSTOM_USER_CONFIG='"cpu":{"max-threads-hint":50}'), cfg, key)[0])

    def test_reinstall_from_flight_sheet(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "miner"
            with mock.patch.object(m, "ROOT", root), mock.patch.dict(m.os.environ, self.env):
                for _ in range(2):
                    root.mkdir()
                    m.configure()
                    cfg = json.loads((root / "config.json").read_text())
                    self.assertEqual(cfg["pools"][0]["user"], "example")
                    self.assertEqual((root / "config.json").stat().st_mode & 0o777, 0o600)
                    shutil.rmtree(root)


class Api(unittest.TestCase):
    def setUp(self):
        self.data = dict(id="session", version=m.VERSION, uptime=90, connection={"uptime":8},
                         algo="rx/0", hashrate={"total":[2500, None, None], "threads":[[2300],[200],[None]]},
                         results={"shares_good":10, "shares_total":11})

    def test_thread_units_and_counters(self):
        k, s = m.stats(self.data, "session")
        self.assertEqual((k,s["hs"],s["ar"],s["uptime"]), (2.5,[2300,200,None],[10,1],90))
        self.assertEqual(s["bus_numbers"], [None]*3)

    def test_wrong_instance_or_invalid_samples(self):
        for delta in ({"id":"other"}, {"version":"old"}, {"hashrate":{"total":[None],"threads":[]}},
                      {"results":{"shares_good":5,"shares_total":4}}, {"uptime":None}):
            with self.subTest(delta=delta), self.assertRaises(ValueError):
                m.stats(dict(self.data, **delta), "session")

    def test_empty_or_timed_out_api(self):
        cfg = {"http":{"port":18102,"access-token":"fixture"}, "api":{"id":"fixture"}}
        with tempfile.TemporaryDirectory() as d, mock.patch.object(m, "ROOT", Path(d)):
            (Path(d)/"config.json").write_text(json.dumps(cfg))
            for error in (TimeoutError(), ConnectionRefusedError()):
                with mock.patch.object(m.http.client.HTTPConnection,"request",side_effect=error), self.assertRaises(OSError):
                    m.poll()
            for raw in (b'bad', b'{}'):
                reply = mock.Mock(status=200)
                reply.read.return_value = raw
                with mock.patch.object(m.http.client.HTTPConnection,"request"), mock.patch.object(m.http.client.HTTPConnection,"getresponse",return_value=reply), self.assertRaises((KeyError, ValueError)):
                    m.poll()


class Download(unittest.TestCase):
    def test_checksum_before_extraction(self):
        with tempfile.TemporaryDirectory() as d:
            archive = Path(d)/"archive"
            archive.write_bytes(b"incorrect")
            with mock.patch.object(m.tarfile, "open") as unpack, self.assertRaises(ValueError):
                m.install(archive, Path(d)/"xmrig")
            unpack.assert_not_called()

    def test_traversal_and_symlink_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            a = Path(d)/"download.tar.gz"
            for name, kind in (("../xmrig", tarfile.REGTYPE), ("xmrig", tarfile.SYMTYPE)):
                with tarfile.open(a,"w:gz") as t:
                    t.addfile(tarfile.TarInfo("config.json"),io.BytesIO())
                    e = tarfile.TarInfo(name)
                    e.type = kind
                    t.addfile(e,io.BytesIO())
                with mock.patch.object(m,"SIZE",a.stat().st_size), mock.patch.object(m,"ARCHIVE_SHA",m.digest(a)), self.assertRaises(ValueError):
                    m.install(a,Path(d)/"xmrig")
                self.assertFalse((Path(d)/"xmrig").exists())

    def test_interrupted_download_cleanup_and_offline_cache(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(m,"ROOT",Path(d)):
            root=Path(d)
            cfg={"http":{"host":"127.0.0.1","port":0,"enabled":True,"restricted":True}}
            (root/"config.json").write_text(json.dumps(cfg))
            with mock.patch.object(subprocess,"run",side_effect=subprocess.CalledProcessError(18,"curl")), self.assertRaises(subprocess.CalledProcessError):
                m.prepare()
            self.assertEqual([p.name for p in root.iterdir()],["config.json"])
            (root/"xmrig").write_bytes(b"verified fixture")
            with mock.patch.object(m,"BINARY_SHA",m.digest(root/"xmrig")), mock.patch.object(subprocess,"run") as fetch:
                m.prepare()
                fetch.assert_not_called()
