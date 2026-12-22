"""第四章（11.9.8）至（11.9.11）中保持所有分离族的诺特底环，与前次核验脚本和表格同目录使用。"""
from pathlib import Path
import check_iv3_998 as base
import check_iv3_1018 as prior

MARKS = prior.MARKS + ((1022, '保持所有分离族的诺特底环'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1022] = (5051, 4304)
SUPPLEMENTS = prior.SUPPLEMENTS + ((1022, Path(__file__).with_name('after1022.csv'), 17),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
