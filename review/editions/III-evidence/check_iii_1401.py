"""复核第三卷解析整、雅各布森根、预进滤过及爆破换底。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1397 as prior

MARKS = prior.MARKS + ((1401, '的雅各布森根$J$模掉$\\mmB$后幂零'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1401] = 4161
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1401', {1401:4}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
