"""Insert the three short English-witness readings at their printed counterparts in EGA V."""
from pathlib import Path
import re

HERE=Path(__file__).resolve().parent
TITLE5=r'\noindent\textbf{底本标题署名：}Alexandre Grothendieck 的 EGA V；其“预备笔记”的翻译与编辑：Piotr Blass、Joseph Blass。'
TITLE6=r'\head{第三篇}'
LETTER=r'\cmt{V28-086-03}{作者在题目后添了戏谑的粗话 \emph{et bordel}；英译脚注83注明了语气。}'


def insert(text):
    material=(HERE/'oldv5.tex').read_text()
    for key,anchor in [('PS5-TITLE',TITLE5),('PS6-TITLE',TITLE6),('LETTER-83',LETTER)]:
        match=re.search(r'^% BEGIN V41-'+key+r'[^\n]*\n(.*?)\n% END V41-'+key+r'$',material,re.M|re.S)
        if not match or text.count(anchor)!=1:
            raise ValueError('Cannot locate EGA V '+key)
        content=match[1].strip()
        new=(anchor[:-1]+content+'}') if key=='LETTER-83' else (anchor+'\n'+content)
        text=text.replace(anchor,new)
    return text
