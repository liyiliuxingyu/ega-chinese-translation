# 第51版中文译校稿

第四章第四分册第21.3小节，自（21.3.1）至（21.3.6）末。新增覆盖原印第263至265页，含6个主条、6处编号公式，无原注或独立交换图。

[合订本（2048页）](main.pdf) · [可编辑合订本TeX](single.tex) · [第21节导言至21.3累计单行本（16页）](section21.pdf) · [单行本TeX](section21.tex)

[底本页表](SOURCE_MAP.md) · [编号核对](NUMBERING.md) · [逐页校勘](COLLATION.md) · [未决表](PENDING_ISSUES.md)

下一处是第四章第四分册物理第264页（原印第265页）第21.4小节“除子的逆像”及（21.4.1）。

执行 bash build.sh 从第50版 single.tex、既有第21节正文与本版21.3正文重建两套TeX，随后各编译三遍。执行 python3 check_edition.py 核对继承内容、编号、页界、目录和PDF内可检索的条号。未按原序验收的21.12片段单独保存在 later_drafts/，不属于正式正文。
