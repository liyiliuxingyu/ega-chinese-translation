"""第二卷（6.5.4）由范数恢复特征系数的条件。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1266.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1266
"""
import check_ii_1024 as base
import check_ii_1262 as prior

STEPS = dict(prior.STEPS)
STEPS[1266] = ('译者补证（剩余域的大小与两种有限平展换底，待外审）。', 18, 3190, 1014,
               'c20fdaf9e88f98a084eeddea2477339a79c5ea5b2861bdada7366d6d34961681')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
