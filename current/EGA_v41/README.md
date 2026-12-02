# 第四十一版中文译校稿

第四章第三分册接译第10节“雅各布森预概形”，从导言至（10.10.5）末，含第10.1至10.10小节及第四分册清单三B第31项增补的（10.4.12）至（10.4.14）。第二分册（6.15.9）所延后的论证已在原印（10.4.10）I 译入。另补第五卷两种独立英译本的题名与书信英注83的疑文。

下一处为 EGAIV.3.pdf 物理第115页、原印第116页中部，（10.10.5）末段之后第11节“有限表示平坦态射的拓扑性质。平坦性判据”的节题及导言、原注（1）。导言续至物理116页，接第11.1小节及（11.1.1）。

[合订本](main.pdf) · [第10节“雅各布森预概形”单行本](section10.pdf) · [可编辑章节正文](section10-body.tex) · [底本页码](SOURCE_MAP.md) · [校勘记录](COLLATION.md) · [未决表](PENDING_ISSUES.md)

两份独立 TeX 可用含 ctex、Fandol 字体、tikz-cd、amsmath 等依赖的 XeLaTeX 各编译三遍。修改拆分正文后执行 `bash build.sh`；独立执行 `python3 build.py` 可重建两份 TeX。工程包内已含所需的前版 single.tex。运行 `sha256sum -c SHA256SUMS.txt` 检查原交付文件，使用安装了 PyMuPDF 的 Python 运行 `python3 check_edition.py` 复查条号及 PDF 页界。
