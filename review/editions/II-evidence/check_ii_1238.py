"""第二卷（3.4.3，ii）与（8.14.11）高次消失的统一界。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1238.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1238
"""
import check_ii_1024 as base
import check_ii_1234 as prior

STEPS = dict(prior.STEPS)
STEPS[1238] = ('译者补证（底空间与高次消失的统一界，待外审）。', 23, 3135, 1008,
               'e41856be6c3274068a8fc298a3d7f046a66f55b01e134ce3459044979311f96b')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
