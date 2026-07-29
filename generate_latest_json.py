import json
import hashlib
import zlib
import sys
from pathlib import Path

VERSION = "v0.0.2"
REPO = "invertra-systems/CI-CD-dummy-repo"

fw = Path("firmware.bin")

data = fw.read_bytes()

size = len(data)
crc32 = zlib.crc32(data) & 0xFFFFFFFF
sha256 = hashlib.sha256(data).hexdigest()

manifest = {
    "version": VERSION,
    "firmware_url": f"https://github.com/{REPO}/releases/latest/download/firmware.bin",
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