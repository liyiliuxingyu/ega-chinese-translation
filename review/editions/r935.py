"""EGA V-H. Outline and accompanying letter, with editorial readings."""
from delta import apply


def revise(book):
    return apply(book, 'r935')


def reader(book):
    a = book.index(r'\renewcommand{\newscope}{V-H}')
    b = book.index(r'% BEGIN continuations/v18_batch088.tex', a)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    titles = [line for line in book[a:].splitlines() if r'\hypertarget{heading:VH:' in line]
    if len(titles) != 15:
        raise ValueError('Expected fifteen V-H headings')
    rows = [
        "F3，馆藏 25 第 5 页，馆藏 24 第 5 页，E、P 第 4 页。",
        "F7，馆藏 25 第 9 页，馆藏 24 第 10 页，E、P 第 6 页。",
        "F14，馆藏 25 第 16 页，馆藏 24 第 20 页，E、P 第 12 页。",
        "F17，馆藏 25 第 19 页，馆藏 24 第 22 页，E、P 第 13 页。",
        "F21，馆藏 25 第 23 页，馆藏 24 第 26 页，E、P 第 16 页。",
        "F24，馆藏 25 第 26 页，馆藏 24 第 31 页，E、P 第 18 页。",
        "F26，馆藏 25 第 28 页，馆藏 24 第 32 页，E、P 第 18、19 页。",
        "F30，馆藏 25 第 32 页，馆藏 24 第 37 页，E、P 第 21 页。",
        "F53，馆藏 25 第 56 页，馆藏 24 第 64 页，E、P 第 36 页。",
        "F56，馆藏 25 第 59 页，馆藏 24 第 67 页，E、P 第 38 页。",
        "F60，馆藏 25 第 63 页，馆藏 24 第 72 页，E、P 第 41 页。",
        "F64，馆藏 25 第 67 页，E、P 第 43 页。",
        "F74，馆藏 25 第 76 页，E、P 第 49 页。",
        "F83，馆藏 25 第 85 页，E、P 第 53 页。",
        "F90，馆藏 25 第 92 页，E、P 第 59 页。",
    ]
    proof = [head, book[a:b]]
    proof.append(r'\begingroup\let\VHProofNeedspace\Needspace'
                 r'\renewcommand{\Needspace}[1]{\VHProofNeedspace{6\baselineskip}}')
    for i, (label, text) in enumerate(zip(titles, rows)):
        if i % 8 == 0:
            proof.append(r'\clearpage\noindent\textbf{译者附表\quad 拟目所指的正文目题}' +
                         ('（续）' if i else '') + r'\par\smallskip')
            proof.append(r'\noindent 本表仅供独立校样对读。F、E、P 分别指旧法稿、合编英本与单行英本，页数均依文件次序。\par')
        proof.extend([label, r'\noindent ' + text + r'\par'])
    proof.append(r'\medskip\noindent 返回\hyperlink{note:VH:plan}{拟目}。\endgroup')
    return '\n'.join(proof)
