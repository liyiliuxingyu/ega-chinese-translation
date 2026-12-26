"""核验 EGA V 非超平面稿 R1188 逐面索引。仅仅读取核验所需文件。"""
from pathlib import Path
import argparse, collections, csv, hashlib, io, json, re

D = Path(__file__).resolve().parent
BASE = 'nonh-status-1188'
BEFORE = 'nonh-gaps-1068'
OLD_HASH = '37cdb45b9b99e4a1d89a91bff27ce4f52a5b1eb7975bd7129d5585e9a62ed87d'
TEX_HASH = 'dd1a927b8722c8f0559ae7d87cf5be90c7b3840e928c9d730f846de4f7f5fb1f'
SRC = {'F': ('EGA5_francais.pdf',95,171), 'M': ('25.pdf',97,185), 'E': ('EGAVaiello.pdf',62,112),
       'S': ('EGAV1-2.ps',1,6), 'P': ('EGAV6.ps',1,24)}
KEYS = {c+str(i) for c,(_,a,b) in SRC.items() for i in range(a,b+1)}
BLANK = {'M97','M98','M140','M158','M166','M174'}
EXTRA = {'F126':'vl:del:126','F136':'vl:del:136','F140':'vl:old:140','M171':'leaf:VS:M25:171end'}
TYPES = {'定':'旧疑已释','部':'部分释读','字':'字形存疑','考':'待查出处','问':'作者设问'}
ADD = ['R1188节选行','另见节选行','R1072至R1188登记','核对批次','旧疑复核','证据与读法','旧疑未决','同面另记']
RENAME = {k:'R1068'+k for k in ('节选行','续核范围','主状态','旧疑今释','异文','待核')}
def text(path):
    return path.read_text(encoding='utf-8-sig')
def load(path):
    return json.loads(text(path))
def sha(s):
    return hashlib.sha256(s).hexdigest()
def normsha(path):
    return sha(path.read_bytes().replace(b'\r\n',b'\n'))
def rawsha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):
            h.update(chunk)
    return h.hexdigest()
def rows(path):
    return list(csv.DictReader(io.StringIO(text(path))))
def require(ok, issue):
    if not ok:
        raise ValueError(str(issue))
def before(home):
    path=home/(BEFORE+'.csv')
    require(normsha(path)==OLD_HASH,'R1068 旧表指纹')
    r=[{RENAME.get(k,k):v for k,v in a.items()} for a in rows(path)]
    require(len(r)==247 and {a['页键'] for a in r}==KEYS,'旧表范围')
    return r
def summary(data):
    textrows=[r for r in data if r['页键'] not in BLANK]
    groups=[r for r in textrows if r['页键']==r['记录组']]
    def count(part):
        pend=[r for r in part if r['R1068待核']]
        counts={k:sum(r['旧疑复核']==k for r in pend) for k in TYPES.values()}
        require(sum(counts.values())==len(pend),'旧疑分类')
        return {'总数':len(part),'旧表待核':len(pend),'原表未列疑点':len(part)-len(pend),
                '互斥分项':counts,'同面另记':sum(bool(r['同面另记']) for r in part),
                '复核后仍待辨字或查考':sum(counts[TYPES[c]] for c in '部字考'),
                'R1072至R1188登记':sum(bool(r['R1072至R1188登记']) for r in part)}
    return {'全部文件面':len(data),'空白面':len(BLANK),'有定位的文件面':count(textrows),
            '合并双扫后':count(groups),'分底本':{k:count([r for r in textrows if r['页键'][0]==k]) for k in SRC}}
def slice_tex(s):
    a=s.index(r'\renewcommand{\newscope}{V-S}')
    b=s.index(r'\renewcommand{\newscope}{V-H}',a)
    c=s.index(r'\renewcommand{\newscope}{V-L}',b)
    end='% END continuations/v28_deleted_addenda.tex'
    z=s.index(end,c)
    return s[a:b]+s[c:z]+end+'\n'
def mark(k):
    return r'\hypertarget{'+k+'}{}'
def line(t,k):
    if not k:
        return ''
    token=mark(k)
    require(t.count(token)==1,('定位',k))
    return str(t.count('\n',0,t.index(token))+1)
def check_tex(s,data):
    t=slice_tex(s)
    require(sha(t.encode())==TEX_HASH,'应使用 R1188 非超平面定稿')
    loc={r['页键']:r['页标'] for r in data}
    for r in data:
        k=r['页键']
        require(r['R1188节选行']==line(t,r['页标']),(k,'定位行'))
        require(r['另见节选行']==line(t,r['另见页标']),(k,'另见行'))
        if k[0]=='F' and k!='F153':
            require(mark(loc[k])+mark(loc[r['同叶异扫']]) in t,(k,'法稿和馆稿接缝'))
    results={}
    for kind,one,two in [('普通互引',r'\\hyperlink\{([^{}]+)\}',r'\\hypertarget\{([^{}]+)\}'),
                         ('带标签互引',r'\\hyperref\[([^\]]+)\]',r'\\label\{([^{}]+)\}')]:
        refs=re.findall(one,t)
        targets=re.findall(two,t)
        cnt=collections.Counter(re.findall(two,s))
        if kind=='普通互引':
            scope=re.split(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}',s)
            for tag,part in zip(scope[1::2],scope[2::2]):
                cnt.update('new:'+tag+':'+k for k in re.findall(r'\\ega[ps]\{([\d.]+)\}',part))
            for n,a,b in [(2,'text/ch2.tex','text/ch3_01_05.tex'),(3,'text/ch3_01_05.tex','continuations/v28_iv1_intro_1_2.tex')]:
                part=s[s.index('% BEGIN '+a):s.index('% BEGIN '+b)]
                cnt.update('para:'+str(n)+':'+k for k in re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}',part))
            cnt.update('errIII:'+k for k in re.findall(r'\\errIII\{(\d+)\}',s))
        bad=[c for c in refs+targets if cnt[c]!=1]
        require(not bad,('互引不唯一',kind,bad[:15]))
        results[kind]=[len(refs),len(targets)]
    require(results=={'普通互引':[505,265],'带标签互引':[60,21]},'互引数')
    for env in ('tikzcd','tikzpicture'):
        a=t.count(r'\begin{'+env+'}')
        require(a==t.count(r'\end{'+env+'}'),env)
        results[env]=a
    results['节选行数']=t.count('\n')
    return results
def write_note(data,counts):
    gcounts=counts['合并双扫后']
    fcounts=counts['有定位的文件面']
    out=['# 第五章非超平面稿　R1188 逐面复核','',
        '查一面上的改字，可在 [逐面表](nonh-status-1188.csv) 搜索页键。下文带链接的馆稿号直达第 25 号档案相应文件面。逐组列出 [R1068 原表](nonh-gaps-1068.csv) 当时待核的项目。表中 R 号指可回查的校记和校样。','',
        '## 计数口径','',
        '共有 247 个文件面。除去 M97、M98、M140、M158、M166、M174 六个空白面，241 面各有独立页标。合并 76 对同叶异扫后为 165 组。F153 重见 F1，在此只计校记所在的 F153。旧表中 144 面有待核记录，合并后为 77 组。每组可能包含几个不同问题。','',
        '|原待核项目的进展|记录组|文件面|含义|','|---|---:|---:|---|']
    defs=['旧表所问已有可据的读法。另见末栏所指的新问题。',
          '能分出若干字、字数或位置，或只解决了原问中的一部分。',
          '影印仍不足以分开底字和覆笔。可据内容取译文，笔形仍存疑。',
          '作者引述的附件尚待落实。',
          '作者留下数学问题，译者另有论证。']
    for name,what in zip(TYPES.values(),defs):
        out.append(f"|{name}|{gcounts['互斥分项'][name]}|{fcounts['互斥分项'][name]}|{what}|")
    out+=['|合计|77|144|每组每面在上表各计一次。|','',
          f"其中 {gcounts['复核后仍待辨字或查考']} 组、{fcounts['复核后仍待辨字或查考']} 个文件面仍有旧字或出处待考。M173 另有一项作者设问。旧表未列疑点的 97 个文件面不在这张分类表中。这里的“已释”仅就旧问而言。已释组中另有五组共十面，其余问题见“同面另记”栏。",
          '',
          f"R1072 至 R1188 每四号一批，逐面登记去重后覆盖 {fcounts['R1072至R1188登记']} 个文件面。登记含整页、指定段和相关项，各自的范围见 CSV。旧表 144 个待核面中有 129 面列在这些批次中。另 15 面在编表时复看相应段落，分别为 F102、F103、F108 至 F110、M148、M149、M154 至 M156、M168、M169、M171 至 M173。下列读法同时引用 R750 及 R1036 起的既有校记，保留早期疑问。编表时还复看了补稿、删文和页间接缝。本表不表示每一面都重新通校，也不代表数学补证已通过外审。",
          '',
          'F 指旧法稿，M 指第 25 号馆稿，E 指合订英译，S 和 P 分别指单行英稿 EGAV1-2.ps 和 EGAV6.ps。页数从文件首页算起。F/M 配对按同一叶合读。M171 的末段及 F126、F136、F140 的另收删稿各另标一处，未重复计面。M173 仅涉及数学正文。']
    def page(k):
        if k.startswith('M') and k!='M173':
            return f'[{k}](https://grothendieck.umontpellier.fr/25.pdf#page={k[1:]})'
        return k
    for name in TYPES.values():
        out+=['',f'## {name}','','|文件面和校记|旧问|核对所得|余疑或另记|','|---|---|---|---|']
        for r in data:
            k,g=r['页键'],r['记录组']
            if k!=g or r['旧疑复核']!=name:
                continue
            pair=r['同叶异扫']
            who=page(k)+('、'+page(pair) if pair and pair!='F1' else '')
            note=r['旧疑未决'] or ('另记　'+r['同面另记'] if r['同面另记'] else '—')
            fields=[who+'　'+r['核对批次'],r['R1068待核'],r['证据与读法'],note]
            out.append('|'+'|'.join(x.replace('|','&#124;').replace('<','&lt;') for x in fields)+'|')
    out+=['','## 复核方法','',
         '用 Python 3 运行下列命令，默认只读核验。需在同目录放置 R1068 原表与 R1188 的 CSV、JSON、说明。可另指定合并全书的 TeX，以复核节选指纹、行号、同叶接缝、图式环境与 505 处普通互引、60 处带标签互引。底本核验可分别给出四个归档底本所在目录与馆稿文件位置。','',
         '~~~sh','python -B status_1188.py','python -B status_1188.py --tex R1188.tex --sources 03_sources --montpellier 25.pdf','~~~','',
         'R1188 节选行号从 1 起。先取 V-S 至 V-H 之前，后接 V-L 起直至 v28_deleted_addenda.tex 的结束标记并包含该行。取 UTF-8 无 BOM、LF 换行。SHA-256 为 '+TEX_HASH+'。旧表字段均照存，旧行号另加 R1068 前缀。表的 SHA-256 计 UTF-8 的 BOM，按 LF 换行。',
         '',
         '第 171 面旧打行可与同句重打的 est claire 对读。退文末六格的第二位是圆腹带右竖的 a，左边紧邻 c，第三位才有 l 的高竖，第四位为带点的 i。第 172 面的四格中只有前两处与同行 discriminant 的开头相似，后两格不依相邻的词补出。这里只补记读法，旧校本不作改动。']
    return '\n'.join(out)+'\n'
def verify(home,oldhome,book=None,sources=None,montpellier=None):
    meta=load(home/(BASE+'.json'))
    table=home/(BASE+'.csv')
    note=home/(BASE+'.md')
    require(normsha(table)==meta['table_sha256'],'表指纹')
    require(normsha(note)==meta['note_sha256'],'说明指纹')
    require(meta['baseline_sha256']==OLD_HASH and meta['section_sha256_utf8_lf']==TEX_HASH,'底稿指纹')
    data=rows(table)
    old=before(oldhome)
    require(len(data)==247,'总面数')
    idx={r['页键']:r for r in data}
    groups={r['记录组'] for r in data if r['R1068待核']}
    require(len(groups)==77 and sum(bool(r['R1068待核']) for r in data)==144,'旧疑范围')
    require(set(idx)==KEYS,'页键')
    for new,prev in zip(data,old):
        k=new['页键']
        g=new['记录组']
        require(list(new)==list(prev)+ADD and all(new[x]==prev[x] for x in prev),(k,'旧记录'))
        require(all(isinstance(x,str) and not x.lstrip().startswith(('=','+','-','@')) for x in new.values()),(k,'列内容'))
        require(bool(new['页标'])==bool(new['R1188节选行'])==(k not in BLANK),(k,'页标'))
        require(new['另见页标']==EXTRA.get(g,'') and bool(new['另见节选行'])==(g in EXTRA),(k,'补录'))
        if g in groups:
            require(new['旧疑复核'] in TYPES.values() and new['证据与读法'] and new['核对批次'],(k,'证据'))
            require(bool(new['旧疑未决'])==(new['旧疑复核']!=TYPES['定']),(k,'余疑'))
            require(not (new['旧疑未决'] and new['同面另记']),(k,'另记'))
            for n in new['核对批次'].split('、'):
                require(n.startswith('R') and n[1:] in meta['reports_sha256'],(k,n))
        else:
            require(new['旧疑复核']==('空白面' if k in BLANK else '原表未列疑点'),(k,'其余页'))
            require(not any(new[x] for x in ('证据与读法','旧疑未决','同面另记','核对批次')),(k,'其余页'))
        if k!=g:
            require(idx[g]['同叶异扫']==k and new['同叶异扫']==g,(k,'双扫'))
            for field in ADD:
                if field!='R1072至R1188登记':
                    require(new[field]==idx[g][field],(k,field))
    require(len({r['页标'] for r in data if r['页标']})==241 and sum(r['记录组']!=r['页键'] for r in data)==76,'页标数')
    pending_old={r['页键'] for r in data if r['R1068待核'] and not r['R1072至R1188登记']}
    require(pending_old==set('F102 F103 F108 F109 F110 M148 M149 M154 M155 M156 M168 M169 M171 M172 M173'.split()),'另核的十五面')
    require(summary(data)==meta['counts'],'分类统计')
    md=text(note)
    require(write_note(data,meta['counts'])==md,'说明与表')
    for k,v in re.findall(r'\[M(\d+)\]\(https://grothendieck.umontpellier.fr/25.pdf#page=(\d+)\)',md):
        require(k==v and ('M'+v) in idx,(k,v))
    for name in re.findall(r'\]\(([^()]+\.csv)\)',md):
        require((home/name).is_file() or (oldhome/name).is_file(),name)
    if book is not None:
        require(check_tex(book,data)==meta['section_counts'],'节选内容')
    for prefix,(name,_,_) in SRC.items():
        f=montpellier if prefix=='M' else (sources/name if sources else None)
        if f:
            require(rawsha(f)==meta['source_sha256'][name],(f,'底本指纹'))
    print('247 面，241 标，76 对，77 组旧疑共 144 面。')
    print(meta['counts']['合并双扫后'])
    print(meta['counts']['有定位的文件面'])
    print('表、说明、分类通过。', '全书互引通过。' if book is not None else '',flush=True)
def check_reports(home):
    digests=load(home/(BASE+'.json'))['reports_sha256']
    for n, h in digests.items():
        require(n.isdecimal() and 0 < int(n) <= 1188, '批次号')
        f=home/('R'+n+'.md')
        b=f.read_bytes().replace(b'\r\n',b'\n')
        if sha(b)==h:
            continue
        # 归档时下列三份校记在末尾附了指向复核表的链接，原稿之前已留指纹。
        require(n in ('1068','1084','1188'), f.name)
        body, sep, tail=b.partition('\n\n## 附表\n\n'.encode())
        require(sep and tail.strip() and sha(body+b'\n')==h, f.name)
    print(len(digests),'份校记的原文指纹相符。')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--dir',type=Path,default=D,help='新表所在目录')
    p.add_argument('--old',type=Path,help='R1068 表所在目录')
    p.add_argument('--tex',type=Path,help='带 R1188 非超平面稿的全书 TeX')
    p.add_argument('--sources',type=Path,help='四份归档底本所在目录')
    p.add_argument('--montpellier',type=Path,help='第 25 号馆稿')
    p.add_argument('--reports',action='store_true',help='校验同目录各批校记的原稿指纹')
    a=p.parse_args()
    if a.reports:check_reports(a.dir)
    book=text(a.tex) if a.tex else None
    verify(a.dir,a.old or a.dir,book,a.sources,a.montpellier)
if __name__=='__main__':
    main()
