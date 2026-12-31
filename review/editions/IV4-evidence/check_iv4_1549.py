"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1545 as prior

EDITS = prior.EDITS + ((1549, 'after1549.csv', '6ecdbf7b40018e8916f0d2f8d952f2a0ad86fdbebf18b8ab04aa6aaba3302875'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
