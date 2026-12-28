"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1369')


def reader(book):
    a = book.index(r'\hypertarget{err3a:0iv:16.2.2.2}')
    b = book.index(r'\hypertarget{err3a:0iv:23.1.3}', a)
    c = book.index(r'\Corr{5}{$0_', b)
    d = book.index(r'\Corr{17}', c)
    typ = book[a:book.index('\n', b)].strip()
    change = book[c:d].strip()
    keys = re.findall(r'\\hypertarget\{(err3a:0iv:[\d.]+|err3b:\d+)\}', typ + change)
    if len(keys) != len(set(keys)) or len(keys) != 25:
        raise ValueError('清单三的二十五项')
    body = book[book.index('% BEGIN continuations/v28_ch0_14_15a.tex'):book.index('% END continuations/iv0_23_2.tex')]
    body += book[book.index('% BEGIN continuations/v28_iv1_intro_1_2.tex'):book.index('% END continuations/v28_iv1_10.tex')]
    pieces = re.split(r'\\hypertarget\{orig:IV\.1:(\d+)\}\{\}', body)
    parts = list(zip(pieces[1::2], pieces[2::2]))
    rows = []
    for i, key in enumerate(keys):
        pages = [pg for pg, t in parts if r'\hyperlink{' + key + '}' in t]
        if not pages:
            raise ValueError('清单三未见对应 ' + key)
        title = ('A　' if i < 13 else 'B　') + key.rsplit(':', 1)[-1]
        page = 345 + int(i >= 10) + int(i >= 13) + int(i >= 21)
        rows.append(r'\hyperlink{' + key + '}{' + title + '} & ' + str(page) + ' & ' + '、'.join(pages) + r'\\')
    top = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第一分册　勘误与增补}{清单三　两分册对读}
\def\Typo#1{\noindent\textbf{（#1）}\ignorespaces}
\def\Corr#1#2{\par\addvspace{.6\baselineskip}\Needspace{3\baselineskip}\noindent
\textbf{（$\mathrm{Err}_{\mathrm{IV}}$，#1）}#2\quad\ignorespaces}
\def\OrigPage#1{\textit{原印第 #1 页}\par}
\section*{第四章第一分册与清单三}
\noindent 译者编表。左列 A 按第零章条号，B 按作者序号，均可跳转。右列据第一分册中引用该项的页标列出，含旁引。同页多引只列一次，故这列可能与作者指定的改字位置不同。页数均据原印。
\begin{center}\small
\begin{tabular}{@{}lll@{}}
\toprule 清单三 & 第四分册 & 第一分册引见页\\\midrule
"""
    mid = r"""
\bottomrule
\end{tabular}
\end{center}
\noindent 第 20.7.8 条两处改字都在原印第 149 页。译稿在跨页的这段文字结束处合注，故表中列第 150 页。
\clearpage
\section*{A　排印错误}
\noindent\textit{原印第 345 页}\par
"""
    note = r"""
\clearpage
\section*{B　正文的修改}
\noindent\textit{原印第 347 页}\par
"""
    typ = typ.replace(r'\hypertarget{err3a:', r'\par\addvspace{.25\baselineskip}\noindent\hypertarget{err3a:')
    if change.count(r'\hypertarget{orig:IV4:348}') != 1:
        raise ValueError('第 348 页页眉')
    change = change.replace(r'\hypertarget{orig:IV4:348}', r'\clearpage\noindent\hypertarget{orig:IV4:348}')
    return top + '\n'.join(rows) + mid + typ + '\n' + note + change + '\n'
