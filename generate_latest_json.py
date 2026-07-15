import json
import hashlib
import zlib
import sys
from pathlib import Path

VERSION = "v0.0.0"
REPO = "invertra-systems/CI-CD-Dummy_Repo"

fw = Path("firmware.bin")

data = fw.read_bytes()

size = len(data)
crc32 = f"{zlib.crc32(data) & 0xFFFFFFFF:08X}"
sha256 = hashlib.sha256(data).hexdigest()

manifest = {
    "version": VERSION,
    "firmware_url": f"https://github.com/{REPO}/releases/download/latest/firmware.bin",
    "size": size,
    "crc32": crc32,
    "checksum": sha256
}

with open("latest.json", "w") as f:
    json.dump(manifest, f, indent=2)

print("latest.json generated")
print(f"Size: {size} bytes")
print(f"CRC32: {crc32}")
print(f"SHA256: {sha256}")