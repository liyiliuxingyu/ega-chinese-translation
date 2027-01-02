"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1585 as prior

EDITS = prior.EDITS + ((1589, 'after1589.csv', 'c67b23aa95ac7358a975e8727db41f19aaec886c01eed11752de5a27a1fc4f36'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
