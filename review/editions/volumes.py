"""Rebuild a collection, individual volumes and the fragment without editing the base."""
import argparse
import concurrent.futures
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from build import assemble, digest, STAGES, check_tex_end
from layout import adjust

NAMES = {'I':'第一卷', 'II':'第二卷', 'III':'第三卷', 'IV':'第四卷', 'V':'第五卷预备笔记（残稿）'}
ENTRIES = [
    '% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex',
    r'\renewcommand{\newscope}{0-IV}'+'\n% BEGIN continuations/v28_ch0_14_15a.tex',
    '% BEGIN text/ch1.tex', '% BEGIN text/ch2.tex', '% BEGIN text/ch3_01_05.tex',
    '% BEGIN continuations/v28_iv1_intro_1_2.tex',
    r'\setcounter{secnumdepth}{-2}'+'\n'+r'\part{预备笔记：已译部分}',
    r'\backmatter', '% BEGIN backmatter/volume_I.tex', '% BEGIN backmatter/volume_II.tex',
    '% BEGIN backmatter/volume_III_1.tex', '% BEGIN backmatter/v28_iv1_front.tex',
    r'\setcounter{secnumdepth}{-2}'+'\n'+r'\part{译稿来源与版本记录}']
# Start marker inclusive, end exclusive. Each numbered piece is used exactly once.
PIECES = {'I': (0,3,9), 'II': (4,10), 'III': (1,5,11), 'IV': (2,6,12), 'V': (7,)}

def local_links(body, vol, keep_prelim=True, keep_iii2=True):
    """Leave the printed text of inter-volume references, including nested TeX."""
    labels=set(re.findall(r'\\label\{([^{}]+)\}',body))
    explicit=set(re.findall(r'\\hypertarget\{([^{}]+)\}',body))
    if keep_prelim:
        # The preliminary chapter is distributed over I, III and IV.
        # These destinations are emitted by TeX macros, not literal targets.
        if vol=='III':
            explicit.update('para:0:'+n for n in re.findall(
                r'\\ega(?:par|statement)\{((?:8|9|1[0-3])\.[\d.]+)\}',body))
        if vol in ('IV','V') or (vol=='III' and keep_iii2):
            scopes=re.split(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}',body)
            for scope,part in zip(scopes[1::2],scopes[2::2]):
                explicit.update('new:'+scope+':'+n for n in re.findall(
                    r'\\ega[ps]\{([\d.]+)\}',part))
    def replace(m):
        key=m[1] or m[2]
        if '#' in key:
            return m[0]
        if m[2]:
            keep=key in labels
        else:
            keep=key in explicit or (
                (vol=='I' and key.startswith(('para:0:','para:1:'))) or
                (vol=='II' and key.startswith(('errata:I:', 'para:2:'))) or
                (vol=='III' and key.startswith(('errIII:', 'para:3:'))) or
                (vol=='IV' and key.startswith('new:IV-')))
        return m[0] if keep else ''
    return re.sub(r'\\(?:hyperlink\{([^{}]+)\}|hyperref\[([^\]]+)\])(?=\{)',replace,body)

def split(book,stage):
    offsets=[]
    for key in ENTRIES:
        if book.count(key)!=1:
            raise ValueError(key)
        offsets.append(book.index(key))
    assert offsets==sorted(offsets)
    assert sorted(n for seq in PIECES.values() for n in seq)==[i for i in range(13) if i!=8]
    blocks=[book[a:b] for a,b in zip(offsets,offsets[1:])]
    pre=book.partition('% END preamble.tex')[0]
    for vol,indices in PIECES.items():
        title=NAMES[vol]
        body=''
        for n in indices:
            if n in (1,2):
                body+=r'\setcounter{chapter}{-1}\chapter{预备知识（续）}'+'\n'
                if n==2:
                    body+=r'\setcounter{section}{13}'+'\n'
            if n>=9:
                body+='\\backmatter\n'
            body+=blocks[n]
        short=stage.upper()
        yield 'EGA-'+vol, (pre+r"""
\hypersetup{pdftitle={代数几何基础·"""+title+' '+short+r"""},pdfsubject={中文译校工作稿}}
\title{代数几何基础\\[.5em]"""+title+r"""\\[1em]\large 中文译校工作稿\quad """+short+r"""}
\begin{document}
\frontmatter
\maketitle
\head{分卷说明}
这是按原卷次从合订工作稿分排的译文，尚有未译、未核及待考处。原印页码与本册页码分列。各原分册所载的第0章各节随相应卷排入。跨卷引文保留印字，请在合订稿中查找跳转链接。书末的译稿来源、署名及版本记录汇见合订稿。各项校订的范围及依据见随附的逐页表和校记。
""" + (r'\par 本册仅收现有预备笔记中已译的部分，不代表正式刊行的第五卷。' if vol=='V' else '')+r"""
\tableofcontents
\mainmatter
"""+local_links(body,vol,'r93' in STAGES[:STAGES.index(stage)+1],
               'r106' in STAGES[:STAGES.index(stage)+1])+'\n\\end{document}\n')

def run(cmd,folder,log,env):
    with log.open('wb') as f:
        result=subprocess.run(cmd,cwd=folder,stdout=f,stderr=subprocess.STDOUT,env=env)
    if result.returncode:
        raise RuntimeError(str(log)+'\n'+log.read_bytes()[-1800:].decode('utf8','replace'))

def typeset(tex,env):
    base=tex.stem
    folder=tex.parent/('temp-'+base)
    folder.mkdir(exist_ok=False)
    shutil.copyfile(tex,folder/tex.name)
    counts=[]
    for i in range(1,6):
        last=folder/f'pass{i}.txt'
        run(['xelatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode',
            '-file-line-error','-no-pdf',tex.name],folder,last,env)
        transcript=last.read_text('utf8',errors='replace')
        m=re.search(r'Output written on .*?\((\d+) pages?',transcript)
        if not m: raise ValueError(str(last))
        counts.append(int(m[1]))
        log=(folder/(base+'.log')).read_text('utf8',errors='replace')
        if i>=3 and counts[-2]==counts[-1] and not re.search(
                r'Rerun to get|Label\(s\) may have changed|Rerun LaTeX',log,re.I):
            break
    check_tex_end(log)
    convert=folder/'convert.txt'
    run(['xdvipdfmx','-o',base+'.pdf',base+'.xdv'],folder,convert,env)
    checks={key:len(re.findall(pat,log,re.I)) for key,pat in {
        'overflow':r'Overfull \\[hv]box','missing':r'Missing character:',
        'undefined':r'undefined references|Reference .+ undefined|undefined citations',
        'duplicate':r'multiply defined|same identifier|duplicate destination',
        'unstable':r'Rerun to get|Label\(s\) may have changed|Rerun LaTeX',
        'underfull':r'Underfull \\[hv]box','font':r'LaTeX Font Warning'}.items()}
    checks['conversion']=len(re.findall(r'warning|error|undefined|nonexistent',convert.read_text(
        'utf8',errors='replace'),re.I))
    print(base,counts,checks,flush=True)
    pdf=folder/(base+'.pdf')
    if counts[-2]!=counts[-1] or any(n for k,n in checks.items() if k not in ('underfull','font')):
        raise ValueError(f'请检查 {folder}')
    shutil.copyfile(pdf,tex.with_suffix('.pdf'))
    return dict(passes=counts,warnings=checks,tex_sha256=digest(tex.read_bytes()),pdf_sha256=digest(pdf.read_bytes()))

def paginate(book,stage):
    # R1504 The link in the last footnote of IHES 1.1, leaf 3, spans
    # a page break and overlaps the first link of the following page.
    if 'r1504' in STAGES[:STAGES.index(stage)+1]:
        ref=r'\hyperlink{ih:plan:4}{次面首行}'
        line='末行停在 notes，接'+ref+'。'
        if book.count(line)!=1:raise ValueError(line)
        book=book.replace(line,line.replace(ref,r'\mbox{'+ref+'}'))
    # R1216 Keep the lemma number and its link together across the footnoted page break.
    if 'r1216' in STAGES[:STAGES.index(stage)+1]:
        ref=r'\hyperlink{new:V-H:13.3}{13.3}'
        line='因此可以应用 '+ref+' 的原有形式'
        if line in book:
            if book.count(line)!=1:raise ValueError(line)
            book=book.replace(line,line.replace(ref,r'\mbox{'+ref+'}'))
    # At R1184 the link crosses a page break containing live footnote links.
    if 'r1184' in STAGES[:STAGES.index(stage)+1]:
        ref=r'\hyperlink{note:VH:12:connected}{分支连通性的证明}'
        line='由'+ref+'知'
        if line in book:
            if book.count(line)!=1:raise ValueError(line)
            book=book.replace(line,line.replace(ref,r'\mbox{'+ref+'}'))
    # In R1088 the page with IV (13.3.6) and IV (13.3.7) is 0.91 pt too tall in both editions.
    # The natural gap stays unchanged. Allow up to 2 pt of vertical shrinkage here.
    if 'r1088' in STAGES[:STAGES.index(stage)+1]:
        pos=r'逆向论证末句所引'
        if book.count(pos)!=1:raise ValueError(pos)
        book=book.replace(pos,r'\vspace{0pt minus 2pt}'+pos)
    # Extra proof in R32 moves the two displays in III (4.5.1) to the
    # foot of a page. Let the space before the proposition shrink if needed.
    if 'r32' in STAGES[:STAGES.index(stage)+1]:
        pos=r'\egastatement{4.5.1}{命题}'
        if book.count(pos)!=1:raise ValueError(pos)
        book=book.replace(pos,r'\vspace{0pt minus 2pt}'+pos)
    # The last display of IV (16.6.1) exceeded the page by 1.0208 pt
    # in both the combined and the fourth volume. Keep the natural gap.
    if 'r221' in STAGES[:STAGES.index(stage)+1]:
        pos=r'\subsection{\texorpdfstring{$p$}{p} 次微分层与外微分}'
        if book.count(pos)!=1:raise ValueError(pos)
        book=book.replace(pos,r'\vspace{0pt minus 2pt}'+'\n'+pos)
    # Keep IV (18.8.8.1) and its translator's note together. In R448
    # the first line of the note exceeded the page by 0.7727 pt.
    if 'r448' in STAGES[:STAGES.index(stage)+1]:
        pos=r'\egap{18.8.8.1}'
        if book.count(pos)!=1:raise ValueError(pos)
        book=book.replace(pos,r'\Needspace{8\baselineskip}'+'\n'+pos)
    if 'r576' in STAGES[:STAGES.index(stage)+1]:
        # Let short pages leave white space at the foot rather than stretch
        # the spaces around formulas. Keep the class's fonts and text block.
        book=book.replace('% END preamble.tex',
                          r'\AtBeginDocument{\raggedbottom}'+'\n% END preamble.tex',1)
        heading='对固有态射的应用　III．Euler--Poincaré 特征数与 Hilbert 多项式的不变性'
        book=book.replace(r'\subsection{'+heading+'}',
                          r'\subsection['+heading+']{'+heading.replace('　III',r'\\III')+'}')
        table='下列页码均为第三分册原印页码。\n'+r'\begin{longtable}{@{}p{.105\linewidth}p{.69\linewidth}r@{}}'
        book=book.replace(table,table.replace('.105','.12').replace('.69','.675'))
        # Local right-margin stretch accommodates long indivisible math text.
        for prefix in [r'也交换。由 $g_1=g_2$',r'这时各 $A(U)$-模 $\bTor_n',
                       r'然而，\(\Spec(\OO_{X,x})\) 的开集只有',
                       r'特别地，当 $(U_\lambda)$ 是点 $z\in X$ 的各开邻域所成的族时',
                       r'其中 $1/(uv)$ 给出非零类。若不然，通分即得']:
            if prefix not in book:
                continue
            if book.count(prefix)!=1:raise ValueError(prefix)
            i=book.index(prefix)
            j=book.index('\n\n',i)
            book=(book[:i]+r'\begingroup\rightskip=0pt plus 1.6em\relax '+
                  book[i:j]+r'\par\endgroup'+book[j:])
        for marker in [r'\footnote{\textbf{作者后出勘误。}（《勘误与增补》清单三B\hyperlink{err3b:48}',
                       r'\transnote{此处照录清单的两个改向',
                       r'\cmt{V20-EXT004}{本段及下文沿用原稿的像维数简记']:
            i=marker.rindex('{')+1 if marker.startswith(r'\cmt') else marker.index('{')+1
            book=book.replace(marker,marker[:i]+r'\raggedright '+marker[i:])
    if 'r608' in STAGES[:STAGES.index(stage)+1]:
        # Match the other archive notices. Long URLs otherwise leave loose lines.
        entry=r"\begin{quote}\small"+"\n© Publications mathématiques de l'I.H.É.S., 1961,"
        if book.count(entry)!=1:raise ValueError(entry)
        book=book.replace(entry,entry.replace(r'\small',r'\small\raggedright'))
    return book

def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('stage',nargs='?',choices=STAGES,default=STAGES[-1])
    cli.add_argument('--only',nargs='+',choices=['single',*NAMES])
    cli.add_argument('--out',type=Path,default=Path('dist'))
    cli.add_argument('--jobs',type=int,default=2)
    cli.add_argument('--tex-only',action='store_true')
    cli.add_argument('--local-format',action='store_true')
    cli.add_argument('--keep-logs',action='store_true')
    args=cli.parse_args()
    folder=(args.out/args.stage).resolve()
    folder.mkdir(parents=True,exist_ok=False)
    env=os.environ.copy()
    with tempfile.TemporaryDirectory(dir=folder) as temp:
        if args.local_format and not args.tex_only:
            run(['xetex','-ini','-jobname=xelatex','-progname=xelatex','-interaction=nonstopmode',
                '-halt-on-error','*xelatex.ini'],temp,Path(temp)/'format.txt',env)
            env['TEXFORMATS']=Path(temp).as_posix()+os.pathsep
        book=paginate(adjust(assemble(args.stage)[0]),args.stage)
        files=[]
        for key,src in [('single',collection(book,args.stage)),*split(book,args.stage)]:
            if args.only and key.split('-')[-1] not in args.only:continue
            path=folder/(key+'.tex')
            path.write_bytes(src.encode('utf8'))
            files.append(path)
        if args.tex_only:return
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
            jobs={p:pool.submit(typeset,p,env) for p in files}
            reports={p.stem:job.result() for p,job in jobs.items()}
        (folder/'audit.json').write_text(json.dumps(reports,indent=2)+'\n',encoding='utf8')
        photos=sorted([*folder.glob('*.tex'),*folder.glob('*.pdf'),folder/'audit.json'])
        (folder/'SHA256SUMS').write_bytes(''.join(
            digest(p.read_bytes())+'  '+p.name+'\n' for p in photos).encode())
        if not args.keep_logs:
            for p in files:shutil.rmtree(folder/('temp-'+p.stem))

def collection(book,stage):
    # A page break inside this reference left an annotation open over a footnote.
    if 'r928' in STAGES[:STAGES.index(stage)+1]:
        ref=r'\hyperlink{err3b:46}{清单三 B 第 46 项}'
        line='第四分册第 358 页'+ref+'补入局部有限表示'
        if line in book:
            if book.count(line)!=1:raise ValueError(line)
            book=book.replace(line,line.replace(ref,r'\mbox{'+ref+'}'))
    title='代数几何基础·中文译校工作稿 '+stage.upper()
    if '第九十九版中文译校合订本' in book:
        a=book.index('% END preamble.tex\n')+len('% END preamble.tex\n')
        b=book.index(r'\begin{document}',a)
        front=(r'\hypersetup{pdftitle={'+title+r'},pdfsubject={按原印逐页回校中的中文工作稿}}'+'\n'+
            r'\title{代数几何基础\\中文译校合订本\\[1em]\large 第九十九版合校工作稿 '+stage.upper()+'}\n')
        info=(r'\head{接续校订说明}\noindent 本稿由第九十七版底稿、第九十八和第九十九版校订及后续校记合并重建。'+
            r'接续进度截至 '+stage.upper()+r'，各页的译校状态见随附进度表。部分内容尚未逐页复核，第五卷预备笔记仍有缺文。'+
            r'\par\medskip\noindent\textbf{第九十九版及以前的编排与收录说明}\par '+
            r'以下保留各旧版的工作记录。所说的本版、下一处和页码均以当时版本为准。\par')
        return (book[:a]+front+book[b:]).replace(r'\head{本版编排与收录说明}',info,1)
    return book.replace(r'\begin{document}',r'\hypersetup{pdftitle={'+title+
        r'},pdfsubject={按原印逐页回校中的中文工作稿}}'+'\n'+
        r'\title{代数几何基础\\中文译校工作稿\\[1em]\large 第九十七版接续校本 '+stage.upper()+
        '}\n'+r'\begin{document}',1).replace(r'\head{本版编排与收录说明}',
        r'\head{接续校订说明}\noindent 本稿按第九十七版底稿和主分支接续校记重建，进度截至 '+
        stage.upper()+r'。各底本的逐页记录见随附的进度表，已译范围内也有尚待核实的内容。'+
        r'\par\medskip\noindent\textbf{第九十七版及以前的编排与收录说明}\par',1)

if __name__=='__main__':
    main()
