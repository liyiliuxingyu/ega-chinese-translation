"""第四章（11.9.11）任意平坦换底下分离性的逐点判据，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1014 as prior

MARKS = prior.MARKS + ((1018, '平坦换底与逐点检验'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1018] = (5046, 4299)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1018, Path(__file__).with_name('after1018.csv'), 14),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
