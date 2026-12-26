"""第二卷（8.8.4）与（8.8.5）典范态射的固有性与射影性。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1246.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1246
"""
import check_ii_1024 as base
import check_ii_1242 as prior

STEPS = dict(prior.STEPS)
STEPS[1246] = ('译者补证（用正次截面判别典范态射的固有性，待外审）。', 44, 3159, 1008,
               '751936449f2a2e90ed76546b6628a80676580549283bdcbacbf5e1f92441f81e')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
