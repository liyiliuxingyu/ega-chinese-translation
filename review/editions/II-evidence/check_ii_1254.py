"""第二卷（8.13.4，ii）齐次化的饱和与生成判别。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1254.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1254
"""
import check_ii_1024 as base
import check_ii_1250 as prior

STEPS = dict(prior.STEPS)
STEPS[1254] = ('译者补证（齐次化后何时仍为生成系，待外审）。', 17, 3171, 1009,
               'b04331ee78566a0bdf61b332cc2e4c10d2fb59164c5ceea50d395a00b166b43b')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
