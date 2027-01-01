"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1573 as prior

EDITS = prior.EDITS + ((1577, 'after1577.csv', '005e5c9a6bfdd9269195793616bda06b5058563f591ecd1bcdb720f4d9126415'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
