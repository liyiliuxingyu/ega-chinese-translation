"""第四章（15.2.4，v）与（15.3.4，ii）逐分支选择赋值环，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1134 as prior

MARKS = prior.MARKS + ((1138, '逐分支选择赋值环与提升点'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1138] = (5222, 4463)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1138, Path(__file__).with_name('after1138.csv'), 37),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
