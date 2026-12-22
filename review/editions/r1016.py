"""第一卷有限覆盖上定义理想的构造。"""
from delta import apply


def revise(book):
    return apply(book, 'r1016')


def reader(book):
    import re
    def cut(left, right):
        a = book.index(left)
        return book[a:book.index(right,a+len(left))]
    def start(title,*pages):
        return r'\section*{' + title + r'}\hypertarget{orig:I:%d}{}' % pages[0] + '\n' + r'\src{' + '、'.join(r'\hyperlink{orig:I:%d}{%d}' % (p,p) for p in pages) + '}\n'
    part = (r'\setcounter{chapter}{0}' + '\n' + start('开理想与定义理想',60,61)
            + cut(r'\egastatement{7.1.2}{定义}',r'\egastatement{7.1.3}{引理}')
            + start('完备局部化与商',73,74)
            + cut(r'\egapar{7.6.9}',r'\egastatement{7.6.12}')
            + r'\setcounter{chapter}{1}' + '\n' + start('开集上子模的典范延拓',174)
            + cut(r'\egapar{9.4.1}',r'\egastatement{9.4.3}')
            + start('仿射形式概形的定义理想',183,184,185)
            + cut(r'\egapar{10.3.1}',r'% END chapters/ch1_s10_3.tex')
            + start('定义理想的存在性',186,187)
            + cut(r'\egapar{10.5.1}',r'\egastatement{10.5.6}'))
    part = re.sub(r'\\hyperlink\{para:[01]:', r'\\hyperlink{sample:I:', part)
    part = re.sub(r'\\ega(?:statement|par)\{([\d.]+)\}(?:\{[^{}]+\})?',
                  lambda m:m[0]+r'\hypertarget{sample:I:'+m[1]+r'}{}\ignorespaces',part)
    return r'''\let\cleardoublepage\clearpage
\interfootnotelinepenalty=10000
\raggedbottom
\markboth{第一卷}{有限覆盖上的定义理想}
''' + part
