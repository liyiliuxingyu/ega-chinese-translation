"""核验第二卷四处译注所引起的增量。与原 check_ii.py、check_ii_more.py 同目录使用。"""
import argparse
from collections import Counter, defaultdict
import hashlib
from pathlib import Path

import check_ii_more as base

prior = base.prior
require = prior.require
MARKERS = ('原印第 42 页图右下角末一', '原印第 195 页“像”前的字母左部',
           '清单改文照印。第 217 页改文', '无须对 $u$ 加局部性的假设。第 221 页')
CHANGED = {'annotations': {'120','385','398'},
           'references': {'errata:I:1.8.11','new:IV-8:8.4.2','para:1:7.1.6','para:2:3.1.4','para:2:8.13.3'},
           'page_details': {'39','192','214','217'}}
REGIONS = {'EGAI.pdf': (1,[22,156]), 'EGAII.pdf': (3,[24,42,50,51,195,196,217,219,220,221]),
           'EGAIV.3.pdf': (1,[18])}


def checksum(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1<<20),b''):
            h.update(block)
    return h.hexdigest()


def check_pixels(path, rows):
    # 可选的位图比对不保存图像，也不调用 OCR。坐标原点是内嵌图的左上角。
    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(path)
    try:
        for r in rows:
            pg = doc[int(r['文件页'])-1]
            try:
                objects = [ob for ob in pg.get_objects() if isinstance(ob,pdfium.PdfImage)]
                require(len(objects)==1, '本页未得到唯一内嵌图')
                bmp = objects[0].get_bitmap()
                try:
                    image = bmp.to_pil().convert('L')
                    require(image.size==(int(r['原图宽']),int(r['原图高'])), '图幅不同')
                    x,y,w,h = (int(r[a]) for a in ('左','上','宽','高'))
                    area = image.crop((x,y,x+w,y+h))
                    require(hashlib.sha256(area.tobytes()).hexdigest()==r['局部灰度SHA256'],
                            '图像局部变化 '+path.name+' '+r['文件页'])
                finally:
                    bmp.close()
            finally:
                pg.close()
    finally:
        doc.close()


def check_regions(sources, pixels):
    all_rows = prior.readrows('source_regions.csv')
    require(len(all_rows)==13,'局部记录数')
    digests = {r['原件']:r['SHA256'] for r in prior.readrows('sources.csv')}
    for src,(offset,pp) in REGIONS.items():
        rows = [r for r in all_rows if r['原件']==src]
        require([int(r['原印页']) for r in rows]==pp,'原件顺序 '+src)
        for r in rows:
            x,y,w,h = (int(r[a]) for a in ('左','上','宽','高'))
            require(int(r['文件页'])+offset==int(r['原印页']) and min(x,y)>=0 and min(w,h)>0 and
                    x+w<=int(r['原图宽']) and y+h<=int(r['原图高']) and len(r['局部灰度SHA256'])==64,
                    '文件页或图像区间 '+src+' '+r['文件页'])
            require(digests.setdefault(src,r['原件SHA256'])==r['原件SHA256'],'原件指纹冲突 '+src)
        if pixels:
            check_pixels(sources/src,rows)
    if sources:
        for filename,value in digests.items():
            require(checksum(sources/filename)==value,'底本指纹变化 '+filename)


def updates():
    data = defaultdict(dict)
    for row in prior.readrows('after996.csv'):
        name,t = row['表'],row['标识']
        require(t not in data[name], '增订记录重复 '+name+' '+t)
        data[name][t] = row
    require({k:set(v) for k,v in data.items()}==CHANGED,'增订行标识变化')
    return data


def baseline(name,bound,patches):
    original = base.baseline(name,bound,False)
    if name not in patches:
        return original
    key = base.TABLES[name]
    rows = {r[key]:r for r in original}
    for t,patch in patches[name].items():
        if name=='references' and not bound and patch['范围']=='跨卷':
            continue
        old = rows.get(t,{})
        require(('是' if old else '否')==patch['旧稿有此行'] and
                old.get('引文指纹',old.get('源码指纹',''))==patch['旧指纹'],'旧行变化 '+name+' '+t)
        row = rows.setdefault(t,{key:t})
        for field in ('范围','次数','引用所在文件页','引文指纹','无号行间式起数','行内定界符数','源码指纹'):
            if patch[field]:
                row[field] = patch[field]
    if name=='references':
        return [rows[t] for t in sorted(rows)]
    return list(rows.values())


def verify(path,strict=False,sources=None,pixels=False):
    require(not pixels or sources is not None, '位图核验需要 --sources')
    book = prior.read(path)
    volume = prior.volume(book)
    counts = [volume.count(s) for s in MARKERS]
    if counts==[0]*4:
        if pixels:
            check_regions(sources,True)
        return base.verify(path,strict,sources)
    require(counts==[1]*4,'四处增订不齐或重复')
    data,bound,before = base.audit(book)
    require(not before,'四处增订须与逐页提示同用')
    patches = updates()
    differences = []
    for name,rows in data.items():
        expected = baseline(name,bound,patches)
        require(len(rows)==len(expected),(name,'记录数',len(rows),len(expected)))
        for i,(actual,old) in enumerate(zip(rows,expected),2):
            require(actual.keys()==old.keys(),(name,i,'字段有变'))
            for k,value in actual.items():
                if old[k]==value:
                    continue
                if k in ('引文指纹','源码指纹'):
                    differences.append((name,i))
                else:
                    raise ValueError((name,i,k,value,old[k]))
    if differences:
        print('请重看',differences)
        require(not strict,'严格模式下有未确认的变化')
    check_regions(sources,pixels)
    totals = Counter()
    for r in data['references']:
        totals[r['范围']]+=int(r['次数'])
    require(totals['本卷']==3079 and totals['跨卷']==(1001 if bound else 0),'引文次数变化')
    print('合订稿' if bound else '第二卷','R996 四处增订通过。条头 559，页下注 415，原图局部 13 处，',
          '引文',sum(totals.values()),'已比对位图' if pixels else '未启用位图核验')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description='第二卷四处译注增订及原件局部的只读复验。')
    parser.add_argument('book',type=Path,help='合订稿或第二卷主 TeX 文件')
    parser.add_argument('--strict',action='store_true',help='同时核验内容指纹')
    parser.add_argument('--sources',type=Path,help='法文原件所在目录')
    parser.add_argument('--pixels',action='store_true',help='另验 13 处原图局部，须安装 pypdfium2 和 Pillow')
    args = parser.parse_args()
    verify(args.book,args.strict,args.sources,args.pixels)
