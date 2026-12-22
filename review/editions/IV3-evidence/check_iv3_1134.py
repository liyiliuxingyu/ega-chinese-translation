"""第四章（15.5.1，iii）以有限态射判别几何单支性，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1130 as prior

MARKS = prior.MARKS + ((1134, '几何单支性与有限态射的分支'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1134] = (5209, 4450)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1134, Path(__file__).with_name('after1134.csv'), 26),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
