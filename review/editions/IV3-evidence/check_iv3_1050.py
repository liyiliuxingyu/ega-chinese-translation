"""第四章（15.3.4，ii）有限自由且源约化的多分支反例，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1046 as prior

MARKS = prior.MARKS + ((1050, '有限自由族的多个约化分支'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1050] = (5082, 4335)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1050, Path(__file__).with_name('after1050.csv'), 13),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
