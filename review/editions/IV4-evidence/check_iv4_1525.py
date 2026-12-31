"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1521 as prior

EDITS = prior.EDITS + ((1525, 'after1525.csv', 'ca46d0392c1e0716136e4885e5fa891ca55e32c908343896987227059df847bb'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
