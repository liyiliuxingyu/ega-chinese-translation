"""将清单三 B 1–4 的作者修订与原文并列。仅增注，保留旧译与旧校记。"""

NOTES = (
    (r'则称谱序列\textbf{退化}。',
     r'第四章第四分册《勘误与增补（清单三）》B 第1项（原印347页）指出，此处对任意整数 $q(n)$ 所作的断言有误。作者限于对所有 $n$ 均有 $q(n)=0$，或对所有 $n$ 均有 $q(n)=n$ 两种情形，并在该项证明相应的稳定性。下文照录初版，分次指标另见条末校记。'),
    ('本小节的结果（定义（3.4.1）除外）不在本章后文使用。',
     '这是第三章第一分册原印119页第2、3行的原句。第四章第四分册《勘误与增补（清单三）》B 第2项（原印347页）要求删去此句。'),
    (r'若 $Y$ 正规、所有纤维 $f^{-1}(y)$ 有限',
     '第四章第四分册《勘误与增补（清单三）》B 第3项（原印347页）将此处的“有限”明确为“作为集合是有限的”。'),
    (r'并且在 $Y$ 上“简单”',
     r'第三章第二分册原印76页第9行作 \emph{simple}。第四章第四分册《勘误与增补（清单三）》B 第4项（原印347页）将其改为 \emph{lisse}，即“光滑”。'),
)


def apply(text):
    """Insert exactly four independent footnotes into the v89 book."""
    for anchor, note in NOTES:
        if text.count(anchor) != 1 or note in text:
            raise ValueError("ambiguous or previously annotated passage: " + anchor)
        text = text.replace(anchor, anchor + r'\transnote{' + note + '}')
    return text
