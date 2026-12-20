
"""Recheck the EGA IV.3 register against the assembled TeX manuscript."""
from pathlib import Path
from collections import Counter
import argparse,csv,hashlib,re
FOLDER=Path(__file__).resolve().parent
def read(path):
    return Path(path).read_text(encoding='utf-8-sig')
def digest(text):
    return hashlib.sha256(re.sub(r'\s+', '', text).encode()).hexdigest()
def load_rows(name):
    with (FOLDER/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
def fascicle(tex):
    if '% BEGIN section8-body.tex' not in tex:
        raise ValueError('请用含分册标记的合订版或第四卷源码。')
    return tex.split('% BEGIN section8-body.tex',1)[1].split('% END section13-15-body.tex',1)[0]
def records(v):
    stage=page=None
    equations=[];figures=[]
    rx=(r'(?m)^% begin r(?P<round>\d+)|\\hypertarget\{(?P<type>orig|leaf):IV\.3:(?P<page>\d+)\}'
        r'|\\hypertarget\{add:IV4:31:(?P<extra>\d+)\}|\\tag\{(?P<eq>[\d.]+)\}'
        r'|\\begin\{(?P<env>tikzcd|tikzpicture)\}[\s\S]*?\\end\{(?P=env)\}')
    for m in re.finditer(rx,v):
        if m['round']:
            stage='R'+m['round']
            continue
        if m['page']:
            page=int(m['page']); source='EGAIV.3.pdf'
            printed='未印' if m['type']=='leaf' else str(page)
            reader=page if m['type']=='leaf' else page-1
            continue
        if m['extra']:
            source='EGAIV.4.pdf'; printed=m['extra']; reader=int(printed)-1
            continue
        entry={'原件':source,'文件页':str(reader),'原印页':printed,'录入轮次':stage}
        if m['env']:
            body=m[0]
            arrows=re.findall(r'\\arrow\[([a-z]+)(?:,|\])',body)
            entry.update({'清点序':str(len(figures)+1),'环境':m['env'],'连线数':str(len(arrows)),
                          '方向码':' '.join(arrows),'源码指纹':digest(body)})
            figures.append(entry)
        else:
            tag=m['eq']; label='eq:IV:'+tag
            if not re.match(r'\s*\\label\{'+re.escape(label)+r'\}',v[m.end():]):
                raise ValueError('标签不匹配 '+tag)
            starts=(r'\begin{equation}',r'\begin{equation*}',r'\begin{align}',r'\begin{align*}',r'\[',r'\label{eq:IV:')
            first=max(v.rfind(z,0,m.start()) for z in starts)
            if first<0 or m.start()-first>1250:
                raise ValueError('未能定位公式 '+tag)
            formula=v[first:m.end()]
            entry.update({'公式号':tag,'标签':label,'源码指纹':digest(formula)})
            equations.append(entry)
    return equations,figures
def main():
    q=argparse.ArgumentParser(description='逐项核对第四章第三分册的编号公式与 TikZ 图。')
    q.add_argument('book',type=Path)
    q.add_argument('--sources',type=Path,help='可选的法文原件所在目录')
    q.add_argument('--strict',action='store_true',help='同时要求数学源码指纹不变')
    a=q.parse_args()
    book=read(a.book); v=fascicle(book)
    equations,figures=records(v)
    tags=Counter(x['标签'] for x in equations)
    all_labels=Counter(re.findall(r'\\label\{([^}]+)\}',book))
    if len(tags)!=105 or any(tags[k]!=1 or all_labels[k]!=1 for k in tags):
        raise ValueError('公式标签重缺')
    if len(figures)!=27 or sum(int(r['连线数']) for r in figures)!=136:
        raise ValueError('图式或连线计数有变')
    leaves=re.findall(r'\\hypertarget\{leaf:IV\.3:(\d+)\}',v)
    printed=re.findall(r'\\hypertarget\{orig:IV\.3:(\d+)\}',v)
    if leaves!=['1','2','3'] or printed!=list(map(str,range(5,256))):
        raise ValueError('原页定位次序或范围有变')
    items=re.findall(r'\\(?:ega[ps]|tag)\{(\d+\.\d+\.\d+\.\d+)\}',v)
    if len(set(items))!=len(items):
        raise ValueError('四层条号或公式号重复')
    for item in items:
        prefix,end=item.rsplit('.',1)
        for j in range(1,int(end)):
            if prefix+'.'+str(j) not in items:
                raise ValueError('四层条号中断 '+item)
    content=[]
    for filename,rows in [('equations.csv',equations),('diagrams.csv',figures)]:
        expected=load_rows(filename)
        if len(rows)!=len(expected):
            raise ValueError(filename+' 行数不符')
        for i,(x,y) in enumerate(zip(rows,expected),1):
            for key,value in x.items():
                if value==y[key]: continue
                if key=='源码指纹':
                    content.append((filename,i))
                else:
                    raise ValueError((filename,i,key,value,y[key]))
    if content:
        print('以下行的源码发生变化，需回看原页',content)
        if a.strict:raise ValueError('源码指纹变化')
    if a.sources:
        for i in load_rows('sources.csv'):
            path=a.sources/i['原件']
            if hashlib.sha256(path.read_bytes()).hexdigest()!=i['SHA256']:
                raise ValueError('原件指纹不符 '+str(path))
    print('通过。编号公式',len(equations),'，图',len(figures),'，四层条号与公式合计',len(items),'，原页定位',len(leaves)+len(printed))
if __name__=='__main__':
    main()
