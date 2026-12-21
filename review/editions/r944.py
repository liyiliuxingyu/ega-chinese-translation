"""第三卷第一分册上同调、换底及分次模的十四处式号引文。"""
from delta import apply


def revise(book):
    return apply(book, 'r944')


def reader(book):
    def eq(num):
        i = book.index(r'\tag{' + num + '}')
        start = book.rindex(r'\begin{equation}', 0, i)
        end = book.index(r'\end{equation}', i) + len(r'\end{equation}')
        return book[start:end]

    rows = [
        ('12.1.3.1', '0', 'III 第一分册第 50 页', '（1.3.3）和（1.4.15）的证明都用到上同调的函子性。'),
        ('12.1.4.2', '0', '同册第 52 页', '（1.4.15）证明中把覆盖上的同态和层上同调中的同态相比较。'),
        ('12.2.5.1', '0', '同册第 58 页', '（1.3.4）和（1.4.15）用从迭代像到复合像的同态。'),
        ('12.2.5.2', '0', '同册第 58 页', '（1.4.14）和（1.4.15）用从复合像到迭代像的同态。'),
        ('4.4.3.2', '0', 'I 第 43 页', r"（1.4.15）证明中以 $v'$ 所诱导的伴随单位开始构造换底同态。"),
        ('4.5.13.2', 'II', 'II 第 88 页', '（1.4.8）引用的是张量幂使连接同态的值消失的等式。'),
        ('8.14.5.1', 'II', 'II 第 198 页', r'（2.3.1）中的同态为 $\alpha_n$。'),
        ('8.14.13.1', 'II', 'II 第 202 页', '（2.3.4）的证明在分次分量上用到下列向左的典范同构。'),
        ('8.14.13.4', 'II', '同页', '（2.3.1）原文用此式号指图。此式只是下面三角图的底边。'),
        ('8.14.13.5', 'II', '同页', '同条译注并列指出整个图的式号，原印引文仍照录。'),
    ]
    out = [r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{3}
\markboth{第 III 章　凝聚层的上同调研究}{译校附表　公式引文}
\noindent\textbf{译校附表　上同调及换底的引文}\par
\smallskip
\noindent 本表列出十四处引文所指的十个公式。说明由译者撰写，另行从译稿取出带号公式。第三卷独立排印时仍保留跨卷式号。\par\medskip
"""]
    for i, (num, chapter, loc, note) in enumerate(rows):
        if i == 5:
            out.append(r'\clearpage\noindent\textbf{译校附表　可逆模的截面及分次模的引文}\par\medskip')
        link = (r'\hyperlink{coh:0:' + num + '}' if i < 4 else
                r'\hyperref[eq:' + ('0' if i == 4 else '2') + ':' + num + ']')
        out += [r'\noindent\textbf{' + loc + '}（' + chapter + '，' + link + '{' + num + '}）' + note + r'\par',
                eq(num)]
    return '\n'.join(out) + '\n'
