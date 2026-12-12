"""Verify source objects, v89 reading locations and project archives. No checkout required."""
import collections
import hashlib
import io
import fitz
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parents[1]
TARGET = HERE / 'CORPUS.json'
ARCH = 'archive_20261121/'
BASE = ARCH + '03_sources/'
V89 = 'current/EGA_v89/single.tex'
SUP = 'archive_supplement_20261125/'
MANIFEST = ARCH + '07_integration_records/20261121/source_corpus_manifest.json'
INDEX = SUP + 'ARCHIVE_INDEX.json'
RANGES = {
    'EGAI.pdf': [[275,4945],[19066,25349],[69400,70119]],
    'EGAII.pdf': [[25350,32153],[70120,70579],[71558,71592]],
    'EGAIII.1.pdf': [[4946,7748],[32154,34384],[70580,70799],[71593,71636]],
    'EGAIII.2.pdf': [[34386,37539],[70800,71076]],
    'EGAIV.1.pdf': [[7750,19063],[37540,38369],[71077,71370]],
    'EGAIV.2.pdf': [[38370,45106]],
    'EGAIV.3.pdf': [[45107,51605]],
    'EGAIV.4.pdf': [[51606,64225],[71371,71501]],
    'EGA5_francais.pdf': [[64235,69395]],
    'EGAVaiello.pdf': [[64235,69278]],
    'EGAV1-2.ps': [[64245,64248]],
    'EGAV5.ps': [[65157,65166]],
    'EGAV6.ps': [[68086,68093]],
}


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def pages(path, data):
    if path.endswith('.ps'):
        n = int(re.search(rb'^%%Pages:\s*(\d+)', data, re.M)[1])
        require(n == len(re.findall(rb'^%%Page:', data, re.M)), path)
        return n
    out = subprocess.run(['pdfinfo', '-'], input=data, env={**os.environ, 'LC_ALL':'C'},
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    return int(re.search(rb'^Pages:\s+(\d+)', out.stdout, re.M)[1])


def inventory():
    revision = git('rev-parse', 'HEAD').decode().strip()
    entries = {}
    for item in git('ls-tree','-rz',revision).split(b'\0'):
        if not item:
            continue
        attr, path = item.decode().split('\t',1)
        entries[path] = attr.split()[-1]
    def get(path):
        return git('cat-file','blob',entries[path])
    manifest = {ARCH + e['path']: e for e in json.loads(get(MANIFEST))['files']}
    require(sorted(manifest) == sorted(p for p in entries if p.startswith(BASE)), 'source set changed')
    require(sorted(manifest) == sorted(BASE + p for p in RANGES), 'recheck source mappings')
    orig = get(V89)
    require(digest(orig)=='f81efa78f4114454aef9dc4b85472a98e96c3df0d269a7da7629752075174cd2', V89)
    tex = orig.splitlines(keepends=True)
    src = []
    for name, loc in RANGES.items():
        p = BASE + name
        data = get(p)
        n = pages(p, data)
        rec = manifest[p]
        sha = digest(data)
        require(sha==rec['sha256'] and len(data)==rec['bytes'] and n==rec.get('physical_pages', n), p)
        require(hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==entries[p], p)
        src.append(dict(path=p, git_blob=entries[p], bytes=len(data), sha256=sha,
                        reader_pages=n, v89_locator_only=[
                            dict(lines=[a,b], sha256=digest(b''.join(tex[a-1:b]))) for a,b in loc]))
    index = {r['repository_path']:r for r in json.loads(get(INDEX))['archives']}
    require(sorted(index)==sorted(p for p in entries if p.startswith(SUP) and p.lower().endswith('.zip')),INDEX)
    types = collections.Counter()
    found = collections.defaultdict(set)
    known = {r['sha256'] for r in src}
    def page_key(d, p):
        h = hashlib.sha256()
        h.update(p.read_contents())
        for img in p.get_images():
            if img[0]:
                h.update(d.xref_stream_raw(img[0]))
        return h.hexdigest()
    def keys(data):
        with fitz.open(stream=data,filetype='pdf') as d:
            return [page_key(d,p) for p in d]
    pages_by_key = collections.defaultdict(list)
    for f in ['EGA5_francais.pdf','EGAVaiello.pdf','EGAIV.3.pdf']:
        for i,k in enumerate(keys(get(BASE+f))):
            pages_by_key[k].append([f,i+1])
    snippets = {}
    def inspect(name, data, level=0):
        if data[:4] == b'PK\x03\x04':
            types['nested_zip' if level else 'zip'] += 1
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for i in z.infolist():
                    if not i.is_dir():
                        types['members'] += 1
                        inspect(i.filename, z.read(i), level+1)
        elif data.startswith((b'%PDF-',b'%!PS')):
            sha = digest(data)
            types['pdf_ps_instances'] += 1
            found[sha].add(name.rsplit('/',1)[-1])
            name = name.rsplit('/',1)[-1]
            if sha not in known and sha not in snippets and name.startswith(('法文','英译','英编','作者后文','底本','EGA_IV')):
                snippets[sha] = dict(name=name,pages=[pages_by_key[k] for k in keys(data)])
            if sha in known:
                types['identical_source_instances'] += 1
    selected = {p:entries[p] for p in sorted(entries)
                if p.lower().endswith('.zip') or p.startswith(ARCH+'04_history/content/')}
    for p in selected:
        data = get(p)
        if p in index:
            require(len(data)==index[p]['size'] and digest(data)==index[p]['sha256'],p)
        if p.startswith(ARCH+'04_history/content/'):
            require(p.endswith('/'+digest(data)),p)
        if p.lower().endswith('.zip'):
            require(data[:4]==b'PK\x03\x04',p)
        inspect(p,data)
    if os.getenv('EGA_PRINT_PDF_NAMES'):
        for sha in sorted(found):
            print(sha, sorted(found[sha]),file=sys.stderr)
    if os.getenv('EGA_PRINT_PDF_NAMES'):
        for sha in sorted(snippets):
            print('EXCERPT',sha,snippets[sha],file=sys.stderr)
    return dict(source_tree=git('rev-parse',revision+':'+BASE.rstrip('/')).decode().strip(),
                source_manifest=MANIFEST, baseline_tex=V89, baseline_tex_sha256=digest(orig),
                files=len(src), bytes=sum(t['bytes'] for t in src), reader_pages=sum(t['reader_pages'] for t in src),
                sources=src, archive_audit=dict(named_zip=sum(p.lower().endswith('.zip') for p in selected),
                content_addressed=sum(p.startswith(ARCH+'04_history/content/') for p in selected),
                supplement_index=INDEX, supplement_count=len(index), supplement_bytes=sum(r['size'] for r in index.values()),
                selection_sha256=digest(json.dumps(selected,ensure_ascii=False,sort_keys=True).encode()),
                unique_pdf_ps=len(found), excerpts_by_sha256=dict(sorted(snippets.items())), **types), complete_translation_verified=False)


if __name__ == '__main__':
    result = inventory()
    if '--print' in sys.argv[2:]:
        print(json.dumps(result,ensure_ascii=False,indent=2))
    else:
        require(result == json.loads(TARGET.read_text(encoding='utf-8')), 'corpus or v89 evidence changed')
        print('OK', result['files'], 'sources,', result['reader_pages'], 'pages,',
              result['archive_audit']['members'], 'archive members.')
