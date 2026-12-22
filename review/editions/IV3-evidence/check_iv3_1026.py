"""第四章（12.2.3，vi）取结构层时的普遍开反例，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1022 as prior

MARKS = prior.MARKS + ((1026, '结构层与二重直线'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1026] = (5054, 4307)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1026, Path(__file__).with_name('after1026.csv'), 12),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
