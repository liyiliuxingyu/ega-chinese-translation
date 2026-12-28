"""复核第三卷平坦性的三个根及两项作者改字。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1274 as prior

MARKS = prior.MARKS + ((1385, '$A$诺特，$\\frJ$包含于$A$的雅各布森根，且$M$为有限型模。'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1385] = 4160
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1385', {1385:2}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
