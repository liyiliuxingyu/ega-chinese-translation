"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1509 as prior

EDITS = prior.EDITS + ((1513, 'after1513.csv', 'b0606c779241006b4e3166a8be62edd5b238a58a3b1bf5307d3a0092f78aebf4'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
