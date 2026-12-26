"""第二卷（2.8.14）分次同态与同态层的基变换。
与第二卷原表和此前各次增补同目录。
在仓库根目录运行
python review/editions/II-evidence/check_ii_1262.py BOOK.tex --strict --sources archive_20261121/03_sources --revision 1262
"""
import check_ii_1024 as base
import check_ii_1258 as prior

STEPS = dict(prior.STEPS)
STEPS[1262] = ('译者补证（由分次同态的基变换判别平坦性，待外审）。', 20, 3185, 1013,
               'f5297f132faf6c680a2dccefae172c01dd4c4605b1593d17fc8687edd7f2623c')


def baseline(bound):
    return base.tables_at(bound, STEPS)


def verify(path, strict=False, sources=None, pixels=False, required=None):
    base.check(path, strict, sources, pixels, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
