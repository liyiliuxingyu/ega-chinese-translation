"""复核第三卷各阶商层与零化理想。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1417 as prior

MARKS = prior.MARKS + ((1421, '每个次数为$d$的单项式都被某个$a_i^{e_i}$整除'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1421] = 4161
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1421', {1421:4}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
