"""第四章（11.9.8）整环之间的自由换底反例，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1010 as prior

MARKS = prior.MARKS + ((1014, '分离族在两个整环之间的自由换底'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1014] = (5043, 4296)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1014, Path(__file__).with_name('after1014.csv'), 17),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
