"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1533 as prior

EDITS = prior.EDITS + ((1537, 'after1537.csv', 'ee7f865041a1cc851c5c3b884bf93e5449eac34e126c9056c234f3f37dbe4e0e'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
