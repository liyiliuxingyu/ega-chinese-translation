"""复验第四章第二分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv2_1437 as review
import check_iv2_1465 as prior

EDITS = prior.EDITS + ((1469, 'after1469.csv', '4a37ffe4abc90376ab26ce7a744e83cca5f0615f75482fc5fe626db9f3719437'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
