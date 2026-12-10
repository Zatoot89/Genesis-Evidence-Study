#!/usr/bin/env python3
"""Verify and install the exact recovered architecture supplement without replacing repository files."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

EXPECTED_ZIP = '888a1d40d8bede99e624a56b730eef090392135bcde2d2b9304ae959f4e285ea'
MANIFEST = 'evidence/architecture/asset-manifest.json'
README = 'ARCHITECTURE_SUPPLEMENT_README.md'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def safe_target(root, name):
    path = PurePosixPath(name)
    if path.is_absolute() or '..' in path.parts or '\\' in name or not path.parts or ':' in name:
        raise ValueError(f'Unsafe archive path: {name}')
    target = root.joinpath(*path.parts)
    for part in (target, *target.parents):
        if part == root:
            break
        if part.is_symlink():
            raise ValueError(f'Symlink destination: {part}')
    return target


def import_pack(archive, root, apply=False):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError('Repository root must be a directory')
    if sha(archive.read_bytes()) != EXPECTED_ZIP:
        raise ValueError('ZIP SHA-256 mismatch')
    with ZipFile(archive) as z:
        names = z.namelist()
        if len(names) != len(set(names)) or z.testzip() is not None:
            raise ValueError('Duplicate paths or ZIP CRC failure')
        manifest = json.loads(z.read(MANIFEST))
        indexed = [row['path'] for row in manifest]
        if len(indexed) != 64 or len(set(indexed)) != 64 or set(names) != set(indexed + [MANIFEST, README]):
            raise ValueError('Manifest member mismatch')
        for row in manifest:
            data = z.read(row['path'])
            if len(data) != row['bytes'] or sha(data) != row['sha256']:
                raise ValueError(f"Member digest mismatch: {row['path']}")
        plan = []
        for name in indexed + [MANIFEST, README]:
            target = safe_target(root, name)
            data = z.read(name)
            if target.exists():
                if not target.is_file():
                    raise ValueError(f'Not a regular file: {name}')
                status = 'identical' if sha(target.read_bytes()) == sha(data) else 'conflict-preserved'
            else:
                status = 'add'
            plan.append((name, target, data, status))
        # Do not replace any existing files. In particular, stop on a differing binary.
        if any(status == 'conflict-preserved' and target.suffix.lower() in {'.glb', '.png', '.jpg', '.jpeg', '.webp', '.gif', '.mp4'} for _, target, _, status in plan):
            raise ValueError('Binary conflict; inspect manually before importing')
        if apply:
            for name, target, data, status in plan:
                if status == 'add':
                    target = safe_target(root, name)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with target.open('xb') as f:
                        f.write(data)
        return {'verified_members': len(indexed), 'apply': apply,
                'add': [name for name, _, _, status in plan if status == 'add'],
                'identical': [name for name, _, _, status in plan if status == 'identical'],
                'conflict_preserved': [name for name, _, _, status in plan if status == 'conflict-preserved']}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    p.add_argument('--root', type=Path, default=Path('.'))
    p.add_argument('--apply', action='store_true', help='Write missing files; default is verify and plan only')
    a = p.parse_args()
    print(json.dumps(import_pack(a.archive, a.root, a.apply), indent=2))


if __name__ == '__main__':
    main()
