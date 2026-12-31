"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1497 as prior

EDITS = prior.EDITS + ((1501, 'after1501.csv', 'eafcb6086d2360d19ea1064bcd16e48f71289d15c82ead33aa9bc80ec43e8bfa'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
