"""Recheck original objects and produce a current line-number finding aid. No coverage inference."""
from pathlib import Path
from hashlib import sha256
import json
import re
import subprocess
import sys

import fitz

here=Path(__file__).resolve().parent
root=here.parents[1]
reference=json.loads((here.parent/'EGA_v90/CORPUS.json').read_text())
source=(here/'single.tex').read_bytes()
lines=source.decode().splitlines()
ranges={
    'EGAI.pdf':[(283,4971),(19092,25375),(69959,70683)],
    'EGAII.pdf':[(25376,32179),(70684,71143),(72147,72156)],
    'EGAIII.1.pdf':[(4972,7774),(32180,34416),(71144,71363),(72173,72201)],
    'EGAIII.2.pdf':[(34418,37571),(71364,71640)],
    'EGAIV.1.pdf':[(7776,19089),(37572,38401),(71641,71934)],
    'EGAIV.2.pdf':[(38402,45138)],
    'EGAIV.3.pdf':[(45139,51637)],
    'EGAIV.4.pdf':[(51638,64257),(64258,64788)],
    'EGA5_francais.pdf':[(64791,69954)],
    'EGAVaiello.pdf':[(64805,64806),(65714,65728),(69794,69837)],
    'EGAV1-2.ps':[(64803,64808)],
    'EGAV5.ps':[(65714,65728)],
    'EGAV6.ps':[(68644,68652)],
}
table=['# 第93版原件复核及译文定位','',
       '底本按 Git 原件树读取，复算每一件的 SHA-256、长度与页数，和[第90版清单](../EGA_v90/CORPUS.json)逐项比较。PDF 读取页树，PostScript 同查声明与页面记录。末栏是本版 single.tex 的检索行区间。第五卷各件共用译文，所列英译及独立载体只给出查找入口，不能据行数或页数断定已译全。','',
       '合订本 TeX 的 SHA-256 为 '+sha256(source).hexdigest()+'。','',
       '| 原件 | 文件页数 | 字节 | SHA-256 | 本版检索行 |','|---|---:|---:|---|---|']
def git(*args):
    return subprocess.check_output(['git',*args],cwd=root)

tree=git('rev-parse','HEAD:archive_20261121/03_sources').decode().strip()
if tree!=reference['source_tree'] or len(git('ls-tree',tree).splitlines())!=13:
    raise ValueError('source tree changed')
total=pages=0
for obj in reference['sources']:
    name=Path(obj['path']).name
    blob=git('cat-file','blob',tree+':'+name)
    digest=sha256(blob).hexdigest()
    if name.endswith('.pdf'):
        with fitz.open(stream=blob,filetype='pdf') as doc:
            count=len(doc)
    else:
        count=len(re.findall(rb'^%%Page:',blob,re.M))
        if str(count).encode() not in re.findall(rb'^%%Pages:\s*(\d+)',blob,re.M):
            raise ValueError('PS page count '+name)
    if (count,len(blob),digest)!=(obj['reader_pages'],obj['bytes'],obj['sha256']):
        raise ValueError(name)
    total+=len(blob)
    pages+=count
    anchors='、'.join(f'{a}–{b}' for a,b in ranges[name])
    table.append(f'| {name} | {count} | {len(blob)} | {digest} | {anchors} |')
if not (pages==reference['reader_pages'] and total==reference['bytes'] and len(lines)>=72201):
    raise ValueError('corpus total or book length')
table.extend(['',f'合计 {len(ranges)} 件、{pages} 页、{total:,} 字节。原件树为 '+tree+'。','',
              '第一卷行段含已有工作译文，连续回校的终点见[本版底本表](SOURCE_MAP.md)。第四章第四分册的第二段为清单三全文。第五卷法稿影印在第40、41、55页等处有残缺，见[未决表](PENDING_ISSUES.md)。',''])
result='\n'.join(table)
if '--record' in sys.argv:
    (here/'INVENTORY.md').write_text(result)
elif result!=(here/'INVENTORY.md').read_text():
    raise ValueError('inventory changed')
print(len(ranges),pages,total,tree)
