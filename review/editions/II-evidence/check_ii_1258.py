"""第二卷（3.1.10）与（3.1.11）零次代数和齐次谱的射影性。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1258.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1258
"""
import check_ii_1024 as base
import check_ii_1254 as prior

STEPS = dict(prior.STEPS)
STEPS[1258] = ('译者补证（由高次分量判别齐次谱的射影性，待外审）。', 27, 3180, 1009,
               '675a525e454cd002c1982c34287ca4b826d4ec26ce9a228a985e63be1b0101f5')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
