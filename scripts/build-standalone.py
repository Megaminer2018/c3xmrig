"""Build the reproducible standalone Linux x86-64 launcher package."""
import gzip
import hashlib
import io
import tarfile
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
checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
archive.with_name(archive.name + ".sha256").write_text(f"{checksum}  {archive.name}\n")
