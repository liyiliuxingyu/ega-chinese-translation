"""复验第四章第二分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv2_1437 as review
import check_iv2_1453 as prior

EDITS = prior.EDITS + ((1457, 'after1457.csv', 'f279e605256331ead974c6365fa4b9d9166788acfd1a0f255340fe7d20c26eac'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
