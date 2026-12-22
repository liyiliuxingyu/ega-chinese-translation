"""第四章（15.5.4）的几何连通分支数与同分支关系，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1114 as prior

MARKS = prior.MARKS + ((1118, '同一几何连通分支所定的关系'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1118] = (5182, 4424)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1118, Path(__file__).with_name('after1118.csv'), 14),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
