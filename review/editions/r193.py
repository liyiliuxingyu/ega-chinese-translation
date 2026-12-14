"""IV 16.3 and the author's corrections on immersions and signs."""
from delta import apply
import re


def revise(book):
    return apply(book,'r193')


def reader(book):
    i=book.index(r'\subsection{预概形态射的基本微分不变量}')
    body=book[i:book.index('% EGA IV.4，物理15–18页',i)]
    assert body.count(r'\egas{')==5 and body.count(r'\egap{')==4
    assert body.count(r'\tag{')==4
    body=body.replace(r'\subsection{预概形态射的基本微分不变量}\label{toc:iv4:5}',r'\subsection*{16.3\quad 预概形态射的基本微分不变量}')
    body=re.sub(r'\\ega(?:p\{(16\.3\.\d+)\}|s\{(16\.3\.\d+)\}\{[^{}]*\})',
                lambda m:m[0]+r'\hypertarget{r193:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.3\.\d+)\}',lambda m:r'\hyperlink{r193:'+m[1]+'}',body)
    a=book.index(r'\errIII{10}')
    note=book[a:book.index(r'\errIII{11}',a)].replace(r'\errIII{10}',r'\hypertarget{errIII:10}{}')
    note=note.replace(r'\cmt{C3-A02}',r'\transnote')
    a=book.index(r'\Corr{11}{$0_{\mathrm{IV}}$，20.2.1}')
    signs=book[a:book.index(r'\Corr{14}',a)]
    signs=re.sub(r'\\Corr\{(1[123])\}\{(.+?)\}\\hypertarget',r'\\par\\medskip\\noindent\\textbf{第 \1 项（\2）}\\quad\\hypertarget',signs)
    signs=signs.replace(r'\OrigPage{348}',r'\hypertarget{orig:IV4:348}{}')
    body+=r"""\par\medskip\Needspace{9\baselineskip}
\noindent\textbf{勘误与增补清单二 B 第 10 项（第三章第二分册第 88 页）}\par
"""+note+r"""\par\medskip\Needspace{9\baselineskip}
\hypertarget{orig:IV4:347}{}
\noindent\textbf{勘误与增补清单三 B（第四章第四分册第 347、348 页节选）}\par
"""+signs
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{基本微分不变量}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in (14,15,16,347,348))+r"""}\par
\hypertarget{orig:IV4:14}{}
""" + body
