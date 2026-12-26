"""第二卷（2.7.3，ii）检验高次消失所需的最少移次数。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1226.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1226
"""
import check_ii_1024 as base
import check_ii_1222 as prior

STEPS = dict(prior.STEPS)
STEPS[1226] = ('译者补证（固定分次环时移次的选取，待外审）。', 11, 3121, 1005,
               '6925dac49af26ef90c183a519772edb72822e52671ef3fece2a6eddb3dde0986')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
