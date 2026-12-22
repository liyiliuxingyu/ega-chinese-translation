"""第四章（13.2.10）逆命题与正规化上闭点的高度，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1058 as prior

MARKS = prior.MARKS + ((1062, '用正规化上各闭点的高度判定逆命题'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1062] = (5097, 4350)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1062, Path(__file__).with_name('after1062.csv'), 22),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
