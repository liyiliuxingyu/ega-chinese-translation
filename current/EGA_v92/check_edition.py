"""Verify v92 sources, generated TeX, PDFs, links, logs and preserved pages."""
from pathlib import Path
from hashlib import sha256
import collections
import json
import re
import sys

import fitz
import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCES = ROOT / 'archive_20261121' / '03_sources'
I_SHA = '78d209f1d58e53f679944f336eaca5ac73f68bd811b1fbe6e655e1d4270bbb2d'
II_SHA = '14e6ae796a454d5d3de2b7b8ff2b263496f5f3d90a50a0d0860348b12226180e'
IDS = [f'2.1.{i}' for i in range(1, 9)]
EXPECTED = {
    'irreducible': {'pages': 3, 'range': [1, 3], 'tex': 'irreducible.tex'},
    'main': {'pages': 2178, 'range': [53, 55], 'tex': 'single.tex'},
}


def check(ok, why):
    if not ok:
        raise ValueError(why)


def digest(data):
    return sha256(data).hexdigest()


def file_sha(path):
    return digest(path.read_bytes())


def read_json(name):
    return json.loads((HERE / name).read_text(encoding='utf-8'))


def log_audit(name):
    pages = []
    for n in range(1, 4):
        text = (HERE / 'build' / f'{name}.pass{n}.txt').read_text(errors='replace')
        match = re.search(r'Output written on .*?\((\d+) pages?', text)
        check(match, f'{name} pass {n} page count')
        pages.append(int(match.group(1)))
        check(not any(x in text for x in ['Fatal error', 'Undefined control sequence',
                                           'Emergency stop', 'LaTeX Error']), f'{name} pass {n}')
    final = (HERE / 'build' / f'{name}.pass3.txt').read_text(errors='replace')
    for token in ['Overfull', 'Missing character', 'undefined references',
                  'undefined on input', 'multiply defined', 'Label(s) may have changed']:
        check(token not in final, f'{name}: {token}')
    check(pages[1] == pages[2], f'{name} pagination convergence')
    return {
        'pages_by_pass': pages,
        'overfull': 0,
        'missing_glyph': 0,
        'undefined_reference_or_fatal_errors': 0,
        'underfull_hbox': final.count(r'Underfull \hbox'),
        'underfull_vbox': final.count(r'Underfull \vbox'),
        'font_warnings': final.count('LaTeX Font Warning:'),
        'largest_size_substitution_pt': re.findall(r'up to ([0-9.]+)pt have occurred', final),
    }


def audit(with_logs=False):
    check(file_sha(SOURCES / 'EGAI.pdf') == I_SHA, 'EGAI source hash')
    check(file_sha(SOURCES / 'EGAII.pdf') == II_SHA, 'EGAII source hash')
    with fitz.open(SOURCES / 'EGAI.pdf') as doc:
        check(len(doc) == 227, 'EGAI page count')
    with fitz.open(SOURCES / 'EGAII.pdf') as doc:
        check(len(doc) == 219, 'EGAII page count')

    documents = build.documents()
    for name, text in documents.items():
        check((HERE / name).read_text(encoding='utf-8') == text, f'{name} regeneration')
    section = build.unit()
    check(re.findall(r'\\egapar\{([\d.]+)\}', section) == IDS, 'paragraph numbering')
    check(section.count(r'\begin{tikzcd}') == 0 and '\\tag{' not in section, 'no source diagrams/formulas')
    check(section.count(r'\footnote{') == 3, 'three classified notes')
    for token in [
        r'y\in\overline{\{x\}}', r'\overline{\{y\}}\subseteq\overline{\{x\}}',
        r'U_i=Z_i\cap', r'=X\setminus\bigcup_{j\ne i}Z_j',
        r'Z\cap f^{-1}(y)', '作者后出勘误', '译校注', '译者订正']:
        check(token in section, token)
    check(section.count(r'Z\cap f^{-1}(y)') >= 5, 'corrected fibre notation in body')
    check(r'U_i=\bigcup_{j\ne i}Z_j' not in section, 'bad errata formula not adopted')

    saved = read_json('source-numbering.json')
    check([e['number'] for e in saved['entries']] == IDS, 'saved numbering')
    check([e['reader_pages'][0] for e in saved['entries']] == [20] * 4 + [21] * 4,
          'source page mapping')

    outputs = {}
    for name, spec in EXPECTED.items():
        pdf_path = HERE / f'{name}.pdf'
        tex_path = HERE / spec['tex']
        with fitz.open(pdf_path) as doc:
            check(len(doc) == spec['pages'], f'{name} pages')
            names = doc.resolve_names()
            positions = []
            for ident in IDS:
                target = f'para:0:{ident}'
                check(target in names, f'{name} target {ident}')
                positions.append(names[target]['page'] + 1)
            check([positions[0], positions[-1]] == spec['range'], f'{name} section range')
            links = []
            for page_number in range(spec['range'][0] - 1, spec['range'][1]):
                for link in doc[page_number].get_links():
                    target = link.get('nameddest', '')
                    if target.startswith('para:0:2.1.'):
                        check(link.get('page') == names[target]['page'], f'{name} link {target}')
                        links.append(target)
            check(collections.Counter(links) == collections.Counter([
                'para:0:2.1.2', 'para:0:2.1.5', 'para:0:2.1.6']), f'{name} links')
            body = ''.join(''.join(doc[p].get_text().split())
                           for p in range(spec['range'][0] - 1, spec['range'][1]))
            check('（2.1.1）' in body and '（2.1.8）' in body and '泛点相同' in body,
                  f'{name} rendered coverage')
        item = {
            'pages': spec['pages'],
            'section_reader_pages': spec['range'],
            'pdf_sha256': file_sha(pdf_path),
            'tex_sha256': file_sha(tex_path),
            'resolved_section_links': 3,
        }
        if with_logs:
            item['build'] = log_audit('single' if name == 'main' else name)
        outputs[name] = item

    with fitz.open(HERE.parent / 'EGA_v91' / 'main.pdf') as before, fitz.open(HERE / 'main.pdf') as after:
        check(len(before) == len(after) == 2178, 'preserved book length')
        preserved = [41, 52, 56, 101, 1880, 2080, 2178]
        for reader_page in preserved:
            a = ''.join(before[reader_page - 1].get_text().split())
            b = ''.join(after[reader_page - 1].get_text().split())
            check(a == b, f'preserved main page {reader_page}')

    result = {
        'outputs': outputs,
        'source_sha256': {'EGAI.pdf': I_SHA, 'EGAII.pdf': II_SHA},
        'paragraphs': 8,
        'source_printed_pages': [21, 22],
        'diagrams': 0,
        'numbered_formulas': 0,
        'author_footnotes': 0,
        'author_errata_notes': 1,
        'translator_collation_notes': 1,
        'translator_corrections': 1,
        'resolved_section_links': 3,
        'preserved_main_reader_pages': [41, 52, 56, 101, 1880, 2080, 2178],
        'visual_review': {
            'source': ['EGAI reader pages 20—21', 'EGAII reader page 214'],
            'output': ['irreducible pages 1—3', 'main pages 53—55'],
            'conclusion': '正文、公式、脚注和分页可读；无裁切、重叠或缺字。'
        }
    }
    return result


if __name__ == '__main__':
    result = audit('--logs' in sys.argv)
    if '--report' in sys.argv:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        saved = read_json('CHECKS.json')
        for key in ['source_sha256', 'paragraphs', 'source_printed_pages', 'diagrams',
                    'numbered_formulas', 'author_footnotes', 'author_errata_notes',
                    'translator_collation_notes', 'translator_corrections',
                    'resolved_section_links', 'preserved_main_reader_pages']:
            check(saved[key] == result[key], f'CHECKS.json {key}')
        for name in EXPECTED:
            for key in ['pages', 'section_reader_pages', 'pdf_sha256', 'tex_sha256',
                        'resolved_section_links']:
                check(saved['outputs'][name][key] == result['outputs'][name][key],
                      f'CHECKS.json {name} {key}')
        print('OK: 8 paragraphs, 2 source pages, 3 classified notes, 3 links, both TeX sources and PDFs, preserved book pages.')
