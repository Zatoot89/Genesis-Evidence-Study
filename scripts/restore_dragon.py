"""Restore the exact V15 dragon GLB from the repository's compressed parts."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from zlib import decompress

PARTS = Path(__file__).resolve().parents[1] / "artifacts" / "dragon"
EXPECTED_SHA256 = "09229c2977626e48c0b2ab00461505c460ad020543f55af04112f64b7c1ea087"


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Path for the reconstructed GLB")
    args = parser.parse_args()
    parts = [PARTS / f"dragon-v15.zlib.{index:02}" for index in range(1, 11)]
    model = decompress(b"".join(part.read_bytes() for part in parts))
    if sha256(model).hexdigest() != EXPECTED_SHA256:
        parser.exit(1, "Asset checksum did not match the V15 validation record.\n")
    with args.output.open("xb") as target:
        target.write(model)
    print(f"Restored {args.output} ({len(model):,} bytes, SHA-256 verified).")


if __name__ == "__main__":
    main()
