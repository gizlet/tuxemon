"""Collect the source distributions matching the locked PyPI versions."""

import hashlib
import json
import re
import shutil
import sys
import tarfile
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

requirements, output = map(Path, sys.argv[1:])
with TemporaryDirectory() as temporary, tarfile.open(output, "w") as archive:
    for requirement in requirements.read_text().splitlines():
        package, version = re.match(r"([\w-]+)==([\w.]+)", requirement).groups()
        print(f"Fetching {package} {version} source", flush=True)
        with urlopen(f"https://pypi.org/pypi/{package}/{version}/json", timeout=40) as response:
            info = json.load(response)
        source = next(item for item in info["urls"] if item["packagetype"] == "sdist")
        path = Path(temporary) / source["filename"]
        with urlopen(source["url"], timeout=90) as response, path.open("wb") as stream:
            shutil.copyfileobj(response, stream)
        with path.open("rb") as stream:
            actual = hashlib.file_digest(stream, "sha256").hexdigest()
        if actual != source["digests"]["sha256"]:
            raise SystemExit(f"Checksum mismatch for {path.name}")
        archive.add(path, arcname=path.name)
        path.unlink()
