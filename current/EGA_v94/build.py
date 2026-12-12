"""Rebuild the two independently compilable TeX documents for edition 94."""
from pathlib import Path
from hashlib import sha256
import re

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'EGA_v93' / 'single.tex'
OLD_SHA = '8da0210e8bdaee3c4739e5a060cbcb334fe7bd76b9479024436b6743b5080c2d'
START = r'\section{赋环空间}\hypertarget{heading:0:4}{}'
END = '% END chapters/ch0_s5.tex'
PARTS = ('s41', 's423', 's44', 's513', 's54', 's55')
JOIN = r"""% END chapters/ch0_s4.tex

\par

% BEGIN chapters/ch0_s5.tex"""
INTRO = r"""第九十四版据第一卷原印第35至54页回校第0章第4节“赋环空间”和第5节“拟凝聚层与凝聚层”，共65条。将清单一和清单二直接涉及的11处改文与原印对读。特别是（5.1.3）关于直和的结论后来限于有限直和，（5.4.3）的替换证明另排在原段之后。两种索引仍录原引，另注实际定义位置。

"""
EDITS = (
    ('代数几何基础：第九十三版中文译校合订本','代数几何基础：第九十四版中文译校合订本'),
    ('第一卷第0章第2.2小节及第3节回校','第一卷第0章第4至5节回校'),
    ('按内容顺序编排·第九十三版（第0章第2.2小节及第3节回校）',
     '按内容顺序编排·第九十四版（第0章第4至5节回校）'),
    ('第九十三版逐页回校第一卷原印第23至35页',INTRO+'第九十三版逐页回校第一卷原印第23至35页'),
    ('本轮核至第一卷第0章（3.8.3）末。下一处仍在第一卷文件第34页、原印第35页，接第4节“赋环空间”节题、第4.1小节题及（4.1.1）。',
     '本轮核至第一卷第0章（5.5.5）证明末。下一处为第一卷文件第53页、原印第54页下部，第6节“平坦性”节题、（6.0）及原注。'),
    (r'$u^\sharp_\Psi,u^\sharp,v^\flat_\Psi,v^\flat,\rho_{\G},\sigma_{\F}$&0，4.4.3',
     r'$u^\sharp_\theta,u^\sharp,v^\flat_\theta,v^\flat,\rho_{\G},\sigma_{\F}$&0，4.4.3'),
    ('（3.5.5）论复合。',r'（3.5.5）论复合。对偶、外幂的记号见（\hyperlink{para:0:4.1.5}{4.1.5}），理想层与模层的积 $\J\F$ 见（\hyperlink{para:0:4.1.6}{4.1.6}）。'),
    (r'公理 (F) 见（\hyperlink{para:0:3.1.2}{3.1.2}）。',
     r'公理 (F) 见（\hyperlink{para:0:3.1.2}{3.1.2}）。清单二 A 将“对偶”所引条号订为（0，\hyperlink{para:0:4.1.5}{4.1.5}）。其余条目可参照正文，正则性与分次见（\hyperlink{para:0:4.1.4}{4.1.4}），赋环空间的粘合见（\hyperlink{para:0:4.1.7}{4.1.7}），由截面族生成见（\hyperlink{para:0:5.1.1}{5.1.1}），凝聚代数层和凝聚环层见（\hyperlink{para:0:5.3.7}{5.3.7}）。'),
    ('赋环空间上的代数层&0，4.1.3','赋环空间上的代数层（即模层）&0，4.1.3'),
    ('局部环赋环空间&0，5.5.1','茎为局部环的赋环空间&0，5.5.1'),
    (r'5.5\quad 局部环赋环空间上的层&53',r'5.5\quad 茎为局部环的赋环空间上的层&53'),
    (r'4.3\quad $\A$-模层的逆像&40',r'4.3\quad $\A$-模层的逆像（译注：正文题作 $\BB$-模层的逆像）&40'),
)

def base():
    raw = BASE.read_bytes()
    if sha256(raw).hexdigest() != OLD_SHA:
        raise ValueError("v93 source hash")
    return raw.decode('utf-8')


def unit():
    chunks = [(HERE / (p+'.tex')).read_text(encoding='utf-8').strip() for p in PARTS]
    return '\n\n'.join(chunks[:3] + [JOIN] + chunks[3:]) + '\n\n'


def bounds(text):
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) >= text.index(END):
        raise ValueError('Wrong section boundaries')
    return text.index(START), text.index(END)


def documents():
    orig, edited = base(), unit()
    i,j = bounds(orig)
    book = orig[:i] + edited + orig[j:]
    for before, after in EDITS:
        if book.count(before) != 1:
            raise ValueError(before)
        book = book.replace(before, after)
    short = standalone(edited)
    preamble = orig.partition('% END preamble.tex\n')[0] + '% END preamble.tex\n'
    booklet = preamble + r'''\hypersetup{pdftitle={代数几何基础：赋环空间、拟凝聚层与凝聚层},pdfsubject={第九十四版，第一卷第0章，原印第35至54页}}
\begin{document}
\mainmatter
\renewcommand{\B}{\mathfrak B}
\setcounter{chapter}{-1}
\chapter{预备知识}
\setcounter{section}{3}
''' + short + END + '\n\\end{document}\n'
    return {'single.tex':book,'ringed.tex':booklet}


def standalone(src):
    # Preserve printed references, turning off links only for destinations outside this excerpt.
    paras = {'para:0:'+p for p in re.findall(r'\\egapar\{([\d.]+)\}',src)}
    tags = set(re.findall(r'\\label\{([^}]+)\}',src))
    src = re.sub(r'\\hyperlink\{(para:[^}]+)\}\{([^{}]+)\}',
                 lambda m: m[0] if m[1] in paras else m[2],src)
    return re.sub(r'\\hyperref\[(eq:[^\]]+)\]\{([^{}]+)\}',
                  lambda m: m[0] if m[1] in tags else m[2],src)


if __name__ == '__main__':
    for name, text in documents().items():
        (HERE/name).write_text(text, encoding='utf-8')
