"""Fetch the exact Maven Central binaries used by the compiled test suite."""
import hashlib
import sys
from pathlib import Path
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor

root = Path(sys.argv[1])
lib = root / "lib"
lib.mkdir(exist_ok=True)


def fetch(line):
    digest, path = line.split()
    with urlopen("https://repo.maven.apache.org/maven2/" + path, timeout=90) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(path)
    (lib / Path(path).name).write_bytes(data)


with ThreadPoolExecutor(4) as pool:
    list(pool.map(fetch, (root / "libraries.lock").read_text().splitlines()))
