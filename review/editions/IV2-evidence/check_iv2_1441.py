"""复验第四章第二分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv2_1437 as review
import check_iv2_1437 as prior

EDITS = prior.EDITS + ((1441, 'after1441.csv', '71d0161a2c83d6bd51d34bef7f6f06a35a8d2b31071113d9459d44e5df01be39'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
