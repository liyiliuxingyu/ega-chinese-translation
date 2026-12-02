"""Verify section 10 against its facsimile number inventory and both rendered PDFs."""
import hashlib
import json
import re
from pathlib import Path

import fitz

PROJECT = Path(__file__).resolve().parent
LAST_ITEMS = (4, 8, 3, 14, 10, 4, 3, 8, 6, 5)
ANCILLARY = (
    '10.2.8.1', '10.4.5.1', '10.4.11.1', '10.4.12.1',
    '10.6.1.1', '10.6.1.2', '10.6.1.3', '10.6.1.4',
    '10.6.3.1', '10.6.3.2', '10.6.3.3', '10.6.4.1',
    '10.8.1.1', '10.8.1.2', '10.8.3.1', '10.8.7.1',
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def block(text, name):
    begin, end = '% BEGIN ' + name + '\n', '% END ' + name + '\n'
    assert text.count(begin) == text.count(end) == 1, name
    head, rest = text.split(begin)
    inner, tail = rest.split(end)
    return head, inner, tail


def sources():
    base = PROJECT.parent / 'EGA_v40/single.tex'
    builder = (PROJECT / 'build.py').read_text()
    stamp = re.search(r"^PREVIOUS_SOURCE_SHA256 = '([a-f0-9]{64})'$", builder, re.M)
    assert stamp and digest(base) == stamp[1], 'base SHA-256'
    old = base.read_text()
    full = (PROJECT / 'single.tex').read_text()
    body = (PROJECT / 'section10-body.tex').read_text().strip()
    old_text, _, old_tail = block(block(old, 'frontmatter.tex')[2], 'remaining-v40.tex')
    new_text, insertion, rest = block(block(full, 'frontmatter.tex')[2], 'section10-body.tex')
    gap, _, new_tail = block(rest, 'remaining-v41.tex')
    import importlib.util
    spec = importlib.util.spec_from_file_location("witness_edits", PROJECT/"witness_edits.py")
    witnesses = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(witnesses)
    assert new_text == old_text and new_tail == witnesses.insert(old_tail) and not gap
    assert insertion == r'\renewcommand{\newscope}{IV-10}' + '\n' + body + '\n'
    assert all(s.count(body) == 1 for s in (full, (PROJECT / 'section10.tex').read_text()))
    assert body.count(r'\section{') == 1 and body.count(r'\subsection{') == len(LAST_ITEMS)
    body = re.sub(r'(?<!\\)%[^\n]*', '', body)
    ids = re.findall(r'\\(?:egap|egas|tag)\{(10\.[0-9.]+)\}', body)
    primary = [f'10.{i}.{j}' for i, last in enumerate(LAST_ITEMS, 1) for j in range(1, last + 1)]
    expected = sorted(primary + list(ANCILLARY), key=lambda n: tuple(map(int, n.split('.'))))
    assert ids == expected, {'missing': sorted(set(expected) - set(ids)), 'actual_order': ids}
    return ids


def compact(text):
    return ''.join(text.split())


def pdf_metadata(pdf, tex, ids):
    pdf_file = PROJECT / (pdf + '.pdf')
    with fitz.open(pdf_file) as doc:
        toc = doc.get_toc()
        index = next(i for i, (_, title, _) in enumerate(toc) if compact(title) == '§10雅各布森预概形')
        level, _, start = toc[index]
        sub = []
        for depth, title, page in toc[index + 1:]:
            if depth <= level:
                break
            if depth == level + 1 and re.match(r'^10\.\d+\s', title):
                sub.append((title, page))
        assert [int(re.match(r'10\.(\d+)', title)[1]) for title, _ in sub] == list(range(1, 11)), sub
        pages = []
        for physical in range(start, len(doc) + 1):
            page = doc[physical - 1]
            text = compact(page.get_text())
            if pdf == 'main' and '第四章的接续位置' in text:
                break
            pages.append(text)
            for x, y, right, bottom, *_ in page.get_text('blocks'):
                assert -1 <= x <= right <= page.rect.width + 1, (pdf, physical, x, right)
                assert -1 <= y <= bottom <= page.rect.height + 1, (pdf, physical, y, bottom)
        assert pages, pdf
        rendered = ''.join(pages)
        found = set(re.findall(r'(?<![\d.])10\.\d+\.\d+(?:\.\d+)?(?![\d.])', rendered))
        assert set(ids) <= found, (pdf, sorted(set(ids) - found))
        for i, (_, page) in enumerate(sub, 1):
            assert f'10.{i}.1' in ''.join(pages[page - start:page - start + 4]), (pdf, i, page)
        end = start + len(pages) - 1
        while end > start and not pages[end - start].strip('0123456789'):
            end -= 1
        if pdf == 'main':
            title_hits = []
            footnote_hits = []
            for n in range(end,len(doc)):
                txt = compact(doc[n].get_text())
                if '独立英译本题名页' in txt:
                    title_hits.append((n+1,txt))
                if 'therutoftheshiff' in txt:
                    footnote_hits.append(n+1)
            assert len(title_hits)==2 and len(footnote_hits)==1, (pdf,[n for n,_ in title_hits],footnote_hits)
            assert '第五卷，第5节' in title_hits[0][1] and '第20节' in title_hits[0][1]
            assert '第五卷，第6节' in title_hits[1][1] and '第21节' in title_hits[1][1]
        return {'pages': len(doc), 'section_physical_pages': [start, end],
                'subsection_start_pages': [page for _, page in sub],
                'pdf_sha256': digest(pdf_file), 'tex_sha256': digest(PROJECT / (tex + '.tex'))}


def verify():
    ids = sources()
    outputs = {name: pdf_metadata(name, tex, ids)
               for name, tex in [('section10', 'section10'), ('main', 'single')]}
    return ids, outputs


if __name__ == '__main__':
    ids, results = verify()
    saved = json.loads((PROJECT / 'CHECKS.json').read_text())
    assert ids == saved['numbered_entries_in_reading_order']
    for name, result in results.items():
        for key in ('pages', 'subsection_start_pages', 'section_physical_pages', 'tex_sha256'):
            assert result[key] == saved['outputs'][name][key], (name, key)
    print(f'Checked {len(ids)} numbered items in the two PDFs.')
