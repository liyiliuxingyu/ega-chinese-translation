# 第四十版中文译校稿

第四章第三分册从第9节“可构造性质”的节题及导言，连续译至（9.9.6）证明末，含第9.1至9.9小节。回校了（8.10.5，xi）延至（9.3.3）的证明。

下一处为 EGAIV.3.pdf 物理第94页、原印第95页页首第10节“雅各布森预概形”及导言，随后是第10.1小节“拓扑空间的甚稠密子集”与（10.1.1）。

[合订本](main.pdf) · [第9节“可构造性质”单行本](section9.pdf) · [可编辑章节正文](section9-body.tex) · [底本页码](SOURCE_MAP.md) · [校勘记录](COLLATION.md) · [未决表](PENDING_ISSUES.md)

两份独立 TeX 可用含 ctex、Fandol 字体、tikz-cd、amsmath 等依赖的 XeLaTeX 各编译三遍。修改拆分正文后执行 `bash build.sh`；独立执行 `python3 build.py` 可重建两份 TeX。工程包内已含所需的前版 single.tex。运行 `sha256sum -c SHA256SUMS.txt` 检查原交付文件，使用安装了 PyMuPDF 的 Python 运行 `python3 check_edition.py` 复查条号及 PDF 页界。
