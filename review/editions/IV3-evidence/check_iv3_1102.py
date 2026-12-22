"""第四章（15.7.9）至（15.7.11）的有限型假设，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1098 as prior

MARKS = prior.MARKS + ((1102, '有限型情形所需的闭集与开邻域'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1102] = (5162, 4406)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1102, Path(__file__).with_name('after1102.csv'), 29),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
