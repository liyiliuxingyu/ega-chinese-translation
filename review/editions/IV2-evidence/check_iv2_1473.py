"""复验第四章第二分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv2_1437 as review
import check_iv2_1469 as prior

EDITS = prior.EDITS + ((1473, 'after1473.csv', 'b30b1a6de8cbcf52f6da7d7d9f9bda0058d1ac2bbd2b2326799be50a3ced7b36'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
