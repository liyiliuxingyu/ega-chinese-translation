"""IV 20.6.1–4 and errata III B 51–52. Relative meromorphic sections."""
from delta import apply
import re


def revise(book):
    return apply(book,'r177')


def reader(book):
    i=book.index(r'\subsection{相对亚纯函数}\label{toc:iv4:62}')
    body=book[i:book.index(r'\egas{20.6.5}',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==3
    body=body.replace(r'\subsection{相对亚纯函数}\label{toc:iv4:62}',r'\subsection*{20.6\quad 相对亚纯函数}')
    body=re.sub(r'\\ega(?:p\{(20\.6\.[12])\}|s\{(20\.6\.[34])\}\{[^{}]*\})',
                lambda m:m[0]+r'\hypertarget{r177:'+(m[1] or m[2])+'}{}',body)
    a=book.index(r'\Corr{51}{IV，20.6.2}')
    notes=book[a:book.index(r'\Corr{53}{IV，21.4}',a)]
    notes=re.sub(r'\\Corr\{(5[12])\}\{(IV，20\.6\.[24])\}',r'\\par\\medskip\\noindent\\textbf{第 \1 项（\2）}\\quad ',notes)
    body+=r"""\par\medskip\Needspace{10\baselineskip}
\hypertarget{orig:IV4:358}{}
\noindent\textbf{勘误与增补清单三 B（原印第 358 页节选）}\par
"""+notes
    body=re.sub(r'\\hyperlink\{new:IV-20:(20\.6\.[1-4])\}',lambda m:r'\hyperlink{r177:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{相对亚纯函数与截面}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in (252,253,358))+r"""}\par
""" + body
