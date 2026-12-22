"""第四章（15.1.4，ii）二维正规底上的普通长度反例，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1042 as prior

MARKS = prior.MARKS + ((1046, '正规底上的普通长度与几何长度'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1046] = (5078, 4331)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1046, Path(__file__).with_name('after1046.csv'), 19),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
