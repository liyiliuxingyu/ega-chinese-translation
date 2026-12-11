# 第62版中文译校稿

完成第四章第四分册第21.10小节并续译第21.11小节全节。新增连续覆盖原印301–304页，含命题（21.10.18）、推论（21.10.19）、定理（21.11.1）、内嵌引理（21.11.1.2）、3处编号公式及全部证明。

[合订本（2106页）](main.pdf) · [可编辑合订本TeX](single.tex) · [第21节导言至（21.11.1）累计单行本（73页）](section21.pdf) · [单行本TeX](section21.tex) · [本版新增正文TeX](section21-10e-11-body.tex)

[底本页表](SOURCE_MAP.md) · [编号核对](NUMBERING.md) · [逐页校勘](COLLATION.md) · [未决表](PENDING_ISSUES.md)

下一处是第四章第四分册物理第303页（原印第304页）的（21.12.1），从 Van der Waerden 纯性定理及仿射包络开始。

执行 `bash build.sh` 从第61版 `single.tex`、既有第21节正文与本版新增正文重建两套TeX，随后各编译三遍。执行 `python3 check_edition.py` 核对继承内容、编号、页界、目录和PDF内可检索条号。未逐页验收的21.12片段单独保存在 `later_drafts/`，不属于正式正文。
