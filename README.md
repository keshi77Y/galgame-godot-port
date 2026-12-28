# Godot 视觉小说移植 Skill

[English](README.en.md)　·　[阅读总 Skill](skills/galgame-godot-port/SKILL.md)　·　[下载完整主分支](https://github.com/keshi77Y/galgame-godot-port/archive/refs/heads/main.zip)　·　[八章图册](https://github.com/keshi77Y/galgame-godot-port/tree/artbook)

用 Godot 移植视觉小说，从原作脚本和素材出发，接通剧情、分支与结局，再核对演出、存档和 Android 上的实际操作。

**只需安装一次。** `main` 包含全部方法、作品案例、检查工具和合成样例。每个作品分支只换首页，方便你带着一个具体问题深入阅读。

## 从这里开始

将 [`galgame-godot-port`](skills/galgame-godot-port/) 整个目录放进个人的 `~/.agents/skills/` 或项目的 `.agents/skills/`，然后告诉 Codex 你的目标。

> 请用 $galgame-godot-port 接手这个工程。先对照原作和当前构建，找到一条遗漏或走错的分支。从选择前存档进入，修复后验证两种选择和重启续读，列出还没测到的地方。

| 当前任务 | 总 Skill 中的做法 |
| --- | --- |
| 新作开工或接手旧版 | [确定移植范围](skills/galgame-godot-port/references/workflow.md) · [安排本轮工作](skills/galgame-godot-port/references/delivery.md) · [找出漏接内容](skills/galgame-godot-port/references/validation.md#scope) |
| 接通剧情与演出 | [Godot 实现](skills/galgame-godot-port/references/engine.md) · [界面与运镜](skills/galgame-godot-port/references/ui.md) · [双引擎差异](skills/galgame-godot-port/references/differences.md) |
| 在 Android 上交付 | [触控与返回](skills/galgame-godot-port/references/android.md) · [性能测量](skills/galgame-godot-port/references/performance.md) · [验收方法](skills/galgame-godot-port/references/validation.md) · [检查表](skills/galgame-godot-port/assets/checklist.csv) |

## 按作品深入

《妻中蜜》三作使用 AliceHub 原生兼容运行时。评估 Godot 重建或复核已有版本时，可先看[路线选择与对照方法](skills/galgame-godot-port/references/native-runtime.md)。

| 作品分支 | 从一个问题入手 | 在主分支阅读 |
| --- | --- | --- |
| [妻中蜜1](https://github.com/keshi77Y/galgame-godot-port/tree/case/tsumamigui-g1) | 缺一张图时，为什么不能把后面的编号前移？ | [空号与结局边界](skills/galgame-godot-port/references/tsumamigui-g1.md) |
| [妻中蜜2](https://github.com/keshi77Y/galgame-godot-port/tree/case/tsumamigui-g2) | 已经扣款，重启后为什么仍然锁着？ | [购买与普通档](skills/galgame-godot-port/references/tsumamigui-g2.md) |
| [妻中蜜3](https://github.com/keshi77Y/galgame-godot-port/tree/case/tsumamigui-g3) | 原始消息已经变成问号，哪些还能恢复？ | [原声与缺文](skills/galgame-godot-port/references/tsumamigui-g3.md) |
| [人妻♪かすみさん 第一部](https://github.com/keshi77Y/galgame-godot-port/tree/case/kasumi-g1) | 片尾音乐在响，前奏为什么不见了？ | [同曲重启与回放译文](skills/galgame-godot-port/references/kasumi-g1.md) |
| [人妻♪かすみさん 第二部](https://github.com/keshi77Y/galgame-godot-port/tree/case/kasumi-g2) | 退回一页，为什么再也回不到上个选择？ | [长段回退与分支状态](skills/galgame-godot-port/references/kasumi-g2.md) |
| [巨乳幻想4](https://github.com/keshi77Y/galgame-godot-port/tree/case/kf4) | 选了原装，为什么预览还是特典服装？ | [换装、剧情用图与转场读档](skills/galgame-godot-port/references/kf4.md) |
| [近月少女的礼仪](https://github.com/keshi77Y/galgame-godot-port/tree/case/moon1) | 为什么正常读有音乐，重新进入却静音？ | [错题本、跨句退场与四种入口复测](skills/galgame-godot-port/references/moon1.md) |
| [近月 2 FV](https://github.com/keshi77Y/galgame-godot-port/tree/case/fv2) | 工具栏收起后，点原来的保存键为什么会翻页？ | [触控与双端内存](skills/galgame-godot-port/references/qlie.md) |
| [魔女的夜宴](https://github.com/keshi77Y/galgame-godot-port/tree/case/sanoba) | 已经走到 12 个结局，为什么还有 561 行没走到？ | [剧情覆盖与复测](skills/galgame-godot-port/references/sanoba.md) |
| [橘光柠水随想曲](https://github.com/keshi77Y/galgame-godot-port/tree/case/limelight) | 鉴赏切页时闪过旧图，为什么只看最后一帧查不到？ | [逐帧检查与单包交付](skills/galgame-godot-port/references/limelight.md) |
| [WanaKuri G1](https://github.com/keshi77Y/galgame-godot-port/tree/case/wanakuri-g1) | 长音效为什么会重复，还会跟到下一句？ | [音效与旧档](skills/galgame-godot-port/references/wanakuri-g1.md) |
| [WanaKuri G2](https://github.com/keshi77Y/galgame-godot-port/tree/case/wanakuri-g2) | 隐藏后第一次点按为什么会选错分支或换图？ | [隐藏与收集](skills/galgame-godot-port/references/wanakuri-g2.md) |
| [WanaKuri G3](https://github.com/keshi77Y/galgame-godot-port/tree/case/wanakuri-g3) | 临界分数该进哪条线，片尾前后证据一样吗？ | [结局边界](skills/galgame-godot-port/references/wanakuri-g3.md) |

<details>
<summary>用合成样例试跑 · Python 3.11+</summary>

在仓库根目录运行，无需原作、手机或 Godot。

```sh
python skills/galgame-godot-port/scripts/check_port.py
python skills/galgame-godot-port/scripts/check_native.py
python skills/galgame-godot-port/scripts/check_gallery.py
```

三项都应返回 0。若要练习排查失败，打开上面的作品案例。样例只验证检查工具，实际工程仍需独立采集记录。

</details>

[贡献与新增作品](CONTRIBUTING.md)　·　[Ren’Py 版](https://github.com/keshi77Y/galgame-renpy-port)　·　[跨版本回归](https://github.com/keshi77Y/zetesis-logon)　·　[图册 PDF](https://raw.githubusercontent.com/keshi77Y/galgame-godot-port/artbook/VN-Porting-Illustrated.pdf)

原创文档、工具与合成记录采用 [MIT 许可](LICENSE)。图册与插画单独管理。主分支和作品分支均不提供游戏包、原作素材或私人设备记录。
