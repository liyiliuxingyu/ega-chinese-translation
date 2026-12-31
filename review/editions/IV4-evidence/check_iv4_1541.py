"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1537 as prior

EDITS = prior.EDITS + ((1541, 'after1541.csv', '034816655a9bbc0abd7a904421e184236691ae109db00c7d433935181491af21'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
