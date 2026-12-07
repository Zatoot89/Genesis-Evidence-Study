"""Generate and publish a Leonardo tree in the EduGenesis Grade 5 science lesson."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import tempfile


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def run(leo, edu, out):
    out.mkdir(parents=True, exist_ok=False)
    logs = out / "evidence"
    logs.mkdir()
    leonardo = leo / "genesis_v3.py"
    publisher = edu / "agent/edugenesis.py"

    def cli(name, script, *args, reject=False):
        cmd = [sys.executable, str(script), *map(str, args)]
        proc = subprocess.run(cmd, cwd=script.parent, text=True, capture_output=True)
        record = {"argv": cmd, "exit": proc.returncode, "stderr": proc.stderr,
                  "stdout": proc.stdout}
        save(logs / (name + ".json"), record)
        if proc.returncode != (1 if reject else 0):
            raise RuntimeError(f"{name} returned {proc.returncode}. See {logs}")
        return json.loads(proc.stdout)

    generation = out / "leonardo"
    cli("plan", leonardo, "plan", "tree", "--format", "png")
    cli("generate", leonardo, "generate", "--preset", "tree", "--format", "png", "--out", generation)
    cli("verify", leonardo, "verify", generation)
    figure = generation / "artifacts/hero.png"
    original = figure.read_bytes()
    fingerprint = digest(original)
    source = out / "source"
    shutil.copytree(edu / "source", source, ignore=shutil.ignore_patterns("__pycache__"))
    lesson_file = source / "units/science.json"
    unit = read(lesson_file)
    lesson = next(item for item in unit["lessons"] if item["id"] == "s1")
    heading = "Look closely | From cells to a whole tree"
    alt = "A leafy tree with a single trunk and branches spreading into a green canopy."
    caption = ("Find the trunk and follow a branch toward the leaves. Which structure carries "
               "water from the roots? Which structure takes in carbon dioxide from the air?")
    lesson["blocks"].insert(2, {"role": "visual", "heading": heading,
        "visual": {"kind": "procedural_tree", "alt": alt, "caption": caption}})
    save(lesson_file, unit)
    asset = source / "assets/science-s1-1.png"
    asset.write_bytes(original)
    provfile = source / "provenance.json"
    prov = read(provfile)
    prov["units"]["science"] = {"baseline": "Grade 5 science sample with authored tree observation prompt",
                               "sha256": digest(lesson_file.read_bytes())}
    prov["figures"][asset.name] = {"baseline": "Leonardo Q40 / tree / artifacts/hero.png",
                                  "kind": "procedural_tree", "sha256": fingerprint}
    save(provfile, prov)
    cli("validate", publisher, "validate", "--source", source)
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        swapped = Path(tmp) / "source"
        shutil.copytree(source, swapped)
        shutil.copyfile(source / "assets/science-s1-0.png", swapped / "assets" / asset.name)
        failure = cli("reject-swapped-figure", publisher, "validate", "--source", swapped, reject=True)
        if failure.get("ok") is not False or "figure provenance mismatch" not in str(failure):
            raise ValueError("Swapped input did not produce the expected provenance error")
    release = out / "release"
    cli("build", publisher, "build", "--source", source, "--out", release)
    html = (release / "practice.html").read_text(encoding="utf-8")
    payload = re.search(r'<script type="application/json" id="catalog">(.*?)</script>', html, re.S)
    course = next(c for c in json.loads(payload[1]) if c["id"] == "science")
    target = next(item for item in course["lessons"] if item["id"] == "s1")
    block, = [b for b in target["study"] if b["heading"] == heading]
    embedded = block["image"]
    prefix, data = embedded["src"].split(",", 1)
    recovered = base64.b64decode(data, validate=True)
    if (prefix != "data:image/png;base64" or recovered != original or embedded["alt"] != alt
            or embedded["caption"] != caption or asset.read_bytes() != original):
        raise ValueError("The published lesson differs from the generated source or authored copy")
    result = {"lesson": "science/s1", "heading": heading, "dimensions": struct.unpack(">II", original[16:24]),
              "generated_sha256": fingerprint, "authoring_sha256": digest(asset.read_bytes()),
              "embedded_sha256": digest(recovered), "bytes": len(original),
              "swapped_valid_png_rejected": True, "exact_bytes_equal": True}
    save(logs / "handoff.json", result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("leo", "edu", "out"):
        parser.add_argument("--" + option, type=Path, required=True)
    args = parser.parse_args()
    run(args.leo.resolve(), args.edu.resolve(), args.out.resolve())
