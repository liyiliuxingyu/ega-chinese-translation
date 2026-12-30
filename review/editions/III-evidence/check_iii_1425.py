"""复核第三卷左阿廷环的雅各布森根与长度差。旧表、历次增补和程序须在同一目录。"""
import check_iii_960 as base
import check_iii_1421 as prior

MARKS = prior.MARKS + ((1425, '这也说明仅有右正合性时，长度不等式可以严格。'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1425] = 4161
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1425', {1425:6}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
