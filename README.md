# Godot 视觉小说移植 Skill

[English](README.en.md)　·　[使用 Skill](skills/galgame-godot-port/SKILL.md)　·　[Ren’Py 版](https://github.com/keshi77Y/galgame-renpy-port)　·　[八章图册](https://github.com/keshi77Y/galgame-godot-port/tree/artbook)　·　[下载 PDF](https://raw.githubusercontent.com/keshi77Y/galgame-godot-port/artbook/VN-Porting-Illustrated.pdf)

**工具栏消失后，点一下原来的保存键，为什么会跳过一句对白？**

沿着场景树追踪这次触摸，检查哪个控件接收了事件、谁唤醒工具栏、剧情控制器又为何收到同一次输入。在 Godot 中用事件编号串联剧情、场景与异步资源任务。指引涵盖输入分发、动画轨道、读档恢复、Android 布局和性能测量。

[![从一部作品走向第二部，点击翻阅八章图册](https://raw.githubusercontent.com/keshi77Y/galgame-godot-port/artbook/pages/08.png)](https://github.com/keshi77Y/galgame-godot-port/tree/artbook)

## 橘光柠水随想曲 · 切页时闪了一下，最后一帧却完全正确

[移植复盘与实测数据](skills/galgame-godot-port/references/limelight.md) · [同一句回放，隐藏界面前后对照](https://github.com/keshi77Y/galgame-godot-port/tree/artbook/cases/limelight) · [合成反例](examples/stale-gallery.json)

![八张鉴赏图的加载过程，Windows 各测一次](skills/galgame-godot-port/assets/limelight-timing.svg)

在仓库根目录运行下面两条命令。第二条预期退出码为 1。页面 b的素材 ID 正确，但中间一帧使用了上一页的请求，检查器会定位到 `b frame 1 slot 1`。这个例子模拟排障方法，真机疑似串页尚未稳定复现。

```sh
python skills/galgame-godot-port/scripts/check_gallery.py
python skills/galgame-godot-port/scripts/check_gallery.py examples/stale-gallery.json
```

## 接手能运行、但可能漏剧情的工程

《魔女的夜宴》0.8.0 已有 89 章。重新核对原作才发现，**14 个漏掉的选择点就藏在这些已经入包的章节里**。这份 Skill 现在先按原作查输入范围，再从真实入口补分支。你可以从一次删减、一次错误返回或一次读档失败开始。

[怎样选择下一个要修的问题](skills/galgame-godot-port/references/delivery.md) · [前期做对与做错的事](skills/galgame-godot-port/references/sanoba.md#lessons) · [原作、编译与实跑对账](skills/galgame-godot-port/references/validation.md#scope)

在仓库根目录试下面的合成反例。两个清单的事件图组数相同，但有一组被预览图顶替。运行后应看到缺失的投信选择、未走到的雨天分支和多出的预览图，退出码为 1。还没有实跑记录时可以省略第二个文件。

```sh
cd skills/galgame-godot-port
python scripts/check_coverage.py assets/scope/source.json assets/scope/runs.json --compiled assets/scope/compiled.json
cd ../..
```

## 《魔女的夜宴》案例 · 走完 12 个结局，为什么还有 561 行没走到？

[![12 条桌面路径合并后的剧情行覆盖分布](skills/galgame-godot-port/assets/sanoba-coverage.svg)](skills/galgame-godot-port/references/sanoba.md)

[阅读复盘](skills/galgame-godot-port/references/sanoba.md) · [覆盖检查脚本](skills/galgame-godot-port/scripts/check_coverage.py) · [合成样例](examples/coverage/)

合并 12 条路径后，101 章和 46 个选择点都有记录。按行号求差集，仍有 25 章值得补测。复盘还记录了 Android 一次返回关闭两层界面的问题，以及怎样把改名后的安装包对应到正确的真机报告。

## 复现一次误翻页

在仓库根目录运行，需 Python 3.11 或更高版本。以下命令只读合成记录，无需原作、手机或引擎 SDK。

```sh
python skills/galgame-godot-port/scripts/check_port.py
python skills/galgame-godot-port/scripts/check_port.py --observed examples/mistap.json
```

第一条检查 16 步操作与 3 个控件，应返回 `"ok": true`。第二条**预期失败**，返回码为 `1`。打开[反例](examples/mistap.json)，与[正常记录](skills/galgame-godot-port/assets/observed.json)对照。第 12 步本应只唤醒工具栏，反例却把事件编号和历史条数都从 0 改成了 1。检查器会报出 `step 12`。其余行刻意保持一致，便于定位单个差异。

接入自己的项目时，先写下原作或批准的移动端行为，再独立采集实际记录。修复后检查相邻区域能否正常翻页，避免扩大拦截范围。详见[验收方法](skills/galgame-godot-port/references/validation.md)。

## 运行测试与引擎样例

```sh
python -m unittest discover -s tests
```

要让 Godot 运行独立逻辑样例，换成自己的工具路径执行下列命令。

```sh
python skills/galgame-godot-port/scripts/run_probe.py --godot "PATH/TO/Godot_console.exe"
```

样例在临时项目中执行无窗口 GDScript。没有驱动真实按钮。另提供可选的 PNG 局部差异测量，需要 Pillow。接入真实记录请读[自动化验收](skills/galgame-godot-port/references/validation.md)。

## 在 Codex 中使用

将本项目中完整的 [`skills/galgame-godot-port/`](skills/galgame-godot-port/) 目录放到本地 Codex 技能目录，保留同级的 `SKILL.md`、`agents/`、`scripts/`、`assets/` 和 `references/`。按 [Codex 安装说明](https://developers.openai.com/codex/skills/)，个人使用时放在 `~/.agents/skills/galgame-godot-port/`，仅当前项目使用时放在 `.agents/skills/galgame-godot-port/`。已有同名版本时，先对照改动。也可直接阅读目录并独立执行脚本。

> 请用 `$galgame-godot-port` 检查当前工程。追踪工具栏从可见到隐藏时的点击处理，验证读档后旧任务是否仍会更新画面。保留我的桌面布局，另给出适合单手操作的 Android 方案。按原作行为、批准的变化、实际测得的结果和未测事项交付。

## 工程索引

| 板块 | 工程材料 |
| --- | --- |
| 01 范围与基线 | [玩法识别、证据与最小可玩片段](skills/galgame-godot-port/references/workflow.md) |
| 02 双端移植差异 | [九项差异、互相借鉴与配对实验](skills/galgame-godot-port/references/differences.md) |
| 03 专用适配 | [Godot 运行端实施指南](skills/galgame-godot-port/references/engine.md) |
| 04 视觉与功能 | [UI 状态表、时间采样与差异定位](skills/galgame-godot-port/references/ui.md) |
| 05 性能 | [资源预算、内存和可交互时延](skills/galgame-godot-port/references/performance.md) |
| 06 Android | [PC 输入映射、三种布局与返回规则](skills/galgame-godot-port/references/android.md) |
| 07 自动化 | [检查脚本说明](skills/galgame-godot-port/references/validation.md) · [验收用例表](skills/galgame-godot-port/assets/checklist.csv) |
| 08 扩展 | [《近月 2 FV》观察及下一部作品接入](skills/galgame-godot-port/references/qlie.md) |
| 09 迭代 | [接手旧工程、选本轮目标与增量复测](skills/galgame-godot-port/references/delivery.md) |

## 案例与许可

[《近月 2 FV》双引擎研究](https://github.com/keshi77Y/renpy-godot-porting-study)记录了一部 QLiE 作品的两套独立实现。本仓库提供移植方法、合成样例和验收脚本。当前没有通用的一键转换器。新作品需要另行验证原生指令、资源关系与操作规则。

[下载主分支 ZIP](https://github.com/keshi77Y/galgame-godot-port/archive/refs/heads/main.zip) 可单独取得轻量版工程。原创文档、脚本和合成样例采用 [MIT 许可](LICENSE)。[八章图册](https://github.com/keshi77Y/galgame-godot-port/tree/artbook)、插画与角色设计独立管理，未包含在 MIT 授权中。仓库不提供原作素材、私有移植管线、设备原始记录或游戏安装包。

[贡献指南](CONTRIBUTING.md)　·　[跨版本回归检查工具 Zetesis Logon](https://github.com/keshi77Y/zetesis-logon)
