"""第四章（9.8.9.1）同时准素骨架中的标记与长度，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1066 as prior

MARKS = prior.MARKS + ((1070, '同时准素骨架中的长度'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1070] = (5104, 4357)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1070, Path(__file__).with_name('after1070.csv'), 11),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
