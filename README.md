# 《代数几何基础》中文译校稿

## R1120 合订与分卷

[下载可重建六份排印稿的源码包](review/releases/r1120-source.zip) · [最新接续位置](review/CHECKPOINT.md) · [分段校样](review/pdf/) · [逐次校记](review/editions/INDEX.md)

| PDF | 排印页数 | 核验的内部链接 |
| --- | ---: | ---: |
| [中文合订工作稿](review/pdf/r1120-single.pdf) | 3,216 | 38,377 |
| [第一卷](review/pdf/r1120-EGA-I.pdf) | 301 | 3,305 |
| [第二卷](review/pdf/r1120-EGA-II.pdf) | 328 | 3,602 |
| [第三卷](review/pdf/r1120-EGA-III.pdf) | 398 | 3,583 |
| [第四卷](review/pdf/r1120-EGA-IV.pdf) | 1,767 | 19,934 |
| [第五卷预备笔记（残稿）](review/pdf/r1120-EGA-V.pdf) | 420 | 2,891 |

全套仍在译校。页数只用于识别文件。第五卷存稿有重叠、缺文和未决读法，数学疑点和译者补证的状态见[问题清单](review/editions/QUESTIONS.md)。表外的新校样会先随各次校记发布。

[逐页译校表](review/pages.csv) · [中法术语](review/editions/terms.csv) · [原件与编译说明](review/editions/README.md) · [六份文件核验结果](review/releases/r1120-check.json) · [PDF 校验值](review/pdf/SHA256SUMS) · [源码包校验值](review/releases/SHA256SUMS)

解压源码包后先读 `START.md`。Windows 可运行 `review/editions/rebuild.cmd`。命令行可在解压目录运行 `python review/editions/volumes.py r1120 --local-format`。请按包内说明准备 Python、XeLaTeX 和中文字体。

## 历史底稿与旧版接续说明

[第97版](current/EGA_v97/README.md) 回校第一卷第0章 7.5–7.8 共34条及第一章提要和导言，核完第四章（21.10.18–19）投影公式及推论的证明。

[第96版](current/EGA_v96/README.md) 回校第一卷第0章 7.1–7.4 共39条，另核第四章（21.10.17）的除子直像和长度公式，含两条引理和完整证明。

[第95版](current/EGA_v95/README.md) 回校第一卷第0章第6节《平坦性》全部30条及第一卷书目22项，订正第四章21.10题文中26处误加的循环正性条件。

[第94版](current/EGA_v94/README.md) 据第一卷原印第35至54页回校第0章第4节《赋环空间》和第5节《拟凝聚层与凝聚层》，至（5.5.5）证明末。共65条、5幅交换图，核对11处作者后出改文、63项索引和11项目录。另据第四章四个分册逐节核对起页。

[第93版](current/EGA_v93/README.md) 依据第一卷原印第23至35页，回校第0章第2.2小节《诺特空间》和第3节《层的补充知识》全部39条，核对4幅交换图、6条原注、4项作者后出勘误及两种索引中的32项。

[第92版](current/EGA_v92/README.md) 依据第一卷原印第21至22页，回校第0章第2.1小节《不可约空间》全部8条；对读第二卷清单一的两项勘误，并把（2.1.6）的疑似坏勘误和（2.1.8）的译者订正分开记录。

[第91版](current/EGA_v91/README.md) 依据第一卷原印第11至20页，回校第0章第1节《分式环》全节，核对43条、8幅交换图、34支箭头，补回原式和证明步骤。另核卷末记号索引前10组与三份作者清单。

[第90版](current/EGA_v90/README.md) 收齐第四卷第四分册原印第345至361页《勘误与增补（清单三）》及卷末印记，包含 A 部65组排印错误、B 部53项正文修改及证明、交换图和原注。另回校第一卷至导言末，补全第三卷第一分册（5.2.5）射影情形的证明。

| 读本 | PDF | 可编辑 TeX |
|---|---|---|
| 最新中文工作合订稿 | [2182页](current/EGA_v97/main.pdf) | [single.tex](current/EGA_v97/single.tex) |
| 第一卷第0章第7节、第一章提要和导言、书目 | [27页](current/EGA_v97/adic.pdf) | [adic.tex](current/EGA_v97/adic.tex) |
| 第四章21.10 余维1循环的逆像与直像 | [20页](current/EGA_v97/cycles.pdf) | [cycles.tex](current/EGA_v97/cycles.tex) |
| 第0章 7.1–7.4 进制环，附第一卷书目 | [14页](current/EGA_v96/adic.pdf) | [adic.tex](current/EGA_v96/adic.tex) |
| 第四章（21.10.17）除子直像及长度公式 | [6页](current/EGA_v96/direct.pdf) | [direct.tex](current/EGA_v96/direct.tex) |
| 第0章第6节与第一卷书目 | [10页](current/EGA_v95/flat.pdf) | [flat.tex](current/EGA_v95/flat.tex) |
| 第四章21.10 余维1循环的逆像与直像（旧稿，更新见第97版） | [20页](current/EGA_v95/cycles.pdf) | [cycles.tex](current/EGA_v95/cycles.tex) |
| 第一卷第0章第4、5节 | [25页](current/EGA_v94/ringed.pdf) | [ringed.tex](current/EGA_v94/ringed.tex) |
| 第一卷第0章第2.2小节及第3节 | [16页](current/EGA_v93/sheaves.pdf) | [sheaves.tex](current/EGA_v93/sheaves.tex) |
| 第一卷第0章第2.1小节《不可约空间》 | [3页](current/EGA_v92/irreducible.pdf) | [irreducible.tex](current/EGA_v92/irreducible.tex) |
| 第四卷第21节和第四分册书末资料 | [142 页](current/EGA_v90/section21.pdf) | [section21.tex](current/EGA_v90/section21.tex) |
| 第四卷《勘误与增补（清单三）》 | [21 页](current/EGA_v90/errata.pdf) | [errata.tex](current/EGA_v90/errata.tex) |

[底本原件](archive_20261121/03_sources/) · [全库清点](current/EGA_v90/CORPUS.md) · [原件复核与译文定位](current/EGA_v97/INVENTORY.md) · [第四章21节定位](current/EGA_v97/IV_SECTIONS.md) · [底本页表](current/EGA_v97/SOURCE_MAP.md) · [校勘记录](current/EGA_v97/COLLATION.md) · [编号核对](current/EGA_v97/NUMBERING.md) · [编译和复核](current/EGA_v97/README.md#编译和复核)

**全套仍在译校。** 下一处为第一卷文件第79页（原印第80页）第1节“仿射概形”、1.1“环的素谱”及（1.1.1）。第四章已至书末，专项回校接21.11。13件底本有重合，旧卷各项和第五卷手稿仍须逐页核对。

[接续说明](CONTINUE_HERE.md) · [交接状态](current/EGA_v97/HANDOVER_STATE.json) · [未决事项](current/EGA_v97/PENDING_ISSUES.md) · [历版目录](current/)
