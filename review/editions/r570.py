"""第四卷第二分册术语索引"""
from collections import Counter
import re
from delta import apply


def revise(book):
    s = apply(book, 'r570')
    start = s.index('% begin r570')
    part = s[start:s.index('% end r570', start)]
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['226', '227', '228']
    ht = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', s))
    for scope, group in re.findall(
            r'\\renewcommand\{\\newscope\}\{([\w-]+)\}([\s\S]*?)(?=\\renewcommand\{\\newscope\}|\Z)', s):
        for n in re.findall(r'\\ega[ps]\{([\d.]+)\}', group):
            ht['new:'+scope+':'+n] += 1
    for key in re.findall(r'\\hyper(?:link|target)\{([^{}]+)\}', part):
        assert ht[key] == 1, (key, ht[key])
    for key in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+key+'}') == 1, key
    assert part.count(' & ')==110
    assert part.count(r'\hyperlink{new:IV-')==112
    items = re.findall(r' & \\hyperlink\{(new:IV-.*?)}', part)
    assert len(items)==109 and len(set(items))==54
    return s


def reader(book):
    a = book.index('% begin r570')
    body = book[a:book.index('% end r570', a)].strip()
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{4}
\markboth{第四卷第二分册术语索引}{第四卷第二分册术语索引}
"""+body+'\n'
