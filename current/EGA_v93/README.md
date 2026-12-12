# 第93版　诺特空间与层的补充知识

本版依据第一卷原印第23至35页，逐条回校第0章 2.2 及 3.1 至 3.8，止于（3.8.3）证明末。所校39条在第92版中均有工作译文。此次重核法文量词和证明，补正记号、箭头及原注，区分原印、后出清单和译者意见。

| 读本 | 中文 PDF | 独立 TeX |
|---|---|---|
| 本轮译校单行本 | [16页](sheaves.pdf) | [sheaves.tex](sheaves.tex) |
| 中文工作合订本 | [2180页，本段为文件第56至71页](main.pdf#page=56) | [single.tex](single.tex) |

## 原文与校记

- [底本页表](SOURCE_MAP.md)与[逐条页码](NUMBERING.md)给出文件页、旧序、原印页以及两种读本的起页。8条跨页，4幅交换图共16支箭头，10个独立图式号中含两个图号。
- [校勘记录](COLLATION.md)列出各小节的具体改动。本段保留6条原注，另列4处作者后出勘误、6条译注。（3.2.2）证明中开集基所在的空间按清单二 A 订为 $U$，同时记明清单所标（3.2.1）与正文落点的差别。
- [书末原件对读](errata93.md)列出记号索引8项、术语索引24项和原目录位置。合订本保留两种索引的旧号，另补4个正文跳转。
- [全库原件复核](INVENTORY.md)列13件原件及本版译文检索位置。[未决表](PENDING_ISSUES.md)保留空覆盖的约定、原注的适用条件及第五卷手稿的缺文。全套尚未逐项验收。

## 编译和复核

两份独立 TeX 可分别用 XeLaTeX 直接编译，合订本入口文件名为 single.tex。使用默认 ctexbook、中文字体、AMS 数学宏包、mathrsfs、tikz-cd、needspace、footmisc、hyperref、bookmark 等，完整依赖见两份文件开头。

在仓库本目录执行下列命令。先校验发布文件，再重编。重编会改写 PDF 的生成时间，字节校验值可能变化。

```bash
sha256sum -c SHA256SUMS.txt
python3 check_edition.py
python3 audit_corpus.py
bash build.sh
python3 check_edition.py --logs
```

- [build.py](build.py) 先校验[上一版合订稿](../EGA_v92/single.tex)的 SHA-256，再将 [2.2](s22.tex)、[3.1](s31.tex)、[3.2](s32.tex)、[3.3 至 3.4](s334.tex)、[3.5](s35.tex)、[3.6 至 3.8](s368.tex) 合入主稿。修订时应编辑分段源文件。重生成将覆盖两个独立 TeX。
- [build.sh](build.sh) 沿用[第28版环境](../EGA_v28/scripts/tex_environment.sh)及其配套资源。只编单行本可用 `bash build.sh --booklet`。两份独立 TeX 的直接编译无需第92版源文件。
- 检查脚本使用 Python 3、PyMuPDF 和 Git，需保留[原件](../../archive_20261121/03_sources/)及[第90版清单](../EGA_v90/CORPUS.json)。[check_edition.py](check_edition.py) 比对译文拼接、编号、脚注、图式、PDF 页码和链接。[audit_corpus.py](audit_corpus.py) 从 Git 对象复核13件原件。合订本的三处旧行尾空格与第92版逐字相同，保留未改。
- [编译与校验结果](CHECKS.json)记录两份读本各三遍，页数稳定。末遍未见溢出、缺字或未解析的引用。单行本有1条纵向排版松散提示，合订本有58条横向和27条纵向松散提示。字号替代最大差值分别为0.47188和0.65625磅。已核本段单行本56个、合订本58个内部链接及合订本索引新增的4个链接。

## 接续

下一处为第一卷文件第34页（原印第35页）下部第4节“赋环空间”及4.1小节标题，接（4.1.1）。首段跨到原印第36页，须对读第二卷清单一。

[接续说明](CONTINUE_HERE.md) · [交接状态](HANDOVER_STATE.json) · [前版核对](VERIFIED_PREDECESSOR.json) · [校验清单](SHA256SUMS.txt)
