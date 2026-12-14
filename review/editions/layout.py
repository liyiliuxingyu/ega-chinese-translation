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
    for old,new in changes:
        if src.count(old)!=1:
            raise ValueError(old)
        src=src.replace(old,new)
    return src
