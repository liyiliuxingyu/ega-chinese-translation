"""核对第三卷第一分册（0，11.6.4.2）的译注和原页。旧表与此前各次增补须在同一目录。"""
import check_iii_960 as base
import check_iii_1020 as prior

MARKS = prior.MARKS + ((1274, '后直接接括号。译文依上式和下条显写双函子'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1274] = 4160
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1274', {1274:3}),)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    base.main(verify)
