"""第四章（14.5.7）正则曲线的浸入与正规分支的反例，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1070 as prior

MARKS = prior.MARKS + ((1074, '浸入所需的正则曲线'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1074] = (5109, 4361)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1074, Path(__file__).with_name('after1074.csv'), 17),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
