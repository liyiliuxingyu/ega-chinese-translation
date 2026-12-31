"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1529 as prior

EDITS = prior.EDITS + ((1533, 'after1533.csv', '8f01d4d545bdbd95313c6256391ab8b23004735838ef4fb2c9889d8c42a20d94'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
