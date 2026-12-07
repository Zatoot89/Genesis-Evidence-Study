"""Check the identity and animation channels of a shipped binary glTF asset."""
import argparse
import hashlib
import json
from pathlib import Path
import struct

def inspect_glb(raw):
    magic, version, total = struct.unpack_from('<4sII', raw)
    if (magic, version, total) != (b'glTF', 2, len(raw)):
        raise ValueError('Invalid GLB header or declared size')
    size, kind = struct.unpack_from('<I4s', raw, 12)
    if kind != b'JSON' or size % 4 or size > len(raw) - 20:
        raise ValueError('Invalid JSON chunk')
    doc = json.loads(raw[20:20 + size])
    clips = [a.get('name') for a in doc.get('animations', []) if a.get('channels') and a.get('samplers')]
    return {'sha256': hashlib.sha256(raw).hexdigest(), 'clips': clips, 'nodes': len(doc.get('nodes', []))}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('asset', type=Path)
    parser.add_argument('--sha256', required=True, help='digest recorded from the approved source')
    parser.add_argument('--clip', action='append', default=[])
    args = parser.parse_args()
    try:
        result = inspect_glb(args.asset.read_bytes())
        errors = []
        if result['sha256'] != args.sha256:
            errors.append('asset digest mismatch')
        errors.extend('missing clip: ' + clip for clip in args.clip if clip not in result['clips'])
    except (ValueError, OSError, struct.error, AttributeError, TypeError) as error:
        result, errors = {}, [str(error)]
    print(json.dumps(dict(result, errors=errors, passed=not errors)))
    raise SystemExit(int(bool(errors)))
