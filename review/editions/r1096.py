"""正交群与主齐性纤维丛。"""
from delta import apply
import re

def revise(book):
    return apply(book,'r1096')

def reader(book):
    a=book.index(r'\egas{16.12}{评注}')
    b=book.index(r'% end r622',a)
    body=book[a:b].strip()
    assert body.count(r'\begingroup')==body.count(r'\endgroup')
    assert len(re.findall(r'\\ega[sp]\{',body))==1
    nums=set(re.findall(r'\\ega[sp]\{([\d.]+)\}',body))
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
           lambda m:m[0]+r'\hypertarget{r1096:row:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:V-Q:([\d.]+)\}',
           lambda m:r'\hyperlink{r1096:row:'+m[1]+'}' if m[1] in nums | {'16.11'} else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-Q}
\markboth{第五章　光滑二次型}{正交群与主齐性纤维丛}
\source{法稿第 169、170 页，第 25 号稿第 183、184 面，合订英译第 84 页。16.12，另录前文所引公式和命题}
\begingroup
\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}
\def\Spec{\operatorname{Spec}}
\noindent\textbf{前文节录。}
\begin{equation}
 \Isom(E_0,E)\longrightarrow\Qsp(E)^*
 \tag{$**$}\label{eq:V-Q:starstar}
\end{equation}
\egas{16.11}{命题}\hypertarget{r1096:row:16.11}{}
用上面的记号（须重述），态射（\hyperref[eq:V-Q:starstar]{$**$}）\emph{忠实平坦}。
\medskip

""" + body + '\n' + r'\endgroup' + '\n'
