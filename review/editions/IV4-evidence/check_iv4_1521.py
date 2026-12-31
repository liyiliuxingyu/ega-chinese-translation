"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1517 as prior

EDITS = prior.EDITS + ((1521, 'after1521.csv', 'af73bf11f644ccdc709df8a7f99b22522b32247ca6fa31e6b949d84e3d9ad93e'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
