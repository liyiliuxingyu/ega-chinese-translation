"""复验第四章第二分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv2_1437 as review
import check_iv2_1461 as prior

EDITS = prior.EDITS + ((1465, 'after1465.csv', '74fc4289e3fb5576ce99b78017c87cd3a51a7b0908547d4608a94cb8bc7f2559'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
