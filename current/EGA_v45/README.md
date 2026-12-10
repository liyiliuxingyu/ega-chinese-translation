# 第45版中文译校稿

第四章第四分册第17节从节题、导言至（17.16.6）证明末，含全部十六个小节、116个主条、4个内嵌条、32处编号公式或交换图与3条作者脚注。

[合订本（1886页）](main.pdf) · [可编辑合订本 TeX](single.tex) · [第17节单行本（58页）](section17.pdf) · [单行本 TeX](section17.tex)

[原印页表](SOURCE_MAP.md) · [编号与原注](NUMBERING.md) · [校勘](COLLATION.md) · [未决表](PENDING_ISSUES.md)

下一处是第四章第四分册物理第108页（原印第109页）第18节“平展态射的补充。亨泽尔局部环与严格局部环”节题、导言、第18.1小节“一个值得注意的范畴等价”及命题（18.1.1）。

在本目录执行 `bash build.sh` 可从第44版 `single.tex` 与本版正文重建两套 TeX，再用 XeLaTeX 编译各三遍。两套单文件源码也可直接编译。需要 ctexbook、Fandol、TikZ 等项目宏包。执行 `python3 check_edition.py` 用 PyMuPDF 验证编号、页界、目录、上版正文及其后各卷的保留情况。交付文件散列用 `sha256sum -c SHA256SUMS.txt` 核对。
