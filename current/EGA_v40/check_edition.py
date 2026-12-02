"""Recheck the assembled edition with Python 3, PyMuPDF and the preceding edition."""
import hashlib
import json
import re
from pathlib import Path

import fitz

BASE_SHA256 = '4259c76f52979965a06eda096459b784ed5019372b93a768f8b561814dcb7a7a'
PROJECT = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def block(text, name):
    begin, end = '% BEGIN '+name+'\n', '% END '+name+'\n'
    assert text.count(begin) == text.count(end) == 1, name
    head, tail = text.split(begin)
    inner, tail = tail.split(end)
    return head, inner, tail


def sources():
    base = PROJECT.parent/'EGA_v39/single.tex'
    assert digest(base) == BASE_SHA256
    full = (PROJECT/'single.tex').read_text()
    body = (PROJECT/'section9-body.tex').read_text().strip()
    old_body, _, old_tail = block(block(base.read_text(),'frontmatter.tex')[2],'remaining-v39.tex')
    new_body, insertion, rest = block(block(full,'frontmatter.tex')[2],'section9-body.tex')
    prefix, _, new_tail = block(rest,'remaining-v40.tex')
    assert new_body == old_body and new_tail == old_tail and not prefix
    assert insertion == r'\renewcommand{\newscope}{IV-9}'+'\n'+body+'\n'
    assert all(t.count(body)==1 for t in (full,(PROJECT/'section9.tex').read_text()))
    assert body.count(r'\section{')==1 and body.count(r'\subsection{')==9
    ids = re.findall(r'\\(?:egap|egas|tag)\{(9\.[0-9.]+)\}',body)
    primary = [f'9.{i}.{j}' for i,last in enumerate([6,6,6,9,7,7,12,9,6],1) for j in range(1,last+1)]
    assert [s for s in ids if s.count('.')==2]==primary
    ancillary = [s for s in ids if s.count('.')==3]
    assert ancillary == ['9.2.6.1','9.2.6.2','9.4.3.1','9.4.7.1','9.4.7.2','9.6.3.1','9.7.5.1','9.8.9.1','9.9.1.1','9.9.2.1','9.9.2.2'], ancillary
    assert len(set(ids))==len(ids)
    return ids


def pdf_metadata(pdf, tex, ids):
    compact=lambda s: ''.join(s.split())
    with fitz.open(PROJECT/f'{pdf}.pdf') as doc:
        toc = doc.get_toc()
        ix = next(i for i,(_,title,_) in enumerate(toc) if compact(title)=='§9可构造性质')
        start = toc[ix][2]
        sub = toc[ix+1:ix+10]
        assert [int(re.match(r'9\.(\d+)\s',title)[1]) for _,title,_ in sub]==list(range(1,10))
        pages = []
        for i in range(start-1,len(doc)):
            page=doc[i]
            t=compact(page.get_text())
            pages.append(t)
            assert all(-1<=x<=xx<=page.rect.width+1 and -1<=y<=yy<=page.rect.height+1
                       for x,y,xx,yy,*_ in page.get_text('blocks')), (pdf,i+1)
            if pdf=='main' and '第四章的接续位置' in t:
                pages.pop()
                break
        assert pages
        all_text=''.join(pages)
        found=set(re.findall(r'(?<![\d.])9\.\d+\.\d+(?:\.\d+)?(?![\d.])',all_text))
        assert set(ids)<=found, (pdf,sorted(set(ids)-found))
        # Each subsection must begin within the new text and contain its first item in the rendered pages.
        for j,(_,_,sp) in enumerate(sub,1):
            assert f'9.{j}.1' in ''.join(pages[sp-start:sp-start+4]), (pdf,j)
        end=start+len(pages)-1
        while end>start and not compact(doc[end-1].get_text()).strip('0123456789'):
            end-=1
        return {'pages':len(doc),'section_physical_pages':[start,end],
                'subsection_start_pages':[k[2] for k in sub],
                'pdf_sha256':digest(PROJECT/f'{pdf}.pdf'),'tex_sha256':digest(PROJECT/f'{tex}.tex')}


def verify():
    ids=sources()
    outputs={name:pdf_metadata(name,tex,ids) for name,tex in [('section9','section9'),('main','single')]}
    return ids,outputs


if __name__=='__main__':
    ids,outputs=verify()
    fixed=json.loads((PROJECT/'CHECKS.json').read_text())
    assert ids==fixed['numbered_entries_in_reading_order']
    for n,out in outputs.items():
        for key in ['pages','subsection_start_pages','section_physical_pages','tex_sha256']:
            assert out[key]==fixed['outputs'][n][key],(n,key)
    print(f'Checked {len(ids)} numbered items in the two PDFs.')
