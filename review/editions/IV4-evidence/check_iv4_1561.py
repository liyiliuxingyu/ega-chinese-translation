"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1557 as prior

EDITS = prior.EDITS + ((1561, 'after1561.csv', '1464c3397e30cc7c56bdc9fbc288fe50ef06c6546266760131bfce36ad744088'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
