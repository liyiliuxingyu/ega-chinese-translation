# 《代数几何基础》中文译校稿 · 第92版

第一卷第0章第2.1小节《不可约空间》逐条回校完成。原印第21—22页，共8条，无跨页条目、交换图、编号公式或作者原注。第二卷清单一的两项相关勘误与原印逐字对读；原印（2.1.8）另有一处经说明的译者订正。

| 读本 | PDF | 可编辑 TeX |
|---|---|---|
| 工作合订稿，本节在第53—55文件页 | [2178页](main.pdf) | [single.tex](single.tex) |
| 第0章第2.1小节《不可约空间》 | [3页](irreducible.pdf) | [irreducible.tex](irreducible.tex) |

[底本页表](SOURCE_MAP.md) · [8条逐条定位](source-numbering.json) · [校勘记录](COLLATION.md) · [清单一对读](errata92.md) · [未决事项](PENDING_ISSUES.md) · [交接状态](HANDOVER_STATE.json)

## 编译和复核

两份 UTF-8 TeX 均为 `ctexbook`，可独立用 XeLaTeX 编译三遍。单编 `single.tex` 生成的 `single.pdf` 对应发布的 `main.pdf`。

```bash
sha256sum -c SHA256SUMS.txt
python3 -B check_edition.py
bash build.sh
python3 -B check_edition.py --logs
```

增量重建从固定哈希的[第91版合订源码](../EGA_v91/single.tex)读取旧译，用 [s21.tex](s21.tex) 替换2.1小节，并同时生成合订本和独立本。构建使用 Python 3、Bash、XeLaTeX，以及[第28版备用 TeX 环境](../EGA_v28/scripts/tex_environment.sh)。

本版检查8个条号、两个底本哈希、3类注记、3个节内链接、两份 PDF 的书签与页码、三遍编译日志，以及第91版前后若干保全页。末遍无超框、缺字、未定义引用或致命错误；字体包仍报告小幅数学字号替代。数学式复制文本可能受字体子集编码影响，查阅时以 TeX 和排印效果为准。

全套尚未逐项验收。下一处从第一卷第0章第2.2小节（2.2.1）继续，见[接续说明](CONTINUE_HERE.md)。
