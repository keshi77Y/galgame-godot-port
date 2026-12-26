# 视觉小说移植工程 · 从第一句到下一部作品

[Godot Skill](https://github.com/keshi77Y/galgame-godot-port)　·　[Ren’Py Skill](https://github.com/keshi77Y/galgame-renpy-port)　·　[八页 PDF（24.2 MiB）](https://raw.githubusercontent.com/keshi77Y/galgame-godot-port/artbook/VN-Porting-Illustrated.pdf)　·　[双引擎研究](https://github.com/keshi77Y/renpy-godot-porting-study)

第一章选了钟楼，最后一章还留着庭院。沿途的八个问题，把一次读档、一次点按和一组内存数据变成可以复查的工程记录。

**单页原图**　[01](pages/01.png)　[02](pages/02.png)　[03](pages/03.png)　[04](pages/04.png)　[05](pages/05.png)　[06](pages/06.png)　[07](pages/07.png)　[08](pages/08.png)

> 本册为非官方、AI 辅助创作的工程图解。部分角色设计参考 Navel《近月少女的礼仪 2》。画面和对白为示意，性能数据见第 05 章所引研究。插画、角色设计及本册 PDF 均不在两个 Skill 的 MIT 许可范围内，相关权利归各自权利人所有。

**图册外的实测案例**　[《橘光柠水随想曲》同一句回放，隐藏前后对照](cases/limelight/) · Windows 1.0.3，含原作与汉化署名。

## 01　从第一句到第一次选择

![第 01 章，从第一句到第一次选择](pages/01.png)

从庭院与钟楼的岔路开始。在选择之后存档，读档后再走一句。检查当前分支、对白与恢复位置。

[Godot 指南](https://github.com/keshi77Y/galgame-godot-port/blob/main/skills/galgame-godot-port/references/workflow.md)　·　[Ren’Py 指南](https://github.com/keshi77Y/galgame-renpy-port/blob/main/skills/galgame-renpy-port/references/workflow.md)

## 02　同一个动作，两种实现

![第 02 章，同一个动作，两种实现](pages/02.png)

钟声已经结束，读档后它还会响吗？两端都要恢复正在持续的声音，区分已触发的一次性音效。

[Godot 指南](https://github.com/keshi77Y/galgame-godot-port/blob/main/skills/galgame-godot-port/references/differences.md)　·　[Ren’Py 指南](https://github.com/keshi77Y/galgame-renpy-port/blob/main/skills/galgame-renpy-port/references/differences.md)

## 03　原生规则如何留下来

![第 03 章，原生规则如何留下来](pages/03.png)

把一次微笑拆成表情层、锚点和运动轨道。沿用同一时刻的身体位置，检查换表情时角色有没有偏移。

[Godot 指南](https://github.com/keshi77Y/galgame-godot-port/blob/main/skills/galgame-godot-port/references/engine.md)　·　[Ren’Py 指南](https://github.com/keshi77Y/galgame-renpy-port/blob/main/skills/galgame-renpy-port/references/engine.md)

## 04　按钮落位之前

![第 04 章，按钮落位之前](pages/04.png)

例图中的 180 ms 与 240 ms 是教学设定。截到相同的最终位置，还需要检查按钮从哪一帧开始接受点击。

[Godot 指南](https://github.com/keshi77Y/galgame-godot-port/blob/main/skills/galgame-godot-port/references/ui.md)　·　[Ren’Py 指南](https://github.com/keshi77Y/galgame-renpy-port/blob/main/skills/galgame-renpy-port/references/ui.md)

## 05　总占用与首次增量

![第 05 章，总占用与首次增量](pages/05.png)

表内数值引自[《近月 2 FV》Android Alpha 1 研究](https://github.com/keshi77Y/renpy-godot-porting-study)。四组进程 PSS 独立取样，首次设置增量来自另一组进程内对照。请按 MiB 数值读取，色条仅作示意。

[Godot 指南](https://github.com/keshi77Y/galgame-godot-port/blob/main/skills/galgame-godot-port/references/performance.md)　·　[Ren’Py 指南](https://github.com/keshi77Y/galgame-renpy-port/blob/main/skills/galgame-renpy-port/references/performance.md)

## 06　从键盘到拇指

![第 06 章，从键盘到拇指](pages/06.png)

把返回、隐藏对话框和拖动查看分开测试。图中的左右手布局是可选设计，快存和快读也可以保留在常用位置。

[Godot 指南](https://github.com/keshi77Y/galgame-godot-port/blob/main/skills/galgame-godot-port/references/android.md)　·　[Ren’Py 指南](https://github.com/keshi77Y/galgame-renpy-port/blob/main/skills/galgame-renpy-port/references/android.md)

## 07　一次触摸只提交一次

![第 07 章，一次触摸只提交一次](pages/07.png)

在合成记录中故意让一次触摸既唤醒工具栏又推进对白。用 [Godot 反例](https://github.com/keshi77Y/galgame-godot-port/blob/main/examples/mistap.json) 检出第 12 步，再对照 [Ren’Py 反例](https://github.com/keshi77Y/galgame-renpy-port/blob/main/examples/mistap.json) 的第 7 步。

[Godot 指南](https://github.com/keshi77Y/galgame-godot-port/blob/main/skills/galgame-godot-port/references/validation.md)　·　[Ren’Py 指南](https://github.com/keshi77Y/galgame-renpy-port/blob/main/skills/galgame-renpy-port/references/validation.md)

## 08　从一部作品走向第二部

![第 08 章，从一部作品走向第二部](pages/08.png)

回到第一页，改走庭院。第一部作品留下的事件标识、状态比较和回归用例，哪些经得起第二次移植？当前案例限于 QLiE 的一部作品，KaGuYa 和 YU-RIS 仍是候选。

[Godot 指南](https://github.com/keshi77Y/galgame-godot-port/blob/main/skills/galgame-godot-port/references/qlie.md)　·　[Ren’Py 指南](https://github.com/keshi77Y/galgame-renpy-port/blob/main/skills/galgame-renpy-port/references/qlie.md)
