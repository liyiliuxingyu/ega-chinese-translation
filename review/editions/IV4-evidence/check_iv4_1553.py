"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1549 as prior

EDITS = prior.EDITS + ((1553, 'after1553.csv', 'b85713b6f903e0b458436a9721218be6544c159a4cb36884ecccee517a20c95d'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
