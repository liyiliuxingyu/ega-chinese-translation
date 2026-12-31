"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1505 as prior

EDITS = prior.EDITS + ((1509, 'after1509.csv', '0696136ae5e992ae89822e4b8650cc36dec640f45d5b81c71eafe43214c17eaa'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
