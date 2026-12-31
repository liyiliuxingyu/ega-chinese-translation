"""复验第四章第四分册历次校读。原表、程序和增量表须置于同一目录。"""
import check_iv4_1493 as review
import check_iv4_1501 as prior

EDITS = prior.EDITS + ((1505, 'after1505.csv', '565e53630b904e8dd2586376bb52d807aab7f55f83c67fbcdedd57bb52a502ca'),)


def verify(book, strict=False, sources=None, required=None):
    review.check(book, strict, sources, EDITS, required)


if __name__ == '__main__':
    review.base.main(verify)
