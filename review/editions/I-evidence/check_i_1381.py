"""逐项复核第一卷的闭集唯一邻域判据及其逆向。与原表及前各轮增补同目录。"""
import check_i_1016 as base
import check_i_1377 as previous

STEPS = dict(previous.STEPS)
STEPS[1381] = ('译者补证（唯一邻域的逆命题，待外审）', 5, {'82'}, 2783, 2700)


def verify(book, strict=False, sources=None, required=None):
    base.check(book, strict, sources, required, STEPS)


if __name__ == '__main__':
    base.main(verify)
