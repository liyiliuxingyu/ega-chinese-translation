"""IV.3, 255–255."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r738')
    a = s.index('% begin r738')
    part = s[a:s.index('% end r738', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == []
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == []
    assert re.findall(r'\\hypertarget\{orig:IV\.3:(\d+)\}', part) == ['255']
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
    rows = [x for x in part.splitlines() if x.count(' & ')==2]
    assert len(rows)==23
    expected = [179,183,187,188,190,194,199,200,202,204,209,216,223,223,226,228,229,231,236,242,249,250,251]
    pending = ['13.3','§14','14.1','14.2','14.3','14.4','14.5']
    actual = []
    for row,n in zip(rows,expected):
        key,title,page = row.split(' & ')
        page=page.rstrip('*\\')
        dest = 'heading:IV:'+key.lstrip('§') if key else 'heading:IV.3:'+str(n)
        if not title.startswith(r'\hyperlink'):
            actual.append(key)
            assert page==str(n)
        else:
            assert title.startswith(r'\hyperlink{'+dest+'}')
            assert page == r'\hyperlink{orig:IV.3:'+str(n)+'}{'+str(n)+'}'
    assert actual==pending
    assert r'\hyperlink{orig:IV.3:255}{255}' in s
    assert r'原稿于 1964 年 11 月 15 日收到。' in part
    assert s.count(r'\hypertarget{orig:IV.3:255}{}')==1
    return s


def reader(book):
    a = book.index('% begin r738')
    body = book[a:book.index('% end r738', a)].strip()
    a = book.index(r'\begin{longtable}',book.index('% begin r734'))
    b = book.index(r'\endhead',a)+len(r'\endhead')
    body = (r'\egasection{原目录（续）}'+'\n'+
            r'\src{\hyperlink{orig:IV.3:255}{255}}'+'\n'+r'\small'+'\n'+book[a:b]+'\n'+body)
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r738:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{15}
\setcounter{subsection}{7}
\markboth{第四卷第三分册}{原目录（续）}
\source{第四卷第三分册，文件第 254 页，原印第 255 页}
"""+body.replace(r'\hyperlink{new:IV-13-15:',r'\hyperlink{r738:four:')+'\n'
