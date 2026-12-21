"""第一卷形式预概形上定义理想的存在性。"""
from delta import apply


def revise(book):
    return apply(book, 'r1000')


def reader(book):
    import re
    def cut(left, right):
        a = book.index(left)
        return book[a:book.index(right,a+len(left))]
    def start(title,*pages):
        return r'\section*{' + title + r'}\hypertarget{orig:I:%d}{}' % pages[0] + '\n' + r'\src{' + '、'.join(r'\hyperlink{orig:I:%d}{%d}' % (p,p) for p in pages) + '}\n'
    part = (r'\setcounter{chapter}{0}' + '\n' + start('拓扑环中的定义理想',60,61)
            + cut(r'\egastatement{7.1.2}{定义}',r'\egastatement{7.1.3}{引理}')
            + r'\setcounter{chapter}{1}' + '\n' + start('基本开集与定义理想的限制',181)
            + cut(r'\egastatement{10.1.4}{命题}',r'% EGAI.pdf 181')
            + start('仿射形式概形的定义理想',183,184)
            + cut(r'\egapar{10.3.1}',r'\egastatement{10.3.6}')
            + start('形式预概形',185)
            + cut(r'\egapar{10.4.1}',r'\egastatement{10.4.5}')
            + start('形式预概形上的定义理想',186,187)
            + cut(r'\egapar{10.5.1}',r'\egastatement{10.5.6}'))
    part = re.sub(r'\\hyperlink\{para:[01]:', r'\\hyperlink{sample:I:', part)
    part = re.sub(r'\\ega(?:statement|par)\{([\d.]+)\}(?:\{[^{}]+\})?',
                  lambda m:m[0]+r'\hypertarget{sample:I:'+m[1]+r'}{}\ignorespaces',part)
    return r'''\let\cleardoublepage\clearpage
\markboth{第一卷}{定义理想的存在性}
''' + part
