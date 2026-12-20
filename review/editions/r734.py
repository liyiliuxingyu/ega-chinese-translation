"""IV.3, 253–254."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r734')
    a = s.index('% begin r734')
    part = s[a:s.index('% end r734', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == []
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == []
    assert re.findall(r'\\hypertarget\{orig:IV\.3:(\d+)\}', part) == ['253', '254']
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
    pg = re.findall(r'\\hyperlink\{orig:IV\.3:(\d+)\}\{(\d+)\}',part)
    assert r'\egasection{原目录}\hypertarget{heading:IV.3:253}{}\hypertarget{orig:IV.3:253}{}' in part
    expected = [253,254,5,5,5,7,12,17,19,25,27,28,34,36,41,43,49,52,54,54,56,60,62,67,71,76,83,88,95,95,97,101,101,104,107,109,110,112,114,116,117,119,132,143,150,154,157,159,160,170,173,173,174]
    assert pg == [(str(n),str(n)) for n in expected]
    hh = re.findall(r'\\hyperlink\{(heading:IV:[^}]+)\}',part)
    assert len(hh)==len(set(hh))==51
    assert part.split(r'\hypertarget{orig:IV.3:254}{}')[0].count(r'\hyperlink{heading:IV:')==20
    for k,n in zip(hh,expected[2:]):
        token=r'\hypertarget{'+k+'}{}'
        pos=s.index(token)+len(token)
        target=r'\hypertarget{orig:IV.3:'+str(n)+'}{}'
        assert s.startswith(target,pos) or s.rfind(target,0,pos)==s.rfind(r'\hypertarget{orig:IV.3:',0,pos),k
    return s


def reader(book):
    a = book.index('% begin r734')
    body = book[a:book.index('% end r734', a)].strip()
    body += '\n'+r'\bottomrule\end{longtable}'+'\n'
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r734:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{15}
\setcounter{subsection}{7}
\markboth{第四卷第三分册}{原目录}
\source{第四卷第三分册，文件第 252 至 253 页，原印第 253 至 254 页}
"""+body.replace(r'\hyperlink{new:IV-13-15:',r'\hyperlink{r734:four:')+'\n'
