"""第四章第四分册参考书目、记号索引、术语索引与原目录。"""
from delta import apply


def revise(book):
    return apply(book, 'r974')


def reader(book):
    start = book.index('% BEGIN section21-backmatter-a-body.tex')
    end = book.index('% BEGIN A.tex', start)
    body = book[start:end]
    # 16.7 的目录标题含花括号。只在抽印本将其提出，供抽印工具识别卷外的引用。
    title = r'$\mathscr P^n_{X/S}(\mathscr F)$'
    body = body.replace(r'\hyperref[toc:iv4:9]{' + title + '}',
                        r'\hyperref[toc:iv4:9]{\IVlongtitle}')
    return r"""
\let\cleardoublepage\clearpage
\raggedbottom
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\setcounter{chapter}{4}
\markboth{第四章第四分册}{第四章第四分册}
\def\IVIndexStandalone{}
\def\IVTermsStandalone{}
\def\IVlongtitle{""" + title + '}\n' + body
