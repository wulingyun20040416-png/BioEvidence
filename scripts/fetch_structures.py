#!/usr/bin/env python3
"""Fetch archive coordinates for classic PDB IDs, preserving originals and SHA-256.
This is a file retrieval helper, not a scientific structure validator.
"""
import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

ASYN = ['1XQ8', '2KKW', '2N0A', '6CU8', '6XYO', '6XYP', '8A9L']
MAX_BYTES = 80 * 1024 * 1024


def check_id(value):
    if not re.fullmatch(r'[0-9][A-Za-z0-9]{3}', value):
        raise ValueError('Expected a classic four-character PDB ID: ' + value)
    return value.upper()


def verify_bytes(data, ident, fmt):
    text = data.decode('utf-8', errors='strict')
    if fmt == 'cif':
        if not re.search(r'^data_' + re.escape(ident) + r'\s*$', text, re.I | re.M) or '_atom_site.' not in text:
            raise ValueError('Not the requested coordinate mmCIF')
    elif not any(line.startswith('HEADER') and line[62:66].upper() == ident for line in text.splitlines()) or not re.search(r'^(?:ATOM  |HETATM)', text, re.M):
        raise ValueError('Not the requested legacy PDB coordinate file')


def fetch(ident, fmt, out, opener=urlopen):
    ident = check_id(ident)
    url = f'https://files.rcsb.org/download/{ident}.{fmt}'
    result = {'id': ident, 'format': fmt, 'url': url, 'checked_at': datetime.now(timezone.utc).isoformat()}
    try:
        with opener(Request(url, headers={'User-Agent': 'BioEvidence/0.2 (research coordinate retrieval)'}), timeout=30) as response:
            data = response.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError('File exceeds local 80 MiB limit; download manually')
        verify_bytes(data, ident, fmt)
        digest = hashlib.sha256(data).hexdigest()
        target = out / ident / digest / f'{ident}.{fmt}'
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() and target.read_bytes() != data:
            raise ValueError('Existing content does not match hash; refusing overwrite')
        if not target.exists():
            temp = target.with_suffix(target.suffix + '.tmp')
            temp.write_bytes(data)
            temp.replace(target)
        result.update(status='downloaded', path=str(target), sha256=digest, bytes=len(data), scientific_validation='not_performed')
    except (OSError, ValueError) as exc:
        result.update(status='failed', error=str(exc))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ids', nargs='*')
    parser.add_argument('--asyn', action='store_true', help='Fetch starter alpha-synuclein PDB IDs')
    parser.add_argument('--format', choices=['cif', 'pdb', 'both'], default='cif')
    parser.add_argument('--out', type=Path, default=Path('data/coordinates'))
    args = parser.parse_args()
    try:
        ids = list(dict.fromkeys(check_id(x) for x in (ASYN if args.asyn else []) + args.ids))
    except ValueError as exc:
        parser.error(str(exc))
    if not ids:
        parser.error('Provide PDB IDs or --asyn')
    formats = ['cif', 'pdb'] if args.format == 'both' else [args.format]
    results = [fetch(i, f, args.out) for i in ids for f in formats]
    args.out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    manifest = args.out / f'manifest-{stamp}.json'
    manifest.write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(results, indent=2))
    print(f'Manifest: {manifest}', file=sys.stderr)
    return int(any(r['status'] != 'downloaded' for r in results))


if __name__ == '__main__':
    sys.exit(main())
