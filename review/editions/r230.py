"""EGA III.2, list 2 A through the corrections to the first volume's index."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r230')
    i = s.index('% begin r230')
    part = s[i:s.index('% end r230', i)]
    pages = part.split(r'\hypertarget{orig:III.2:86}{}')
    assert [t.count(r'\typo{') for t in pages] == [27, 1]
    assert part.count(r'\hypertarget{orig:III.2:') == 2
    for key in re.findall(r'\\hypertarget\{(err[^}]+)\}', part):
        assert s.count(r'\hypertarget{'+key+'}{}') == 1
        assert r'\hyperlink{'+key+'}' in s[:i], key
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            a = s.index('% BEGIN text/'+('ch1' if chapter == '1' else 'introduction')+'.tex')
            b = s.index('% BEGIN text/'+('ch2' if chapter == '1' else 'ch0_08_13')+'.tex')
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[a:b]), key
        else:
            assert r'\hypertarget{'+key+'}{}' in s, key
    return s


def reader(book):
    i = book.index('% begin r230')
    body = book[i:book.index('% end r230', i)].strip()+'\n'
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
"""+body
