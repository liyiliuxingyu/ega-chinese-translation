"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1581 as prior

EDITS = prior.EDITS + ((1585, 'after1585.csv', 'b765eb5342c3c860def3dfc632260b18321a2b7b070c2b0d7c4ddafd8890ec4d'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
