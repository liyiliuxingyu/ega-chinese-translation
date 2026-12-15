"""III 7.4.6. A supplementary proof under the homology bound."""
from delta import apply


def revise(book):
    return apply(book,'r209')


def reader(book):
    i=book.index(r'\egas{7.4.6}{命题}\hypertarget{cov:3:7.4.6}')
    body=book[i:book.index('% end r209',i)]
    assert body.count(r'\egas{')==1 and body.count(r'\tag{')==3
    assert body.count(r'\hypertarget{r209:step')==6
    return r"""\setcounter{chapter}{3}
\renewcommand{\newscope}{III-2}
\markboth{第三章第二分册}{同调函子的可表性}
\raggedbottom
\noindent{\small 第三章第二分册原印页眉\quad
\hyperlink{orig:III.2:56}{56}\enspace\hyperlink{orig:III.2:57}{57}
\quad 连续页码 188、189}\par
\subsection*{同调函子的可表性}
\noindent\textbf{译者导读。}本段考虑交换诺特环 $A$ 上的平坦模复形
$P_\bullet$，记 $T_p(M)=\mathrm H_p(P_\bullet\otimes_A M)$。
（7.4.4）允许两种假设。第一种假设各 $P_i$ 有限型。
第二种假设各 $\mathrm H_i(P_\bullet)$ 有限型且在充分低的次数为零。
（7.4.2）的三个等价条件之一是 $T_p$ 左正合，另一条件是
$\Coker(d_{p+1})$ 平坦。以下保留原证明，并对第二种假设单列补证。
\par\smallskip\hypertarget{orig:III.2:56}{}
""" + body
