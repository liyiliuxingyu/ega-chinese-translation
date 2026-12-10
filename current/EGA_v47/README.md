# 第47版中文译校稿

第四章第四分册第19节，自节题、导言至附注（19.9.9）的推广与上同调限制映射。原印第185至225页，含9个小节、65个主条、11个内嵌条、31处编号公式或图、1条原注。

[合订本（2004页）](main.pdf) · [可编辑合订本 TeX](single.tex) · [第19节单行本（46页）](section19.pdf) · [单行本 TeX](section19.tex)

[底本页表](SOURCE_MAP.md) · [编号与脚注](NUMBERING.md) · [校勘](COLLATION.md) · [未决表](PENDING_ISSUES.md)



下一处是第四章第四分册物理第224页（原印第225页）第20节“亚纯函数与伪态射”节题及第20.0小节导言。书末目录将两者记在原印第223页。

执行 bash build.sh 从第46版 single.tex 与本版正文重建两套 TeX，随后各编译三遍。两个独立单文件亦可直接用 XeLaTeX 编译，需 ctexbook、Fandol、TikZ 等原有宏包。执行 python3 check_edition.py 核对继承内容、编号、页界、目录和 PDF 内可检索的条号。执行 sha256sum -c SHA256SUMS.txt 核对交付字节。
