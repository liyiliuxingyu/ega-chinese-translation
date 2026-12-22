"""第四章（13.2.9）维数不等式两端之差，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1054 as prior

MARKS = prior.MARKS + ((1058, '用纤维中有限多个点求维数之差'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1058] = (5090, 4343)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1058, Path(__file__).with_name('after1058.csv'), 14),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
