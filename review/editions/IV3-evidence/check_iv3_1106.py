"""第四章（15.7.10）及（15.7.11）商拓扑的换底检验，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1102 as prior

MARKS = prior.MARKS + ((1106, '同胚在换底后不再是拓扑商'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1106] = (5166, 4410)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1106, Path(__file__).with_name('after1106.csv'), 14),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
