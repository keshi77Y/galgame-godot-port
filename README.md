# 视觉小说移植 · Galgame Port

[English](README.en.md)　·　[总 Skill](skills/galgame-port/SKILL.md)　·　[贡献案例](CONTRIBUTING.md)

**读档后，下一句还会走到原来的分支吗？** 从一条可以重走的路径开始，对照原作、当前构建和实际操作。一个 `$galgame-port` 覆盖三条移植路线，安装一次即可按作品查阅。

| 实现路线 | 适合的工程 | 先看一个案例 |
| --- | --- | --- |
| [Godot](skills/galgame-port/references/godot/engine.md) | 场景树、剧情控制器、信号与异步资源 | [切页时闪过的旧图](skills/galgame-port/references/godot/cases/limelight.md) |
| [Ren’Py](skills/galgame-port/references/renpy/engine.md) | 脚本转译、Screen、ATL、回滚与外置解释器 | [灰色快读键与误翻页](skills/galgame-port/references/renpy/cases/quickload.md) |
| [原生引擎](skills/galgame-port/references/native/engine.md) | 沿用原脚本，在原引擎或兼容运行时上适配 | [购买后重启仍上锁](skills/galgame-port/references/native/cases/tsumamigui-g2.md) |

**共用方法**　[定范围](skills/galgame-port/references/shared/workflow.md) · [排优先级](skills/galgame-port/references/shared/delivery.md) · [分支对账](skills/galgame-port/references/shared/validation.md#scope) · [界面](skills/galgame-port/references/shared/ui.md) · [触控](skills/galgame-port/references/shared/android.md) · [性能](skills/galgame-port/references/shared/performance.md) · [双端对照](skills/galgame-port/references/shared/differences.md)

## 命令安装

使用 Codex 自带的技能安装器和 Python 3.11+。第一条用于 Windows PowerShell，第二条用于 macOS 或 Linux。自定义了 CODEX_HOME 时替换安装器目录。已有同名目录时先核对本地改动，安装器不会覆盖它。

```powershell
py "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo keshi77Y/galgame-port --path skills/galgame-port
```

```sh
python3 "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo keshi77Y/galgame-port --path skills/galgame-port
```

在下一次对话中试试这条指令。

> 请用 $galgame-port 接手当前工程。先确认实际运行路线，再从原作找一条遗漏分支。选择前存档，两边各走一次，重启后核对下一句、声音与收集状态，说明还没测到哪里。

## 按作品浏览

作品名打开对应分支，最右列直接阅读主分支的同一份案例。三部《妻中蜜》来自 AliceHub 兼容运行时，《近月 2 FV》保留双端取样。空快档一例使用合成数据。

WanaKuri 三作在表中使用中文简称，日文全名见各篇正文。

| 作品或示例 | 路线 | 从一个问题入手 | 主分支记录 |
| --- | --- | --- | --- |
| [空快档反例](https://github.com/keshi77Y/galgame-port/tree/case/renpy-quickload) | Ren’Py | 快读键变灰后为什么还能推进？ | [第 7 步](skills/galgame-port/references/renpy/cases/quickload.md) |
| [邪娠娼館](https://github.com/keshi77Y/galgame-port/tree/case/jashin) | Ren’Py | 只看了一次回想，为什么主线多了五张 CG？ | [连播隔离与 APK 文件名](skills/galgame-port/references/renpy/cases/jashin.md) |
| [孕女](https://github.com/keshi77Y/galgame-port/tree/case/harame) | Ren’Py | 鉴赏图都能打开，为什么翻页时还是一串编号？ | [原图菜单、遮罩与音轨采样](skills/galgame-port/references/renpy/cases/harame.md) |
| [妻蜜ねぶり](https://github.com/keshi77Y/galgame-port/tree/case/tumamitu) | Ren’Py | 回放快进时隐藏界面，恢复后还在原句吗？ | [恢复首击与快进定时器](skills/galgame-port/references/renpy/cases/tumamitu.md) |
| [らぶらぶらいふ](https://github.com/keshi77Y/galgame-port/tree/case/lll) | Ren’Py | 同一角色有两个按钮，应该记录哪一个？ | [分时段选人、同名按钮与条件对白](skills/galgame-port/references/renpy/cases/lll.md) |
| [らぶらぶ☆プリンセス](https://github.com/keshi77Y/galgame-port/tree/case/llp) | Ren’Py | 片尾放完，为什么追加故事还没开放？ | [共用章节、片尾后剧情与追加解锁](skills/galgame-port/references/renpy/cases/llp.md) |
| [らぶらぶシスターズ](https://github.com/keshi77Y/galgame-port/tree/case/lls) | Ren’Py | 换个通关顺序，全员入口还会出现吗？ | [五组进度、选择点恢复与全员分支](skills/galgame-port/references/renpy/cases/lls.md) |
| [汪喵☆咖啡厅](https://github.com/keshi77Y/galgame-port/tree/case/exhibit-wn) | Ren’Py | 存档缩略图为什么拍到了菜单？ | [截图时机与工作服差分](skills/galgame-port/references/renpy/cases/exhibit-wn.md) |
| [喵咖啡玛奇朵](https://github.com/keshi77Y/galgame-port/tree/case/exhibit-nc) | Ren’Py | 回想中间少了一段，怎样补回损坏台词？ | [语音槽配对与快进停止](skills/galgame-port/references/renpy/cases/exhibit-nc.md) |
| [妻中蜜1](https://github.com/keshi77Y/galgame-port/tree/case/tsumamigui-g1) | 原生引擎 | 缺一张图时，为什么不能把后面的编号前移？ | [空号与结局边界](skills/galgame-port/references/native/cases/tsumamigui-g1.md) |
| [妻中蜜2](https://github.com/keshi77Y/galgame-port/tree/case/tsumamigui-g2) | 原生引擎 | 已经扣款，重启后为什么仍然锁着？ | [购买与普通档](skills/galgame-port/references/native/cases/tsumamigui-g2.md) |
| [妻中蜜3](https://github.com/keshi77Y/galgame-port/tree/case/tsumamigui-g3) | 原生引擎 | 官中换版后，怎样确认缺文补齐且回想没有错位？ | [缺文、换版与读档](skills/galgame-port/references/native/cases/tsumamigui-g3.md) |
| [母娘乱馆](https://github.com/keshi77Y/galgame-port/tree/case/oyakorankan) | 原生引擎 | 文字窗能开启自动，为什么关不掉？ | [APK 直读、悬停高亮与跨路线读档](skills/galgame-port/references/native/cases/oyakorankan.md) |
| [母烂漫](https://github.com/keshi77Y/galgame-port/tree/case/haharanman) | 原生引擎 | 从全解锁切回主线为何黑屏？ | [单包直读实测、SDL 退出与混合编码](skills/galgame-port/references/native/cases/haharanman.md) |
| [太太的恢复术](https://github.com/keshi77Y/galgame-port/tree/case/okusama) | 原生引擎 | 台词结束后，回想里的背景声为何重复？ | [循环停止点、混音分组和双篇存档隔离](skills/galgame-port/references/native/cases/okusama.md) |
| [妻管严](https://github.com/keshi77Y/galgame-port/tree/case/tsumashibori) | 原生引擎 | 收起侧键后，对话框为什么还在？ | [主线与回想隐藏、误推进检查和片头偏移](skills/galgame-port/references/native/cases/tsumashibori.md) |
| [人妻♪かすみさん 第一部](https://github.com/keshi77Y/galgame-port/tree/case/kasumi-g1) | Godot | 片尾音乐在响，前奏为什么不见了？ | [同曲重启与回放译文](skills/galgame-port/references/godot/cases/kasumi-g1.md) |
| [人妻♪かすみさん 第二部](https://github.com/keshi77Y/galgame-port/tree/case/kasumi-g2) | Godot | 退回一页，为什么再也回不到上个选择？ | [长段回退与分支状态](skills/galgame-port/references/godot/cases/kasumi-g2.md) |
| [恶之女干部 2](https://github.com/keshi77Y/galgame-port/tree/case/akuonna2) | Godot | 开了沉浸模式，为什么系统栏还在？ | [窗口偏好、改名返回与匿名姓名](skills/galgame-port/references/godot/cases/akuonna2.md) |
| [恶之女干部 满月之夜](https://github.com/keshi77Y/galgame-port/tree/case/akuonna-fmn) | Godot | 放大菜单后为什么露出两套按钮？ | [焦点图、触摸穿透与收集隔离](skills/galgame-port/references/godot/cases/akuonna-fmn.md) |
| [巨乳幻想4](https://github.com/keshi77Y/galgame-port/tree/case/kf4) | Godot | 选了原装，为什么预览还是特典服装？ | [换装、剧情用图与转场读档](skills/galgame-port/references/godot/cases/kf4.md) |
| [近月少女的礼仪](https://github.com/keshi77Y/galgame-port/tree/case/moon1) | Godot | 为什么正常读有音乐，重新进入却静音？ | [错题本、跨句退场与四种入口复测](skills/galgame-port/references/godot/cases/moon1.md) |
| [近月 2 FV](https://github.com/keshi77Y/galgame-port/tree/case/fv2) | Godot + Ren’Py | 工具栏收起后，点原来的保存键为什么会翻页？ | [触控与双端内存](skills/galgame-port/references/shared/cases/fv2.md) |
| [魔女的夜宴](https://github.com/keshi77Y/galgame-port/tree/case/sanoba) | Godot | 已经走到 12 个结局，为什么还有 561 行没走到？ | [剧情覆盖与复测](skills/galgame-port/references/godot/cases/sanoba.md) |
| [橘光柠水随想曲](https://github.com/keshi77Y/galgame-port/tree/case/limelight) | Godot | 鉴赏切页时闪过旧图，为什么只看最后一帧查不到？ | [逐帧检查与单包交付](skills/galgame-port/references/godot/cases/limelight.md) |
| [妻子的大学生活](https://github.com/keshi77Y/galgame-port/tree/case/wanakuri-g1) | Godot | 长音效为什么会重复，还会跟到下一句？ | [音效与旧档](skills/galgame-port/references/godot/cases/wanakuri-g1.md) |
| [迷上小伙的兼职太太](https://github.com/keshi77Y/galgame-port/tree/case/wanakuri-g2) | Godot | 隐藏后第一次点按为什么会选错分支或换图？ | [隐藏与收集](skills/galgame-port/references/godot/cases/wanakuri-g2.md) |
| [大阪烧店的阿姨](https://github.com/keshi77Y/galgame-port/tree/case/wanakuri-g3) | Godot | 临界分数该进哪条线，片尾前后证据一样吗？ | [结局边界](skills/galgame-port/references/godot/cases/wanakuri-g3.md) |

## 在仓库根目录试跑

以下命令只检查合成记录。实际工程需要独立采集，详见[验证指南](skills/galgame-port/references/shared/validation.md)。

```sh
python skills/galgame-port/scripts/check_port.py
python skills/galgame-port/scripts/check_native.py
python skills/galgame-port/scripts/check_gallery.py
```

新增作品时先归入实际路线，再更新总索引，最后提炼共用方法。见[维护流程](CONTRIBUTING.md)。

[双端研究](https://github.com/keshi77Y/renpy-godot-porting-study) · [本地画面复核](https://github.com/keshi77Y/galgame-gpu-review) · [跨版本回归](https://github.com/keshi77Y/zetesis-logon)

原创文档、脚本与合成样例采用 [MIT 许可](LICENSE)。图册、插画、角色设计、PDF 和对照截图另行管理。安装内容不含游戏包、原作素材或私人记录。

<details>
<summary>彩蛋 · 最初的移植图册</summary>

这八页记录了最初做移植时遇到的问题。

[在线翻阅](https://github.com/keshi77Y/galgame-port/tree/artbook) · [下载 PDF（24.2 MiB）](https://raw.githubusercontent.com/keshi77Y/galgame-port/artbook/VN-Porting-Illustrated.pdf)

</details>
