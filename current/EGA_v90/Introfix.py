"""One terminology correction after checking EGA I pp. 6, 79 and the original contents."""
from hashlib import sha256

BEFORE = "71906bf650542c661e2975cf357b00b20146f35c75f0f1827278bae677a62b9c"
AFTER = "fce7c3f244dd6f858778e804d6b2342487758aebf13baa7be7f5d2120225e396"


def apply(text):
    start = "% BEGIN chapters/introduction.tex\n"
    stop = "% END chapters/introduction.tex\n"
    if text.count(start) != 1 or text.count(stop) != 1:
        raise ValueError("EGA I introduction markers missing or ambiguous")
    before, rest = text.split(start)
    body, after = rest.split(stop)
    digest = sha256(body.encode("utf-8")).hexdigest()
    if digest == AFTER:
        return text
    old = "我们仍将在该章的目录中列出它"
    new = "我们仍将在该章的提要中列出它"
    if digest != BEFORE or body.count(old) != 1:
        raise ValueError("EGA I introduction changed since collation")
    body = body.replace(old, new)
    if sha256(body.encode("utf-8")).hexdigest() != AFTER:
        raise ValueError("unanticipated EGA I introduction edit")
    return before + start + body + stop + after
