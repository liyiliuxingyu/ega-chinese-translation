"""IV.4, pp. 334–339. Check all original references in order, excluding editorial notes."""
import csv
from pathlib import Path
import re
from delta import apply


def revise(book):
    book=apply(book,'r125')
    # The original metal type is drawn in §16.5 in a local TeX group.
    # Reuse its two symbols in the index, keeping a single source definition.
    macros=[line for line in book.splitlines() if line.startswith(
        (r'\newcommand{\sgDer}',r'\newcommand{\sgTangent}'))]
    assert len(macros)==2
    pos=book.index(r'\newcommand{\IVidxref}')
    book=book[:pos]+'\n'.join(macros)+'\n'+book[pos:]
    for filename,kind,first,counts in [('iv4-references.csv','index',334,(43,53)),
                                        ('iv4-terms.csv','terminology',336,(44,53,51,32))]:
        with Path(__file__).with_name(filename).open(encoding='utf8') as stream:
            rows=list(csv.DictReader(stream))
        for page,count in enumerate(counts,first):
            entries=[r for r in rows if int(r['index_printed_page'])==page]
            key=r'\hypertarget{orig:IV4:'+str(page)+'}{}'
            end=(r'\hypertarget{orig:IV4:'+str(page+1)+'}{}' if page<first+len(counts)-1
                 else r'\hypertarget{iv4:end:'+kind+'}{}')
            assert book.count(key)==book.count(end)==1
            body=book.split(key,1)[1].split(end,1)[0]
            lines=[l for l in body.splitlines() if l.startswith((r'\egaidxrow{',r'\egatermrow{'))]
            assert len(lines)==count
            assert {int(r['group_on_page']) for r in entries}==set(range(1,count+1))
            for n,line in enumerate(lines,1):
                group=[r for r in entries if int(r['group_on_page'])==n]
                expected=[k for r in group for k in r['original_ref_anchor'].split(' / ')]
                refs=['new:IV-'+s+':'+k for s,k in re.findall(r'\\IV(?:idx|term)ref\{(\d+)\}\{([\d.]+)\}',line)]
                assert refs==expected,(page,n,refs,expected)
                if kind=='terminology':
                    assert line.startswith(r'\egatermrow{'+group[0]['zh']+'}'),(page,n)
    return book


def reader(book):
    a=book.index('% BEGIN section21-backmatter-index-body.tex')
    b=book.index('% END section21-backmatter-terminology-body.tex',a)
    body=book[a:b].replace(r'\egasection{',r'\section*{')
    return r"""\setcounter{chapter}{4}
\markboth{第四章第四分册}{记号与术语索引}
\def\IVIndexStandalone{}
\def\IVTermsStandalone{}
\raggedbottom
""" + body.replace('% BEGIN section21-backmatter-terminology-body.tex',r'\clearpage')
