"""第四卷第二分册书目续表与记号索引"""
from collections import Counter
import re
from delta import apply


def revise(book):
    s = apply(book, 'r566')
    start = s.index('% begin r566')
    part = s[start:s.index('% end r566', start)]
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['224', '225']
    ht = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', s))
    for scope, group in re.findall(
            r'\\renewcommand\{\\newscope\}\{([\w-]+)\}([\s\S]*?)(?=\\renewcommand\{\\newscope\}|\Z)', s):
        for n in re.findall(r'\\ega[ps]\{([\d.]+)\}', group):
            ht['new:'+scope+':'+n] += 1
    for key in re.findall(r'\\hyper(?:link|target)\{([^{}]+)\}', part):
        assert ht[key] == 1, (key, ht[key])
    for key in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+key+'}') == 1, key
    assert re.findall(r'\\makebox\[2\.8em\]\[l\]\{\[(\d+)\]\}', part) == ['33','34','35','36','37','38']
    assert part.count(' & ') == 23
    assert part.count(r'\hyperlink{new:IV-') == 23
    assert s.count(r'\hypertarget{err3a:iv2:b36back}{}') == 1
    return s


def reader(book):
    a = book.index('% begin r566')
    body = book[a:book.index('% end r566', a)].strip()
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{4}
\markboth{第四卷第二分册书目续表与记号索引}{第四卷第二分册书目续表与记号索引}
"""+body+'\n'
