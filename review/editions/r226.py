"""EGA III.2, tables following 7.9 and the intervening blank verso."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r226')
    i = s.index('% begin r226')
    part = s[i:s.index('% end r226', i)]
    table = re.findall(r'\\endhead\n(.*?)\\bottomrule', part, re.S)
    assert [t.count(' & ') for t in table] == [16, 14, 22]
    assert [t.count(r'\hyperlink{') for t in table] == [19, 16, 22]
    for k in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        assert s.count(r'\hypertarget{'+k+'}{}') == 1, k
    for k, label in re.findall(r'\\hyperlink\{([^}]+)\}\{([^}]+)\}', ''.join(table[:2])):
        assert k.split(':')[-1] == label
    for k, label in re.findall(r'\\hyperlink\{(heading:3:[^}]+)\}\{(\d+)\}', table[2]):
        i = s.index(r'\hypertarget{'+k+'}{}')
        assert re.findall(r'\\hypertarget\{orig:III\.2:(\d+)\}', s[:i])[-1] == label
    return s


def reader(book):
    i = book.index('% begin r226')
    body = book[i:book.index('% end r226', i)].strip()+'\n'
    assert body.count(r'\hypertarget{orig:III.2:') == 4
    assert body.count(r'\begin{longtable}') == 3
    body = body.replace('链接跳至相应正文。', '单排只留表间链接。')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\renewcommand{\newscope}{III-2}
"""+body
