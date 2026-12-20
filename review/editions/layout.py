"""Local line/page break corrections for the compiled collection only."""
def adjust(src):
    # Older enumitem nextline implementations fail with updated LaTeX label hooks.
    src=src.replace('style=nextline','style=standard')
    changes=[
        (r'蕴含关系 d) $\Rightarrow$ a) $\Rightarrow$ b) $\Rightarrow$ c) 都是直接的。对最后一步，须用（4.6.10）',
         r'蕴含关系 $\,\mathrm{d)}\Rightarrow\mathrm{a)}\Rightarrow\mathrm{b)}\Rightarrow\mathrm{c)}$ 都是直接的。对最后一步，须用（4.6.10）'),
        (r'只须证明 $f(\Spec(\OO_{X,x}))=\Spec(\OO_{Y,y})$（1.10.3）。作基变换',
         r'只须证明 $f(\Spec(\OO_{X,x}))=\Spec(\OO_{Y,y})$（1.10.3）。\par 作基变换'),
        (r'据此订正。}左侧竖直箭头来自典范同态',r'据此订正。}左侧竖直箭头来自\allowbreak 典范同态'),
        (r'\subsection{预概形的射影极限上的有限表示预概形}',r'\subsection{预概形的射影极限上的有限表示预概形}\enlargethispage{1pt}')
    ]
    # Since R832 the image of the local spectrum is a displayed formula.
    if '% begin r832' in src:
        del changes[1]
    for old,new in changes:
        if src.count(old)!=1:
            raise ValueError(old)
        src=src.replace(old,new)
    return _line_breaks(src)


def _line_breaks(src):
    # Keep earlier stages reproducible. These changes act after all text edits.
    if r'\hypertarget{orig:IV4:101}{}' not in src:
        return src
    def single(old, new):
        nonlocal src
        if src.count(old) > 1:
            raise ValueError(old)
        src=src.replace(old,new)
    single(r'\footnote{译者补证。在（\hyperlink{new:0-IV:18.4.1}{18.4.1}）所说明的左右',
           r'\footnote{\raggedright 译者补证。在（\hyperlink{new:0-IV:18.4.1}{18.4.1}）所说明的左右')
    single(r"$(X_{(S')})_{(S'')}=X_{(S'')}$，或",
           r"$(X_{(S')})_{(S'')}\allowbreak =X_{(S'')}$，或")
    single(r'$X(Z)_T,Y(Z)_T,S(Z)_T$，即归结',
           r'$X(Z)_T,\allowbreak Y(Z)_T,\allowbreak S(Z)_T$，即归结')
    single(r'在一点处为 Cohen--Macaulay 的 $\OO_X$-模、Cohen--Macaulay $\OO_X$-模 &',
           r'\raggedright 在一点处为 \mbox{Cohen--Macaulay} 的 $\OO_X$-模、\mbox{Cohen--Macaulay} $\OO_X$-模 &')
    if r'\hypertarget{orig:IV.3:242}{}' in src:
        # Start the running head afresh after the contents of fascicle 2.
        anchor=r'\hypertarget{leaf:IV.3:1}{}'
        single(anchor,anchor+r'\markboth{第四章第三分册}{第四章第三分册}')
        line=r'具体地，仍用上文多项式基变换后的记号'
        single(line,r'\enlargethispage{1.5pt}'+line)
        if '% begin r832' in src:
            # The new paragraph now says 换底. Keep the footnote rule inside the page.
            line='具体地，仍用上文多项式换底后的记号'
            single(line,r'\enlargethispage{1pt}'+line)
            # A break at the link start left a PDF annotation open across a footnote.
            ref=r'引理 \hyperlink{new:V-S:8.1}{8.1}'
            single('依'+ref+' 末尾的任意次数版本',r'依\mbox{'+ref+'} 末尾的任意次数版本')
    title='光滑态射、非分歧态射与平展态射的局部刻画及无穷小刻画'
    single(r'\subsection{'+title+r'}\label{toc:iv4:29}',
           r'\subsection['+title+r']{'+title.replace('的局部',r'的\\局部')+r'}\label{toc:iv4:29}')
    for prefix in (r'\notationitem{$K^{i,\bullet},\allowbreak\ K^{\bullet,j},',
                   r"\textit{Alexandre Grothendieck's EGA V. Translation and Editing"):
        lines=[line for line in src.splitlines() if line.startswith(prefix)]
        if len(lines)==1:
            line=lines[0]
            printed=line
            if prefix.startswith(r'\notationitem'):
                printed=printed.replace(r',\allowbreak\ Z_{\mathrm I}^p(K^{\bullet,j})',
                                        r',$\newline $Z_{\mathrm I}^p(K^{\bullet,j})')
            single(line,r'{\raggedright '+printed+r'\par}')
    return src
