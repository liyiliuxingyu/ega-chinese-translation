"""IV.3, 249–250."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r726')
    a = s.index('% begin r726')
    part = s[a:s.index('% end r726', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == []
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == []
    assert re.findall(r'\\hypertarget\{orig:IV\.3:(\d+)\}', part) == ['249', '250']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {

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
    for n in ('39', '40'):
        assert s.count(r'\hypertarget{bib:IV.3:'+n+'}{}') == 1
    assert part.count(r' & \hyperlink{new:IV-') == 11
    for n in ('249', '250'):
        for k in ('orig:IV.3:', 'heading:IV.3:'):
            assert s.count(r'\hypertarget{'+k+n+'}{}') == 1
            assert r'\hyperlink{'+k+n+'}' in s
    return s


def reader(book):
    a = book.index('% begin r726')
    body = book[a:book.index('% end r726', a)].strip()
    body = body.replace(r'\head{第四章第三分册书末资料}', '')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r726:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{15}
\setcounter{subsection}{7}
\markboth{第四卷第三分册}{参考书目与记号索引}
\source{第四卷第三分册，文件第 248 至 249 页，原印第 249 至 250 页}
"""+body.replace(r'\hyperlink{new:IV-13-15:',r'\hyperlink{r726:four:')+'\n'
