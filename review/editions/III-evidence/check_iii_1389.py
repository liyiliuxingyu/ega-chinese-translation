"""复核第三卷固有形式态射的上同调与商模的分次化。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1385 as prior

MARKS = prior.MARKS + ((1389, '下一句右端的上同调原印作'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1389] = 4160
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1389', {1389:7}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
