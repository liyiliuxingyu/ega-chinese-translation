"""Third volume, first fascicle. The archive leaf and Chapter 0, section 8."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r77')


def reader(book):
    def part(a, b):
        i = book.index(a)
        return book[i:book.index(b, i)].strip() + '\n'

    leaf = part('% BEGIN digital-leaf-III-1.tex', '% END digital-leaf-III-1.tex')
    body = part('% BEGIN text/ch0_08_13.tex', '% ---- END c0_s08.tex ----')
    bib = part(r'\chapter{第三卷第一部分参考文献（续）}', r'\chapter{第三卷第一部分术语索引}')
    bib = bib[bib.index(r'\hypertarget'):]
    err = part(r'\hypertarget{errata3:0:8.1.11}', r'\Typo{$0_{\mathrm{III}}$，\hyperlink{para:0:9.1.2}')
    err = err.replace(r'\Typo{', r'\textbf{').replace('para:0:8.1.11', 'rep:0:8.1.11').replace('}}第8', '}}　 第8')
    back = part(r'\chapter{第三卷第一部分记号索引}', r'\chapter{第三卷第一部分原著目录}')
    notation = part(r'\newcommand{\notationitem}', r'\notationitem{$Z_k(E_r^{pq})')
    terms = [s for s in back.splitlines() if s.startswith(r'\newcommand{\termitem}') or
             (r'\termitem{' in s and r'\hyperlink{rep:0:8.' in s)]
    toc = part(r'\chapter{第三卷第一部分原著目录}', '% ---- END original_toc.tex ----')
    toc = toc.replace(r'\chapter{', r'\chapter*{', 1)
    assert body.count(r'\begin{tikzcd}') == 6 and body.count(r'\tag{') == 10
    assert body.count(r'\egapar{') == 17 and body.count(r'\egastatement{') == 2
    assert len(terms) == 10 and notation.count(r'\notationitem{') == 3
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\markboth{第三卷第一分册}{档案与版权说明}
""" + leaf + r"""
\clearpage
\setcounter{chapter}{0}
\markboth{第 0 章　预备知识（续）}{第 8 节　可表函子}
""" + body + r"""
\clearpage
\markboth{第三卷第一分册}{书目与作者勘误}
\noindent\textbf{第三卷第一分册参考文献（续）}\par\medskip
""" + bib + r"""
\bigskip
\noindent\textbf{作者勘误。}第四章第四分册原印第 345 页，清单三 A 节选。\par\smallskip
\noindent """ + err + r"""
\clearpage
\markboth{第三卷第一分册}{记号索引与术语索引节选}
\begingroup\small
\noindent\textbf{记号索引（第 8 节相关各项）}\hypertarget{orig:III.1:162}{}\par
""" + notation + r"""
\bigskip
\noindent\textbf{术语索引（第 8 节相关各项）}\hypertarget{orig:III.1:163}{}\par
""" + '\n'.join(terms) + r"""
\endgroup
\clearpage
\markboth{第三卷第一分册}{原著目录}
""" + toc
