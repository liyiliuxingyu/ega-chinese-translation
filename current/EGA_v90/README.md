# 《代数几何基础》中文译校稿 · 第90版

第四卷第四分册的《勘误与增补（清单三）》按原序读至印刷厂印记。文件第344至360页对应原印第345至361页。条号、页行和题名均从原件，初印读法、作者后出更正、译者订正与存疑各自标明。前版正文已收的增补保留原有位置。

| 版本 | 阅读 | 可编辑源码 | 清单所在文件页 |
|---|---|---|---|
| 全书工作合订稿 | [2176 页](main.pdf) | [single.tex](single.tex) | 1878–1898 |
| 第21节与本册书末资料 | [142 页](section21.pdf) | [section21.tex](section21.tex) | 122–142 |
| 勘误与增补（清单三）及卷末印记 | [21 页](errata.pdf) | [errata.tex](errata.tex) | 1–21 |

## 阅读与查证

- [底本页表](SOURCE_MAP.md)和[页码与分项数据](source-numbering.json)将原印页对应至三个译本的文件页。条目内部的页行另指被改的初刊。
- [校勘记录](COLLATION.md)分列清单 A 部65组和 B 部53项在原件、已译正文与本版中的处理。[编号记录](NUMBERING.md)列出跨页证明、原注、公式和图号。原印第361页推论（21.4.13）后另附译者补证。
- 合订稿还收录[第一卷导言回校](INTRODUCTION.md)、[数字化档案页](digital-leaf-I.tex)及[第三卷第一分册（5.2.5）的完整证明](III-5-2-5.tex)。[全库清点](CORPUS.md)区分实存文件、重合见证与缺文。
- [前版验证](VERIFIED_PREDECESSOR.json)、[本版检查](CHECKS.json)、[交接状态](HANDOVER_STATE.json)和[待核事项](PENDING_ISSUES.md)记录已核范围。全套仍在译校，下一处为第一卷文件第10页（原印第11页）的（0，1.0.1）。

## 编译和复核

三份 TeX 均为单文件源码，可分别用含中文支持、Fandol 字体、数学字体和 TikZ 的 XeLaTeX 编译三遍。单编 single.tex 生成 single.pdf，对应这里发布的 main.pdf。重新生成合订源码时，先在增量文件修改，避免构建时覆盖直接编辑过的单文件。

以下命令在本目录执行。核对发布文件应在本地重编之前进行。

```bash
sha256sum -c SHA256SUMS.txt
python3 -B check_edition.py
python3 -B verify_corpus.py
```

构建依赖 Python 3、Bash、XeLaTeX 和第89版的 [single.tex](../EGA_v89/single.tex) 与 [section21.tex](../EGA_v89/section21.tex)。[构建程序](build.py)先验证两份输入的 SHA-256，再合并本版增量。环境脚本使用[第28版](../EGA_v28/scripts/tex_environment.sh)的备用宏包树。编译中间文件保存在 build 下。

```bash
bash build.sh
python3 -B check_edition.py --logs
```

复核脚本需要 PyMuPDF、三件对应的影印 PDF 及第89版两份源码。全库清点还用到 Git 仓库对象和 Poppler 的 pdfinfo。重编后的 PDF 可能含不同时间戳，带 --logs 时检查最新三遍日志、页数、源码摘要、清单文本和编号，发布文件的字节摘要另由 SHA256SUMS.txt 固定。

本次第三遍没有超框、缺字或未定义引用。rsfs 数学字体有字号替代，合订稿和第21节单行本有个别行或页面排松。详见 [CHECKS.json](CHECKS.json)。
