"""第四章（15.7.6，d）赋值环谱的端点与分离性，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1094 as prior

MARKS = prior.MARKS + ((1098, '赋值环谱中间点的作用'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1098] = (5152, 4397)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1098, Path(__file__).with_name('after1098.csv'), 34),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
