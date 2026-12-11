# 第61版中文译校稿

第四章第四分册命题（21.10.17）全条。新增覆盖原印第297至301页，含1个主命题、2个内嵌引理、8处编号公式、一幅交换图及完整证明。

[合订本（2102页）](main.pdf) · [可编辑合订本TeX](single.tex) · [第21节导言至（21.10.17）累计单行本（69页）](section21.pdf) · [单行本TeX](section21.tex) · [本版新增正文TeX](section21-10d-body.tex)

[底本页表](SOURCE_MAP.md) · [编号核对](NUMBERING.md) · [逐页校勘](COLLATION.md) · [未决表](PENDING_ISSUES.md)

下一处是第四章第四分册物理第300页（原印第301页）的命题（21.10.18），从正余维1循环的投影公式开始。

执行 `bash build.sh` 从第60版 `single.tex`、既有第21节正文与本版新增正文重建两套TeX，随后各编译三遍。执行 `python3 check_edition.py` 核对继承内容、编号、页界、目录和PDF内可检索条号。未按原序验收的21.12片段单独保存在 `later_drafts/`，不属于正式正文。
