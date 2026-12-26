"""第二卷（7.3.5）至（7.3.7）有理截面的逐点延拓判据。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1270.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1270
"""
import check_ii_1024 as base
import check_ii_1266 as prior

STEPS = dict(prior.STEPS)
STEPS[1270] = ('译者补证（用射影直线检验有理截面的延拓，待外审）。', 31, 3195, 1019,
               'fedf08248d47e47ad1acf67828e2fb2655233b3a534c8cc4f26aa0e7ce055b84')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
