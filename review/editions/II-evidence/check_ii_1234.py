"""第二卷（2.5.13）同态层比较中的有限表示条件。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1234.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1234
"""
import check_ii_1024 as base
import check_ii_1230 as prior

STEPS = dict(prior.STEPS)
STEPS[1234] = ('译者补证（同态层比较与有限表示，待外审）。', 20, 3131, 1006,
               '2bedd67bf30fb2fb47a4bee9e3ce7e36fa5fabacd8d3183622e8997fab492b31')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
