"""第二卷四处印字的辨读与同书互证。"""
from delta import apply


def revise(book):
    return apply(book, 'r996')


def reader(book):
    import re
    def cut(left, right):
        a = book.index(left)
        return book[a:book.index(right, a + len(left))]
    def start(title, *pages):
        links = '、'.join(r'\hyperlink{orig:II:%d}{%d}' % (p, p) for p in pages)
        return '\n' + r'\section*{' + title + r'}\hypertarget{orig:II:%d}{}' % pages[0] + '\n' + r'\src{' + links + '}\n'
    fix = book.index(r'\hypertarget{errata:0:2.1.6}{}')
    note = book[book.rindex(r'\par\addvspace', 0, fix):book.index(r'\par\addvspace', fix)]
    part = (start('商环中的分次', 42) + cut(r'\egastatement{2.8.2}{命题}', r'\egastatement{2.8.3}')
            + start('标准开集上的应用', 50, 51) + cut(r'\egastatement{3.1.4}{命题}', r'\egastatement{3.1.5}')
            + start('子模的齐次化', 195, 196) + cut(r'\egapar{8.13.1}', r'\egastatement{8.13.4}')
            + start('清单一中的补集', 217) + note
            + r'\clearpage' + start('清单一中的拉回同构', 219, 220)
            + cut(r'\erritem{1.8.4}{}', r'\erritem{1.8.8}')
            + start('拉回同构的应用', 221)
            + cut(r'\erritem{1.8.11}{注}', r'\par\addvspace{.7\baselineskip}'))
    part = part.replace(r'\hyperlink{para:2:', r'\hyperlink{sample:II:')
    part = re.sub(r'\\ega(?:statement|par)\{([\d.]+)\}(?:\{[^{}]+\})?',
                  lambda m: m[0] + r'\hypertarget{sample:II:' + m[1] + r'}{}\ignorespaces', part)
    return r'''\let\cleardoublepage\clearpage
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}
\markboth{第二卷}{印字辨读与互证}
''' + part
