"""沿用 R960 复核器，增核第三卷（7.4.8）后的比较定理。"""
import check_iii_960 as prior

MARKS = prior.MARKS + ((1004,'两种完备化比较的共同推广'),)
TOTAL = dict(prior.TOTAL)
TOTAL[1004] = 4137
SUPPLEMENTS = prior.SUPPLEMENTS + (('after1004', {1004:22}),)


def verify(book, strict=False, sources=None, required=None):
    prior.check(book, strict, sources, MARKS, TOTAL, SUPPLEMENTS, required)


if __name__ == '__main__':
    prior.main(verify)
