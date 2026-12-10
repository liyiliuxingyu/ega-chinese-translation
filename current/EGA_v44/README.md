# 第44版中文译校稿

本版从第四章第三分册第13节节题译至第15节末与书末，继译第四分册卷首、第16节导言及十二个小节，止于（16.12.3）末。第三章第二分册三页卷首逐页补译。

[合订本](main.pdf) · [合订本可编辑 TeX](single.tex) · [第13至15节与第三分册书末](section13-15.pdf) · [第四分册卷首与第16节](section16.pdf)

[逐页定位](SOURCE_MAP.md) · [校勘](COLLATION.md) · [全库清点](INVENTORY.md) · [未决表](PENDING_ISSUES.md)

下一处是第四章第四分册物理第55页（原印第56页）第17节“光滑态射、非分歧态射与平展态射”的节题与导言，继为第17.1小节和定义（17.1.1）及其映射（17.1.1.1）。

三个 TeX 文件皆可直接用 XeLaTeX 编译。重建时，在本目录执行 `bash build.sh`，需要上版 `../EGA_v43/single.tex`、Python 3、XeLaTeX、ctexbook、Fandol 和 TikZ 等原工程宏包。执行 `python3 check_edition.py` 以 PyMuPDF 检验新译条号、目录、页界与 TeX 重建。交付字节另以 `sha256sum -c SHA256SUMS.txt` 核验。
