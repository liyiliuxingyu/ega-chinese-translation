"""Rebuild the two self-contained TeX sources from the checked v90 book."""
from pathlib import Path
from hashlib import sha256

HERE=Path(__file__).resolve().parent
BASE=HERE.parent/'EGA_v90'/'single.tex'
OLD_SHA='e151b10b9402458b265d3392216ab3ce5235a0f2f2cec0fbfeb26520ecb0de30'
FIRST='% BEGIN chapters/ch0_s1.tex\n'
LAST='% END chapters/ch0_s1.tex'
PARTS=['s01','s2','s34','s5','s67']
NOTES='第九十一版据第一卷原印第11至20页逐条回校第0章第1节“分式环”，自（1.0.1）至（1.7.5），共43条、8幅交换图。恢复（1.2.2）等价关系中两项的原序、（1.4.5）单射性证明中未约分的分式及数处上下标。原印（1.2.4）的模结构疑义仍保留译注。\n\n'

def check(ok,why):
    if not ok: raise ValueError(why)

def base():
    raw=BASE.read_bytes()
    check(sha256(raw).hexdigest()==OLD_SHA,'v90 source hash')
    return raw.decode('utf-8')

def section(text):
    check(text.count(FIRST)==1 and text.count(LAST)==1,'section markers')
    return text.split(FIRST,1)[1].split(LAST,1)[0]

def unit():
    return (r'\section{分式环}\hypertarget{heading:0:1}{}'+'\n'+r'\setcounter{subsection}{-1}'+'\n'+
            '\n\n'.join((HERE/(n+'.tex')).read_text(encoding='utf-8').strip() for n in PARTS)+'\n\n\n')

def documents():
    original=base()
    body=unit()
    pre,doc=original.split('% END preamble.tex\n',1)
    pre+='% END preamble.tex\n'
    title=r'''\hypersetup{pdftitle={代数几何基础：第九十一版中文译校合订本},pdfsubject={第一卷第0章第1节分式环回校}}
\title{代数几何基础\\中文译校合订本\\[1em]\large 按内容顺序编排·第九十一版（第0章第1节分式环回校）}
'''
    original_body=section(original)
    check(doc.count(original_body)==1 and doc.count('第九十版收入第四章第四分册原印')==1,'v90 markers')
    start=doc.index(r'\begin{document}')
    book=pre+title+doc[start:].replace(original_body,body).replace('第九十版收入第四章第四分册原印',NOTES+'第九十版收入第四章第四分册原印')
    for old,new in [
        (r'$BJ,JB$（$J$ 为环 $A$ 的理想，已给定 $A\to B$ 的同态）&0，1.0.3',
         r'$B\mathfrak I,\mathfrak I B$（$\mathfrak I$ 为环 $A$ 的理想，已给定 $A\to B$ 的同态）&0，1.0.3'),
        (r'$r(\mathfrak a)$（$\mathfrak a$ 为理想）&0，1.1.1',
         r'$\mathfrak r(\mathfrak a)$（$\mathfrak a$ 为理想）&0，1.1.1')]:
        check(book.count(old)==1,'I notation index')
        book=book.replace(old,new)
    head=original.split('% BEGIN text/ch0_01_07.tex\n')[1].split(FIRST)[0]
    single=pre+r'''\hypersetup{pdftitle={代数几何基础：第0章第1节 分式环},pdfsubject={中文译校第九十一版，原印第11至20页}}
\begin{document}
\mainmatter
'''+head+FIRST+body+LAST+'\n\\end{document}\n'
    check(section(single)==section(book)==body,'mismatch')
    return {'single.tex':book,'fractions.tex':single}

if __name__=='__main__':
    for file,text in documents().items():
        (HERE/file).write_text(text,encoding='utf-8')
