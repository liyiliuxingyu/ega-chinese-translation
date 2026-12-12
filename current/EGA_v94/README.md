# 第94版　赋环空间、拟凝聚层与凝聚层

本版接第93版（3.8.3）之后，回校第一卷第0章第4、5节，至（5.5.5）证明末。对应法文原印第35至54页、影印文件第34至53页。两节共9小节、65条，其中17条跨页。中文单行本保留原条号，可与合订本对照。

| 读本 | PDF | 可独立编译的源码 |
|---|---|---|
| 本次回校的两节 | [单行本，25页](ringed.pdf) | [ringed.tex](ringed.tex) |
| 全库工作译稿 | [合订本，2182页，本段自文件第71页起](main.pdf#page=71) | [single.tex](single.tex) |

## 对照阅读

- [底本页表](SOURCE_MAP.md)记录每页的起止和跨页接句。[逐条定位](NUMBERING.md)列出原印页、单行本和合订本文件页，另有[机器可读表](source-numbering.json)。
- [校勘记录](COLLATION.md)列出11处作者后出改文，并链接各段的详细记录。（5.1.3）将直和的结论限于有限直和，局部表示中的指标集仍可任意。（5.4.3）保留原段和后出的替换证明，译注另述怎样选取截面使它在剩余向量空间中的值非零。
- [书末对照](index94.md)逐项列出17项记号、46项术语和11项目录。原引与正文位置不合时分别记录。
- [全库清点](INVENTORY.md)给出13件底本和中文稿的位置。[第四章各节起页](IV_SECTIONS.md)列出21个节题，另核第20节目录与正文的页差。仍需逐项回校正文、证明和书末资料。
- [前版核验](VERIFIED_PREDECESSOR.json)与[本版校验结果](CHECKS.json)分别记录版本依据和编译检查。两个读本均无溢出、缺字及未解析引用，仍有松散排版和数学字体字号替代提示。

## 编译和复核

在仓库的 `current/EGA_v94/` 中运行。需 Git、Python 3 与 PyMuPDF、Bash、XeLaTeX 和含中文支持的 TeX Live，使用 ctexbook 默认版式及 AMS、mathrsfs、tikz-cd、needspace、footmisc、hyperref、bookmark 等宏包。先核验发布文件，再重编。PDF 内的时间戳等信息可使重编文件的字节摘要改变。

```bash
sha256sum -c SHA256SUMS.txt
python3 check_edition.py
python3 audit_corpus.py
bash build.sh
python3 check_edition.py --logs
```

只编单行本可用 `bash build.sh --booklet`。两种构建都会先运行 [build.py](build.py)，按摘要核验第93版的 `single.tex`，读取 [4.1](s41.tex)、[4.2–4.3](s423.tex)、[4.4](s44.tex)、[5.1–5.3](s513.tex)、[5.4](s54.tex)、[5.5](s55.tex) 六份分段稿，重新生成并覆盖本版两份整本 TeX。续改时请先保存直接在整本 TeX 上所作的修改。构建脚本沿用第28版的 TeX 环境配置和随库依赖，每个读本编译三遍。独立取用整本 TeX 时，在具备所需宏包的环境中可直接用 XeLaTeX 编译。

完整复核须保留仓库 Git 对象、第90版底本清单、第93版源码和页表所列的第一卷、第二卷、第三卷第二分册影印件。[校验脚本](check_edition.py)检查源码变更范围、条号、公式、图、分页、链接及编译日志。[清点脚本](audit_corpus.py)复核底本和第四章定位。发布文件摘要见 [SHA256SUMS.txt](SHA256SUMS.txt)。

## 接续

第一卷原印第54页下部接第6节“平坦性”节题、（6.0）与原注（1）。下一页先接张量积映射的像的记号。详见[接续说明](CONTINUE_HERE.md)、[交接状态](HANDOVER_STATE.json)和[未决表](PENDING_ISSUES.md)。全套仍在译校。
