"""Read-only comparison of local witnesses and ledger keys with the fixed inventory."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
MANIFEST = HERE.parent / 'current' / 'EGA_v90' / 'CORPUS.json'


def check_file(folder, item):
    leaf = Path(item['path']).name
    source = folder / leaf
    if source.stat().st_size != item['bytes']:
        raise ValueError(f'{leaf}: byte length')
    sha = hashlib.sha256()
    blob = hashlib.sha1(b'blob %d\0' % item['bytes'])
    with source.open('rb') as f:
        for piece in iter(lambda: f.read(1024 * 1024), b''):
            sha.update(piece)
            blob.update(piece)
    if sha.hexdigest() != item['sha256'] or blob.hexdigest() != item['git_blob']:
        raise ValueError(f'{leaf}: file or Git blob digest mismatch')
    return leaf


def check(folder, manifest, pages):
    data = json.loads(manifest.read_text('utf-8'))
    expected = set()
    files = {}
    for item in data['sources']:
        leaf = check_file(folder, item)
        if leaf in files:
            raise ValueError(f'duplicate witness {leaf}')
        files[leaf] = item['bytes']
        expected.update((leaf, n) for n in range(1, item['reader_pages'] + 1))
    counts = len(files), sum(files.values()), len(expected)
    if counts != (data['files'], data['bytes'], data['reader_pages']):
        raise ValueError('inventory counts')
    with pages.open(encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            key = row['source'], int(row['reader_page'])
            if key not in expected:
                raise ValueError(f'unknown or duplicate ledger key {key}')
            expected.remove(key)
    if expected:
        raise ValueError(f'missing ledger rows, first: {min(expected)}')
    return counts


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('directory', type=Path, nargs='?', default=HERE.parent / 'archive_20261121' / '03_sources')
    cli.add_argument('--manifest', type=Path, default=MANIFEST)
    cli.add_argument('--pages', type=Path, default=HERE / 'pages.csv')
    args = cli.parse_args()
    print('%d files, %d bytes, %d ledger keys verified' % check(args.directory, args.manifest, args.pages))
