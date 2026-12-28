"""逐项复核第一卷的三种根与忠实平坦判据。与原表及前各轮增补同目录。"""
import check_i_1016 as base
import check_i_1032 as previous

STEPS = dict(previous.STEPS)
STEPS[1373] = ('原文中环的 \\textit{radical} 指雅各布森根', 9, {'11', '61', '66', '67', '222', '224'}, 2782, 2699)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
