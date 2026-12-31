"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1513 as prior

EDITS = prior.EDITS + ((1517, 'after1517.csv', '7e29d78ec184b3201cabe3ff2888743e927e3a4267eeda17fc44b035ac28b00f'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
