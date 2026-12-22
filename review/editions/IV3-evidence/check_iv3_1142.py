"""第四章（14.3.9，ii）普遍开点集与底空间的诺特性，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1138 as prior

MARKS = prior.MARKS + ((1142, '普遍开点集与底空间的诺特性'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1142] = (5229, 4470)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1142, Path(__file__).with_name('after1142.csv'), 26),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
