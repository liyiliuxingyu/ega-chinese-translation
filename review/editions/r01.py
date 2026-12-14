"""R01. Only edit the verified, unique I.2.5.3–3.3.15 interval in memory."""
import re

START = r"\egapar{2.5.3}"
STOP = "% END chapters/ch1_s3_3.tex"

def interval(book):
    i = book.index(START, book.index(r"\section{预概形与预概形态射}"))
    return i, book.index(STOP, i)

def revise(book):
    i, j = interval(book)
    part = book[i:j]
    def change(old, new):
        nonlocal part
        if part.count(old) != 1:
            raise ValueError("R01 定位失败或内容已经订正 " + old[:50])
        part = part.replace(old,new)

    change(r"复合态射 $X'\to X\to S$", r"复合态射 $X'\xrightarrow{v} X\to S$")
    change(r'''\transnote{本条首句原文将 $X$ 排作“un $S$-morphisme”；依（\hyperlink{para:1:2.5.1}{2.5.1}）及本句的结构态射，
应为“un $S$-préschéma”，此处明确按后者译出。}''',
           r'''\footnote{\textbf{作者勘误（清单二 A）} 本句初印作“$S$-态射”，据第三卷第二分册累计第217页改为“$S$-预概形”。}''')
    change(r'若 $X=\Spec(A)$、$Y=\Spec(B)$，则',r'立即可见，若 $X=\Spec(A)$、$Y=\Spec(B)$，则')
    change(r'是从'+'\n'+r'$T$ 到 $Z$ 的 $S$-态射集合，到由一个 $S$-态射 $T\to X$ 和一个 $S$-态射 $T\to Y$'+'\n'+r'组成的有序对的集合的双射，换言之，给出双射',
           r'把从 $T$ 到 $Z$ 的全体 $S$-态射所成的集合'+'\n'+r'双射到所有有序对所成的集合，其中每一对由一个 $S$-态射 $T\to X$ 和一个 $S$-态射 $T\to Y$ 组成，换言之，给出双射')
    change(r'两个 $S$-预概形的积在唯一的 $S$-同构意义下唯一。',r'两个 $S$-预概形的积在相差唯一一个 $S$-同构的意义下是唯一的。')
    change(r'$f(T)\subset p^{-1}(U)\cap q^{-1}(V)$，断言得证。',r'''\[
f(T)\subset p^{-1}(U)\cap q^{-1}(V)=W,
\]
断言得证。''')
    change('上的限制相同，即可完成证明。',r'上的限制相同，即可完成（\hyperlink{para:1:3.2.6.2}{3.2.6.2}）的证明。')
    change('其底空间的开覆盖 $(Z_i)$，及对每个 $i$ 的一个同构', '其底空间的开覆盖 $(Z_i)$，以及对每个 $i$ 从诱导预概形 $Z_i$ 出发的同构')
    change(r'$p_j^{-1}(U_\alpha)\cap q_j^{-1}(V_\lambda)=W_{ji}$。', r'''$p_j^{-1}(U_\alpha)\cap q_j^{-1}(V_\lambda)=W_{ji}$。%
\transnote{这里的等号指同一开子预概形。按（\hyperlink{para:1:3.2.6.1}{3.2.6.1}）的构造，$W_{ji}$ 就是第 $j$ 块中两个投影分别落入 $U_\alpha\cap U_\beta$ 和 $V_\lambda\cap V_\mu$ 的开集，带诱导结构。若只知道两个对象抽象地同构，尚不能推出它们在同一空间中相等。}''')
    change(r'这直接由（\hyperlink{para:1:3.2.6.3}{3.2.6.3}）得到。',r'''这直接由（\hyperlink{para:1:3.2.6.3}{3.2.6.3}）得到。
% R01 ADDENDUM
\par\smallskip\noindent\hypertarget{para:1:3.2.9}{}\textbf{作者增补}\quad
见第二卷原印第221页清单一所补的\hyperlink{errata:I:3.2.9}{（3.2.9）}及其所引的\hyperlink{errata:I:1.8.1}{（1.8.1）}。
% R01 END ADDENDUM''')
    change(r'$S$-对象与 $S$-态射的概念。',r'''$S$-对象与 $S$-态射的概念。%
\transnote{若把（\hyperlink{para:1:3.3.10}{3.3.10}）末句关于和的断言也包括在内，就须限制这里的概括。例如在带基点的有限集范畴中，令 $S=X=Y$ 为单点集，$S'$ 为带基点的二元集。沿唯一的 $S'\to S$ 拉回，$X$ 与 $Y$ 的和的逆像是 $S'$。反之，各自的逆像都是 $1_{S'}$，二者在 $S'$ 上的和由两份 $S'$ 只粘合基点而成，有三个元素，结构映射折回 $S'$。两者不同构。预概形的情形另有（\hyperlink{para:1:3.2.8}{3.2.8}）为据。}''')
    change(r'f\times g"', r'f\times 1"')
    change(r"""X'\times Y'\arrow[r,"f'\times g'"]""",r"""X'\times Y\arrow[r,"f'\times 1"]""")
    change(r"X''\times Y''\arrow[d]",r"X''\times Y\arrow[d]")
    change(r'任意有限个 $n$ 个 $S$-预概形的积。',r'$n$ 个 $S$-预概形的积，其中 $n$ 为任意有限数。')
    change(r"X_{(S')}\to Y_{(S')}$，",r"""X_{(S')}\to Y_{(S')}$%
\footnote{\textbf{作者勘误（清单二 A）} 初印的目标为 $Y_{(S)}$，据第三卷第二分册累计第217页补撇。}，""")
    change(r"Y_{(S')}\arrow[l]\arrow[d]",r"""Y_{(S')}\arrow[l,"\psi_{(S')}"']\arrow[d]""")
    change(r"""$f_{(S')}\colon X_{(S')}\to Y_{(S')}$ 是单态射。""",r"""\[
 f_{(S')}\colon X_{(S')}\longrightarrow Y_{(S')}
\]
是单态射。%
\transnote{目标照初印。若沿用本条首句 $f\colon X\to X'$，则目标应为 $X'_{(S')}$。取另一个因子的态射为 $1_{S'}$，即得结论。}""")
    change('正文明确采用这一方向，而不是把环同态与预概形态射的方向混同。','此处取基为 $\\Spec(\\mathbf Z)$，将 $\\Spec(\\mathbf Z[T])$ 沿 $X\\to\\Spec(\\mathbf Z)$ 拉回即可看出。')
    markers = [(104,START),(105,'若对于每个 $S$-预概形 $T$'),(106,'只须将（'),(107,r'\egapar{3.2.6.3}'),
               (108,'依上述结果，各积'),(109,'注意到 $(X_1'),(110,'由泛映射问题的解的唯一性'),(111,'因此，对于基预概形的每个扩张')]
    for page, phrase in markers:
        change(phrase, '%% EGA I | 原印 %d | 文件页 %d\n%s' % (page,page-1,phrase))
    return book[:i] + part + book[j:]

def reader(book):
    i,j=interval(book)
    part = book[book.rindex('% EGA I | 原印 104',0,i):j]
    add = next(s for s in book.splitlines() if s.startswith(r'\erritem{3.2.9}'))
    part = part[:part.index('% R01 ADDENDUM')] + r"""
\par\Needspace{6\baselineskip}\smallskip\noindent\textbf{作者增补（第二卷，清单一，第221页）}
""" + add + '\n' + part[part.index('% R01 END ADDENDUM'):]
    return (r"""\setcounter{chapter}{1}
\setcounter{section}{2}
\markboth{第一章\quad 概形的语言}{预概形的积}
\begin{center}
{\Large\bfseries 预概形的积}\par\medskip
第一章\quad 原印第104至111页\quad 译校稿 R01\\
\small （2.5.3）至（3.3.15），附清单一增补
\end{center}
\noindent\textbf{2.5\quad 续}\par
""" + part)
