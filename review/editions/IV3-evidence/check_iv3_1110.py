"""第四章（15.5.1，i、ii）的点数与有理性，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1106 as prior

MARKS = prior.MARKS + ((1110, '互异的几何点与截面的延拓'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1110] = (5170, 4413)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1110, Path(__file__).with_name('after1110.csv'), 17),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
