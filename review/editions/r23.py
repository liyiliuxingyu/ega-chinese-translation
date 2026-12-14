"""Integrate the non-overlapping v98/99 intervals with the R-series edits."""
import re
import json
from pathlib import Path
from restore import restore
from delta import digest

START = r'\subsection{正则局部环的析因性}'
END = '% BEGIN section21-backmatter-index-body.tex'
EX = r'\egastatement{2.4.3}{例}'
NEXT = r'\egastatement{2.4.4}{命题}'
FRONT = '% END preamble.tex'
MAIN = '% END frontmatter.tex'

def between(doc,start,stop):
    if doc.count(start)!=1:
        raise ValueError(start)
    n=doc.index(start)
    return doc[n:doc.index(stop,n)]

def revise(book):
    old=restore(97).decode()
    new=restore(99).decode()
    limits=json.loads(Path(__file__).with_suffix('.json').read_text('utf8'))
    for tag,first,last in [('front',FRONT,MAIN),('example',EX,NEXT),('divisors',START,END)]:
        source=between(book,first,last)
        plain=between(old,first,last)
        dest=between(new,first,last)
        if tag=='divisors':
            lab=r'\\label\{toc:iv4:7[4-9]\}'
            if re.sub(lab,'',source)!=plain:
                raise ValueError('第 21 节有待合并的其他订正')
            headers=r'^\\(?:egasection|subsection)\{.+$'
            labels=re.findall(lab,source)
            if len(labels)!=6:raise ValueError('目录标记')
            def normalize(s):return re.sub(lab,'',s).replace(' ','')
            if list(map(normalize,re.findall(headers,source,re.M)))!=list(map(normalize,re.findall(headers,dest,re.M))):
                raise ValueError('标题顺序')
            it=iter(labels)
            dest=re.sub(headers,lambda m:m[0]+next(it),dest,flags=re.M)
        elif source!=plain:
            raise ValueError(tag)
        if limits[tag]!=[digest(source),digest(dest)]:
            raise ValueError(('区间摘要不符',tag))
        book=book.replace(source,dest,1)
    # Seven notations and seven terms have identical values. Keep the R04/R08 links.
    rows=re.findall(r'^\\ega(?:idx|term)row.+?\\hyperlink\{new:IV-21:21\.1[1-5]\..*$',new,re.M)
    if len(rows)!=14:raise ValueError('记号和术语行数')
    for row in rows:
        macro=r'\IVidxref' if row.startswith(r'\egaidxrow') else r'\IVtermref'
        change=re.sub(r'\\hyperlink\{new:IV-21:([^{}]+)\}\{\1\}',lambda m:macro+'{21}{'+m[1]+'}',row)
        if book.count(change)!=1:raise ValueError(change)
    for n in range(11,16):
        key=r'\egatocrow{21.'+str(n)+'}'
        normalize=lambda l:re.sub(r'\\(?:hyperlink\{[^{}]*\}|hyperref\[[^\]]*\])\{([^{}]*)\}',r'\1',l)
        def toc(doc):
            lines=[l for l in doc.splitlines() if l.startswith(key)]
            if len(lines)!=1:raise ValueError(key)
            return normalize(lines[0])
        if toc(new)!=toc(book):raise ValueError(key)
    before=next(l for l in book.splitlines() if l.startswith('原印（21.12.1）索引项的'))
    after=next(l for l in new.splitlines() if l.startswith(' 原印第335页（21.12.1）一行中'))
    if [digest(before),digest(after)]!=limits['superscript']:raise ValueError(before)
    return book.replace(before,after,1)

def reader(book):
    return r"""\setcounter{chapter}{2}
\markboth{第二章}{齐次素谱}
\head{第二章\quad 例（2.4.3）}
\src{第二卷，29}
""" + between(book,EX,NEXT) + r"""
\clearpage
\renewcommand{\newscope}{IV-21}
\setcounter{chapter}{3}
\chapter{概形与概形态射的局部研究}
\setcounter{section}{21}
\setcounter{subsection}{10}
\src{第四分册，302—333}
""" + between(book,START,END)
