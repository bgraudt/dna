import hashlib
import json
from pathlib import Path

from dna.encoder import encode_bytes
from dna.decoder import decode_bytes


FORMAT_VERSION = "0.1"
CODEC = "2bit-base-v1"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def encode_file(source: Path, destination: Path) -> None:
    data = source.read_bytes()
    sequence = encode_bytes(data)

    container = {
        "format": "DNA",
        "format_version": FORMAT_VERSION,
        "codec": CODEC,
        "source": {
            "filename": source.name,
            "size_bytes": len(data),
            "sha256": sha256(data),
        },
        "payload": {
            "encoding": "ATGC",
            "sequence": sequence,
        },
    }

    destination.write_text(
        json.dumps(container, indent=2),
        encoding="utf-8",
    )


def decode_file(source: Path, destination: Path) -> None:
    container = json.loads(source.read_text(encoding="utf-8"))

    if container.get("format") != "DNA":
        raise ValueError("not a dna file")

    if container.get("format_version") != FORMAT_VERSION:
        raise ValueError("unsupported format")

    if container.get("codec") != CODEC:
        raise ValueError("unsupported codec")

    sequence = container["payload"]["sequence"]
    data = decode_bytes(sequence)

    expected_hash = container["source"]["sha256"]

    if sha256(data) != expected_hash:
        raise ValueError("SHA-256 verification failed")

    expected_size = container["source"]["size_bytes"]

    if len(data) != expected_size:
        raise ValueError("decoded file size mismatch")

    destination.write_bytes(data)