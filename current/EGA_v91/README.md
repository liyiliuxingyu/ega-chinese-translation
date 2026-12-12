# 《代数几何基础》中文译校稿 · 第91版

第一卷第0章第1节《分式环》逐条回校完成。原印第11至20页，8个小节、43条，含6个跨页条目、8幅交换图和34支箭头。第90版已收全节，本版补回原式、同构标志和证明步骤，保留旧卷、书末资料及第四卷清单三。

| 读本 | PDF | 可编辑 TeX |
|---|---|---|
| 工作合订稿，本节在第41至53文件页 | [2178 页](main.pdf) | [single.tex](single.tex) |
| 第0章第1节《分式环》 | [13 页](fractions.pdf) | [fractions.tex](fractions.tex) |

[底本页表](SOURCE_MAP.md) · [43条逐条定位](source-numbering.json) · [校勘](COLLATION.md) · [作者勘误对读](errata91.md) · [未决事项](PENDING_ISSUES.md) · [交接状态](HANDOVER_STATE.json)

## 编译和复核

两份 UTF-8 TeX 都可单独用 XeLaTeX 编译三遍，使用含中文支持、Fandol 字体、TikZ 及数学宏包的 TeX Live。单编 single.tex 生成 single.pdf，对应发布的 main.pdf。以下命令在本目录执行，先查发布文件，再重建。

```bash
sha256sum -c SHA256SUMS.txt
python3 -B check_edition.py
bash build.sh
python3 -B check_edition.py --logs
```

按增量重建时，先从固定 SHA-256 的[第90版合订源码](../EGA_v90/single.tex)读入旧译。第1节正文分为 [1.0–1.1](s01.tex)、[1.2](s2.tex)、[1.3–1.4](s34.tex)、[1.5](s5.tex)、[1.6–1.7](s67.tex)，卷首说明和索引改动见[构建程序](build.py)。修改增量稿后再重建，避免覆盖对单文件的直接编辑。构建还使用 Bash、Python 3 和[第28版的备用 TeX 环境](../EGA_v28/scripts/tex_environment.sh)。

复核需要 PyMuPDF（本次使用 1.26.6）、原件 EGAI.pdf、第90版合订源码和 [CHECKS.json](../EGA_v90/CHECKS.json)。重编模式另检查三遍日志和分页，PDF 时间戳不要求相同。独立本与合订本的本节源码相同，两份 PDF 各有39个有效节内链接。前12页正文按144 dpi 栅格逐像素相同，末页因合订本接第2节而有行距差，核对至（1.7.5）末的文字相同。合订本中清单三逐页提取的正文仍与第90版相符。

**查阅公式时请以排印效果和 TeX 为准。** 两份 PDF 的数学字体子集不同，直接复制文本时部分希腊字母、大型圆括号或并交符号可能异读。本节末遍日志无超框、缺字或未定义引用，有数学字体字号替代，合订本另有排松提示。详见[检查数据](CHECKS.json)。

全套尚未逐项验收。后续从第一卷第0章第2节（2.1.1）继续，见[接续说明](CONTINUE_HERE.md)。
