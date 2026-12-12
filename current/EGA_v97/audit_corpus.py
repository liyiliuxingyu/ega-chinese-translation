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
ranges={'EGAI.pdf': [(289, 5053), (19174, 25457), (70041, 70765)], 'EGAII.pdf': [(25458, 32261), (70766, 71225), (72229, 72238)], 'EGAIII.1.pdf': [(5054, 7856), (32262, 34498), (71226, 71445), (72255, 72283)], 'EGAIII.2.pdf': [(34500, 37653), (71446, 71722)], 'EGAIV.1.pdf': [(7858, 19171), (37654, 38483), (71723, 72016)], 'EGAIV.2.pdf': [(38484, 45220)], 'EGAIV.3.pdf': [(45221, 51719)], 'EGAIV.4.pdf': [(51720, 64339), (64340, 64870)], 'EGA5_francais.pdf': [(64873, 70036)], 'EGAVaiello.pdf': [(64887, 64888), (65796, 65810), (69876, 69919)], 'EGAV1-2.ps': [(64885, 64890)], 'EGAV5.ps': [(65796, 65810)], 'EGAV6.ps': [(68726, 68734)]}
import build
base=(here.parent/'EGA_v96/single.tex').read_text()
if build.documents()['single.tex'].encode('utf-8')!=source:
    raise ValueError('regenerate the book')
base_lines=base.splitlines()
delta=len(lines)-len(base_lines)
# Compute shifts from corresponding markers for each independently revised block.
anchors=['% BEGIN chapters/ch0_s7_5.tex','% END chapters/ch0_s7_8.tex','% BEGIN text/ch1.tex',
         '% END chapters/ch1_intro.tex',r'\egas{21.10.18}{命题}',r'\subsection{正则局部环的析因性}']
moves=[(1,2)]
for a in anchors:
    assert base_lines.count(a)==lines.count(a)==1
    moves.append((base_lines.index(a)+1,lines.index(a)-base_lines.index(a)))
def project(n):
    mapped=n+max(pair for pair in moves if pair[0]<=n)[1]
    if lines[mapped-1]!=base_lines[n-1]:
        raise ValueError(f'unmatched line marker {n}')
    return mapped
ranges={k:[(project(x),project(y)) for x,y in intervals] for k,intervals in ranges.items()}
table=['# 第97版原件复核及译文定位','',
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
if not (pages==reference['reader_pages'] and total==reference['bytes'] and len(lines)>=72201+delta):
    raise ValueError('corpus total or book length')
table.extend(['',f'合计 {len(ranges)} 件、{pages} 页、{total:,} 字节。原件树为 '+tree+'。','',
              '第一卷行段含已有工作译文，连续回校的终点见[本版底本表](SOURCE_MAP.md)。第四章第四分册的第二段为清单三全文。第五卷法稿影印在第40、41、55页等处有残缺，见[未决表](PENDING_ISSUES.md)。',''])
result='\n'.join(table)
if '--record' in sys.argv:
    (here/'INVENTORY.md').write_text(result)
elif result!=(here/'INVENTORY.md').read_text():
    raise ValueError('inventory changed')
print(len(ranges),pages,total,tree)

# Use the section titles on the facsimiles, not a count of OCR hits, as anchors.
# The single discrepancy at section level is in IV.4, section 20.
toc=fitz.open(here/'main.pdf').get_toc()
lo=next(p for level,t,p in toc if level==1 and t.startswith('第IV章'))
hi=next(p for level,t,p in toc if level==1 and t=='第四章第四分册书末资料')
headings=[(t,p) for level,t,p in toc if level==2 and lo<=p<hi and t.startswith('§')]
if [int(re.match(r'§(\d+)',t)[1]) for t,p in headings]!=list(range(1,22)):
    raise ValueError('chapter IV headings')
chap_src=[(j,t) for j,t in enumerate(lines,1) if ranges['EGAIV.1.pdf'][1][0]<=j<=ranges['EGAIV.4.pdf'][0][1]
          and re.match(r'^\\section[\[{]',t)]
assert len(chap_src)==21
original=[[224],[5,36,52,86,134,182],[5,54,95,116,173,187,199,223],[5,56,109,185,225,255]]
out=['# 第四章四个分册的21个节题','',
     '第94版据影印建立前两表，第95版据影印增核第21节各小节。本版重算中文位置并按底本检索层复核节题。本表核对各分册法文节题所在的印页、文件页和本版合订本起页。文件页从1计。原目录栏按合订本所录原目录读取，正文栏据法文影印的节题定位。第20节的三处差异另查原目录影印。四册均已有各节工作译文，本表不据节题推断证明或书末资料是否完整。','',
     '| 节 | 题名 | 分册 | 原目录所列印页 | 正文实见印页 | 法文文件页 | 合订本文件页 | TeX 起行 |',
     '|---:|---|---:|---:|---:|---:|---:|---:|']
i=0
for k,pp in enumerate(original,1):
    fname=f'EGAIV.{k}.pdf'
    scan=fitz.open(stream=git('cat-file','blob',tree+':'+fname),filetype='pdf')
    for n in pp:
        title,cn=headings[i]
        ln,cmd=chap_src[i]
        i+=1
        filepage=n-(3 if k==2 else 1)
        text=' '.join(scan[filepage-1].get_text().split())
        # The source's searchable layer confuses the numeral 1 with i and 21 with ai.
        patt=re.escape(str(i)).replace('1','[1i]') if i!=21 else r'(?:21|ai)'
        if not re.search(r'§\s*'+patt+r'\s*\.\s*[A-ZÉ]',text):
            raise ValueError(f'IV.{k} section {i} image locator')
        printed=223 if i==20 else n
        if not any((re.match(rf'^§{i}\s*&',l) and l.rstrip('\\ ').endswith(f' {printed}')) or
                   (l.startswith('\\egatocrow{§'+str(i)+'}') and l.endswith('{'+str(printed)+'}'))
                   for l in lines if l.startswith(('§','\\egatocrow'))):
            raise ValueError(f'original contents {i}')
        out.append(f'| {i} | {title.split(" ",1)[1]} | {k} | {printed} | {n} | [{filepage}](../../archive_20261121/03_sources/{fname}#page={filepage}) | [{cn}](main.pdf#page={cn}) | {ln} |')
out+=['','## 第四分册第20节','',
      '[原目录第342页](../../archive_20261121/03_sources/EGAIV.4.pdf#page=341)所列的第20节、20.0 和 20.1 的印页均较正文早两页。第223、224页仍在第19节的论证中。第225页上半续完（19.9.9）后才出现第20节与20.0，第226页在导言结束后起20.1。此处是译者据原印页所作的定位，原目录照录。','',
      '| 目次 | 目录给出的印页 | 实见印页 | 法文文件页 | 中文文件页 |','|---|---:|---:|---:|---:|']
for item,p0,p1 in [('§20',223,225),('20.0',223,225),('20.1',224,226),('20.2',231,231),('20.3',237,237),('20.4',244,244),('20.5',249,249),('20.6',252,252)]:
    cn=next(p for level,t,p in toc if lo<=p<hi and t.startswith(item+' '))
    out.append(f'| {item} | {p0} | {p1} | {p1-1} | {cn} |')
out+=['','20.2 至 20.6 的两栏页码重新相合。第17节正文题名含“或净”，目录题名略去，仍据各处原文分列。其它小节尚须逐一核查。','']
out+=['','## 第四分册第21节','',
      '依[原目录第343页](../../archive_20261121/03_sources/EGAIV.4.pdf#page=342)与正文逐题对照。15处起页相符。21.11正文有“局部”，原目录作“正则环的析因性”。21.10的两处题名都没有“正”，详见[第95版校勘记录](../EGA_v95/COLLATION.md)。','',
      '| 小节 | 正文题名 | 目录及正文印页 | 法文文件页 | 中文合订本文件页 |','|---|---|---:|---:|---:|']
for i,n in enumerate([255,258,263,265,267,270,277,280,284,289,302,304,313,323,329],1):
    k='21.'+str(i)
    title,cn=next((t,p) for level,t,p in toc if lo<=p<hi and t.startswith(k+' '))
    row=next(l for l in lines if l.startswith('\\egatocrow{'+k+'}'))
    assert row.endswith('{'+str(n)+'}')
    out.append(f'| {k} | {title.split(" ",1)[1]} | {n} | [{n-1}](../../archive_20261121/03_sources/EGAIV.4.pdf#page={n-1}) | [{cn}](main.pdf#page={cn}) |')
out+=['']
iv='\n'.join(out)
if '--record' in sys.argv:
    (here/'IV_SECTIONS.md').write_text(iv)
elif iv!=(here/'IV_SECTIONS.md').read_text():
    raise ValueError('IV headings or page numbers changed')
print('IV',len(headings),'section starts, 21.1–21.15 verified')
