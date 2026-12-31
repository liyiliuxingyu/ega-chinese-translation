"""复验第四章第二分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv2_1437 as review
import check_iv2_1457 as prior

EDITS = prior.EDITS + ((1461, 'after1461.csv', '59565df37eed068fe882caf78cf6b620f97ef9df692e25f80fdea6e23530c06e'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
