"""Package the Forge 1.20.1 lowcodefml data jar (no compilation, no Gradle).

Zips forge-1.20.1/src/** plus LICENSE (as LICENSE_alexs_mobs_emc) with fixed
timestamps, so the same sources always give the same bytes. Output:
forge-1.20.1/build/emc-for-alexs-mobs-<version>+forge-1.20.1.jar

Usage: python3 tools/build_forge_jar.py
"""

import hashlib
import os
import tomllib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "forge-1.20.1" / "src"
BUILD = ROOT / "forge-1.20.1" / "build"
MOD_ID = "alexs_mobs_emc"


def collect() -> dict[str, bytes]:
    entries = {f"LICENSE_{MOD_ID}": (ROOT / "LICENSE").read_bytes()}
    for base, _dirs, files in os.walk(SRC):
        for name in files:
            full = Path(base) / name
            entries[full.relative_to(SRC).as_posix()] = full.read_bytes()
    return entries


def main() -> None:
    with open(SRC / "META-INF" / "mods.toml", "rb") as f:
        mod = tomllib.load(f)["mods"][0]
    if mod["modId"] != MOD_ID:
        raise SystemExit(f"unexpected modId {mod['modId']}")
    entries = collect()
    BUILD.mkdir(parents=True, exist_ok=True)
    out = BUILD / f"emc-for-alexs-mobs-{mod['version']}+forge-1.20.1.jar"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as jar:
        for name in sorted(entries):
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            jar.writestr(info, entries[name], compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(out) as jar:
        if jar.testzip() is not None or sorted(jar.namelist()) != sorted(entries):
            raise SystemExit("jar entry or CRC mismatch")
    data = out.read_bytes()
    print(f"{out.relative_to(ROOT)}: {len(data)} bytes, SHA-256 {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
