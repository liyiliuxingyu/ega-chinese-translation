"""第四章第四分册原页、条目、图式、索引和清单三联检。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r990')


def reader(book):
    a = book.index('% BEGIN section16-body.tex')
    b = book.index('% END B45.tex', a)
    scope = book[a:book.index(r'\endgroup', b)+len(r'\endgroup')]
    # 条目和索引的目标由 TeX 宏按分节生成。保留本册内这些链接，册外互引只保留所印文字。
    targets = set(re.findall(r'\\hypertarget\{([^{}]+)\}', scope))
    labels = set(re.findall(r'\\label\{([^{}]+)\}', scope))
    parts = re.split(r'\\renewcommand\{\\newscope\}\{([^{}]+)\}', scope)
    for name, block in zip(parts[1::2], parts[2::2]):
        targets.update('new:'+name+':'+num for num in re.findall(r'\\ega[ps]\{([\d.]+)\}', block))

    def keep(m):
        key, label = m.groups()
        if label:
            return m[0] if label in labels else ''
        if key in targets or key == 'new:IV-#1:#2':
            return r'\ivFourLink{'+key+'}'
        return ''

    return r"""\let\cleardoublepage\clearpage
\let\ivFourLink\hyperlink
\raggedbottom
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\setcounter{chapter}{4}
""" + re.sub(r'\\(?:hyperlink\{([^{}]+)\}|hyperref\[([^\]]+)\])(?=\{)', keep, scope) + '\n'
