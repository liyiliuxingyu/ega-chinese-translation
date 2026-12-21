"""沿用 R1004 的复核标准，增核第三卷（5.4.6）后的幂零加厚补证。"""
import check_iii_1004 as prior

MARKS = prior.MARKS + ((1008,'幂零加厚的代数化'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1008] = 4154
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1008', {1008:48}),)


def verify(book, strict=False, sources=None, required=None):
    prior.prior.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    prior.prior.main(verify)
