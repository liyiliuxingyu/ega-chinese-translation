# 第76版中文译校稿

开始第四章第四分册第21.14小节，完整收入 Ramanujam--Samuel 定理（21.14.1）及其跨页证明。新增连续覆盖物理321–323页／原印323–325页，证明经完备化、忠实平坦下降、形式幂级数环归约及 Weierstrass 预备定理完成。

[合订本（2132页）](main.pdf) · [可编辑合订本TeX](single.tex) · [第21节导言至（21.14.1）累计单行本（99页）](section21.pdf) · [单行本TeX](section21.tex) · [本版新增正文TeX](section21-14a-body.tex)

[底本页表](SOURCE_MAP.md) · [编号核对](NUMBERING.md) · [逐页校勘](COLLATION.md) · [未决表](PENDING_ISSUES.md)

第四分册卷末清单三未列出针对（21.14.1）的后出勘误；本单元未作译者改读。下一处是物理第323页／原印第325页的推论（21.14.2）。

执行 `bash build.sh` 从第75版 `single.tex`、既有第21节正文与本版新增正文重建两套TeX，随后各编译三遍。执行 `python3 check_edition.py` 核对继承内容、编号、页界、目录和PDF内可检索条号。
