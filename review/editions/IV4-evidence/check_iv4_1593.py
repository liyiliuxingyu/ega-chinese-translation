"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1589 as prior

EDITS = prior.EDITS + ((1593, 'after1593.csv', '24831ff6cedc50c0af20cf5574bb5cc8086c4e9f6501cd905ef5fde1184525ff'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
