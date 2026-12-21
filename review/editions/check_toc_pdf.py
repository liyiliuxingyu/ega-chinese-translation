"""对照第四分册原目录逐行验证标题和原页的 PDF 链接。

从仓库根目录运行 python review/editions/check_toc_pdf.py 排印目录/EGA-IV.pdf。
须安装 pypdf，排印时加 --keep-logs 保留临时目录中的 aux，并保留同名 tex。
"""
import re,pypdf,csv,sys,collections
from pathlib import Path
if not __debug__:
    raise RuntimeError('核验需开启断言，请取消 Python 的 -O 选项')
f=Path(sys.argv[1])
pdf=pypdf.PdfReader(f)
targets=pdf.named_destinations
aux=(f.parent/('temp-'+f.stem)/(f.stem+'.aux')).read_text('utf8')
data=list(csv.DictReader(Path(__file__).resolve().with_name('iv4-contents.csv').open(encoding='utf8')))
keys=[]
for i,r in enumerate(data):
    s=next(s for s in aux.splitlines() if s.startswith(r'\newlabel{'+r['anchor']+'}'))
    m=re.match(r'\\newlabel\{.*?\}\{\{(.*?)\}\{(\d+)\}\{.*\}\{([^{}]+)\}\{\}\}',s)
    if 1<=i<78:assert m[1]==r['number'].lstrip('§'),s
    assert m[3] in targets
    keys.append(m[3])

# Compare every reference after the index, including the ones in later notes.
# The 81 original entries each have a second PDF link, to the printed page.
tex=f.with_suffix('.tex').read_text('utf8')
part=tex.split(r'\egasection{原目录}')[-1]
refs=re.findall(r'\\hyperref\[toc:iv4:(\d+)\]',part)
rows=re.findall(r'(?m)^\\egatocrow.*?\\hyperref\[toc:iv4:(\d+)\].*?\\hyperlink\{orig:IV4:(\d+)\}',part)
want=[(str(i+1),row['listed_page']) for i,row in enumerate(data)]
print('TOC entries',len(rows),'other references',refs[81:])
assert len(set(keys))==81 and rows==want and refs[:81]==[i for i,p in want],(rows[:2],rows[-2:])
start=pdf.get_destination_page_number(targets[keys[-1]])+1
matches=[]
for n,page in enumerate(pdf.pages,1):
    if n<=start:continue
    annotations=[]
    for a in page.get('/Annots',[]):
        o=a.get_object()
        k=o.get('/A',{}).get('/D')
        if isinstance(k,str):annotations.append((k,*map(float,o['/Rect'])))
    for k,x,y,right,top in annotations:
        if k not in keys:continue
        if len(matches)<81:
            i,p=rows[len(matches)]
            item='orig:IV4:'+p
            paired=[v for v in annotations if v[0]==item and v[1]>right and abs((v[2]+v[4]-y-top)/2)<5.5]
            assert len(paired)==1,(n,i,p,x,y,right,top,[v for v in annotations if v[0]==item])
        matches.append((n,str(keys.index(k)+1)))
assert [i for n,i in matches]==refs,(refs[-9:],matches[-9:])
print('81 headings and 81 printed-page targets in exact order; other references verified:', matches[81:])
