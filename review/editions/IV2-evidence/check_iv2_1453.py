"""复验第四章第二分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv2_1437 as review
import check_iv2_1449 as prior

EDITS = prior.EDITS + ((1453, 'after1453.csv', '3fdd52468ff0739d9da8ad6e9fb95e55d58e2a0c2c8b1812a148380e58a6cb41'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
