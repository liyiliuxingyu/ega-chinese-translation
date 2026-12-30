"""复验第四章第二分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv2_1437 as review
import check_iv2_1441 as prior

EDITS = prior.EDITS + ((1445, 'after1445.csv', '2504a119256b23ea5cf006cf42ea678f456b3b68fdd1f0817509139719865afa'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
