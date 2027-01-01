"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1565 as prior

EDITS = prior.EDITS + ((1569, 'after1569.csv', '4633afbd732e243ba7e264c92ce04a222141a9a7dc5b775220b7c02fa81683a7'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
