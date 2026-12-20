"""IV.3, 15.6.10–15.6.10."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r702')
    a = s.index('% begin r702')
    part = s[a:s.index('% end r702', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['15.6.10']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == []
    assert re.findall(r'\\hypertarget\{orig:IV\.3:(\d+)\}', part) == ['242']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '2': ('% BEGIN text/ch2.tex', '% END text/ch2.tex'),
    }
    section = s[s.index(r'\renewcommand{\newscope}{IV-13-15}'):s.index(r'\renewcommand{\newscope}{IV-16}')]
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            x, y = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(x):s.index(y)]), key
        elif key.startswith('new:0-IV:'):
            i = s.index(r'\renewcommand{\newscope}{0-IV}')
            j = s.index(r'\renewcommand{\newscope}{IV-1}', i)
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', s[i:j]), key
        elif key.startswith('new:IV-13-15:'):
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', section), key
        elif key.startswith('new:IV-'):
            _, group, n = key.split(':')
            start = s.index(r'\renewcommand{\newscope}{'+group+'}')
            end = s.index(r'\renewcommand{\newscope}', start+1)
            while s.startswith(r'\renewcommand{\newscope}{'+group+'}',end):
                end = s.index(r'\renewcommand{\newscope}',end+1)
            assert re.search(r'\\ega[ps]\{'+re.escape(n)+r'\}', s[start:end]), key
        elif key.startswith('errIII:'):
            assert s.count(r'\errIII{'+key.split(':')[-1]+'}') == 1, key
        else:
            assert s.count(r'\hypertarget{'+key+'}{}') == 1, key
    a = s.index('% begin r658')
    fixed = s[a:s.index('% end r658', a)]
    assert fixed.count(r'\transnote{先用（\hyperlink{new:IV-11:11.1.1}') == 1
    assert '其中 $f$ 显然在 $X_2$ 的每一点普遍开，特别在' in fixed
    return s


def reader(book):
    a = book.index('% begin r702')
    body = book[a:book.index('% end r702', a)].strip()
    for k in ['（ii）考虑', '（iii）在第 VI 章']:
        assert body.count(k) == 1
        body = body.replace(k, r'\clearpage ' + k)
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r702:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{15}
\setcounter{subsection}{6}
\markboth{第四卷第三分册}{普遍开态射的纤维研究}
\source{第四卷第三分册，文件第 240 至 241 页，原印第 241 至 242 页}
\hypertarget{orig:IV.3:241}{}
"""+body.replace(r'\hyperlink{new:IV-13-15:',r'\hyperlink{r702:four:')+'\n'
