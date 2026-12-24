"""Build the reproducible standalone Linux and Windows x64 launcher packages."""
import gzip
import hashlib
import io
import tarfile
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
dist = root / "dist"
dist.mkdir(exist_ok=True)
stem = "MeGaMiNeR-CpU-MiNeR-v1.1-linux-x86_64"
archive = dist / (stem + ".tar.gz")
inputs = ["standalone/config.example.json", "standalone/README.md", "LICENSE",
          "CREDITS.md", "standalone/start-linux", "integration.py"]
with archive.open("wb") as raw, gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as gz:
    with tarfile.open(fileobj=gz, mode="w") as out:
        for source in inputs:
            path = root / source
            data = path.read_bytes()
            info = tarfile.TarInfo(stem + "/" + path.name)
            info.size = len(data)
            info.mode = 0o755 if path.name == "start-linux" else 0o644
            out.addfile(info, io.BytesIO(data))
linux_archive = archive
windows_stem = "MeGaMiNeR-CpU-MiNeR-v1.1-windows-x64"
windows_archive = dist / (windows_stem + ".zip")
windows_inputs = ["standalone/config.example.json", "standalone/windows/README.md",
                  "LICENSE", "CREDITS.md", "standalone/windows/start-windows.cmd"]
with zipfile.ZipFile(windows_archive, "w") as out:
    for source in windows_inputs:
        path = root / source
        data = path.read_bytes()
        if path.suffix == ".cmd":
            data = data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
        entry = zipfile.ZipInfo(windows_stem + "/" + path.name)
        entry.external_attr = 0o100644 << 16
        out.writestr(entry, data, zipfile.ZIP_DEFLATED)

for package in (linux_archive, windows_archive):
    checksum = hashlib.sha256(package.read_bytes()).hexdigest()
    package.with_name(package.name + ".sha256").write_text(f"{checksum}  {package.name}\n")
