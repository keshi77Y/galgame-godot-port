---
name: galgame-port
description: 接手或评估获得授权的 GAL、ADV 和视觉小说移植。按 Godot、Ren’Py 或原生引擎与兼容运行时选择路线，处理剧情分支、演出、存读档、回想、Android 触控及交付验收。适用于单端排障、双端对照和新作品归档，不用于单纯翻译或一般编程。
---

# 视觉小说移植

先确认目标作品、原作版本与语言、现有工程、目标平台和本轮授权。尊重指定引擎和停复工状态。原作只读，用隔离测试档，保护玩家存档、密钥和未提交改动。只修一个问题时直接读对应路线和案例。

## 按实际运行方式选路线

以运行剧情、处理输入和写入存档的一端为准。不要从原作引擎、文件后缀或 Android 目标直接推断路线。未指定且工程不明时，先核对入口和构建记录，用同一段带选择、等待与读档的路径比较候选方案。不要擅自重建或切换引擎。

| 路线 | 从哪里开始 | 先核对什么 |
| --- | --- | --- |
| [Godot](references/godot/engine.md) | project.godot、主场景、Autoload、GDScript | 事件编号、节点生命周期、输入消费、过期回调与读档重入 |
| [Ren’Py](references/renpy/engine.md) | label、Screen、ATL、外置解释器、RAPT | 存档和回滚由谁管理、预测有无副作用、触摸是否穿透 |
| [原生引擎与兼容运行时](references/native/engine.md) | 原脚本及数据卷、实际运行时版本和平台适配层 | 先沿用原作规则，跟踪调用返回值、渲染、存档和升级。现有实测以 AliceSoft 为主 |

## 共用方法

1. [确定范围](references/shared/workflow.md)并[安排推进与复测](references/shared/delivery.md)。独立从原作列出语言、补丁、变体、分支、结局和追加篇。[对账原作、构建与实跑](references/shared/validation.md#scope)，找出首个遗漏或错误跳转。
2. 先打通入口和存读档，优先修崩溃、损档、断路、错分支和关键资源。接通共通线、个人线、结局及追加内容，再核对鉴赏与回放的自然解锁。表现差异若遮挡选项或锁死等待，立即修复。
3. 按需读[界面与演出](references/shared/ui.md)、[Android 操作](references/shared/android.md)、[性能与资源](references/shared/performance.md)和[双端对照](references/shared/differences.md)。固定事件、视口、图层与时刻。画面疑点可用已安装的 [$galgame-gpu-review](https://github.com/keshi77Y/galgame-gpu-review) 本地筛查，回看异常帧。缺少工具时继续原有流程。
4. 按[验证指南](references/shared/validation.md)选择脚本和探针。只复测缺陷、依赖和边界，输入与环境未变时保留已有证据的出处。共用逻辑改变或证据失效时再说明扩测原因。合成样例、桌面、成品回读和真机结果分别报告，列出新增可达路径、未接、未测及下一处阻塞。

## 按作品查找

下列命令均从安装后的 Skill 根目录执行。点名作品时先读对应记录，案例条件和量测值只适用于原测试。双端研究保留两端各自的验证边界。

| 作品或样例 | 重点验证 |
| --- | --- |
| [Ren’Py · 空快档反例](references/renpy/cases/quickload.md) | 禁用外观、Screen 命中和剧情游标 |
| [邪娠娼館](references/renpy/cases/jashin.md) | 回想连播误写主线收集与已读、全解锁切换、[RAPT 非 ASCII 文件名检查](references/renpy/rapt-release.md) |
| [孕女](references/renpy/cases/harame.md) | 原图菜单与编号列表共用选项、遮罩命中和音轨采样时点 |
| [妻蜜ねぶり](references/renpy/cases/tumamitu.md) | CG 差分首击恢复、隐藏回放暂停快进、两套界面共用动作 |
| [らぶらぶらいふ](references/renpy/cases/lll.md) | 分时段选人、同名按钮与条件对白 |
| [らぶらぶ☆プリンセス](references/renpy/cases/llp.md) | 共用章节、片尾后剧情与追加解锁 |
| [らぶらぶシスターズ](references/renpy/cases/lls.md) | 五组进度、选择点恢复与全员分支 |
| [汪喵☆咖啡厅](references/renpy/cases/exhibit-wn.md) | ExHIBIT / SkyFish、存档截图时机与工作服差分 |
| [喵咖啡玛奇朵](references/renpy/cases/exhibit-nc.md) | ExHIBIT / SkyFish、回想补文、已读持久化与快进松手 |
| [妻中蜜1 · 原生对照](references/native/cases/tsumamigui-g1.md) | 空卷号、主画面误用、结局查表与片头误判 |
| [妻中蜜2 · 原生对照](references/native/cases/tsumamigui-g2.md) | 事件位写入、全开隔离、字体裁切与恢复坐标 |
| [妻中蜜3 · 原生对照](references/native/cases/tsumamigui-g3.md) | 原声听译与缺文披露、官中换版、消息错位和鉴赏隔离 |
| [母娘乱馆 · 原生移植](references/native/cases/oyakorankan.md) | APK 资源直读与升级去重、自动播放与悬停高亮、放大触控、跨路线读档和通关门槛 |
| [母烂漫 · 原生移植](references/native/cases/haharanman.md) | [签名包对齐检查](scripts/check_apk_slices.py)、真机升级去重、全解锁往返黑屏与混合编码 |
| [太太的恢复术 · 中文双篇](references/native/cases/okusama.md) | 回想背景声循环与台词重播、VolumeValancer 分组、双篇双模式隔离 |
| [妻管严 · 原生移植](references/native/cases/tsumashibori.md) | 主线与回想隐藏、[同句恢复检查](scripts/check_dialogue_hide.py)、全开隔离与片头偏移变化 |
| [人妻♪かすみさん 第一部](references/godot/cases/kasumi-g1.md) | 同曲进入片尾的播放游标、回放译文错位与独立头像 |
| [人妻♪かすみさん 第二部](references/godot/cases/kasumi-g2.md) | 长段撤销与跨选项回退、普通收集、无入口脚本 |
| [恶之女干部 2](references/godot/cases/akuonna2.md) | 沉浸模式被窗口偏好覆盖、输入法返回误开局、匿名发言者缺字 |
| [恶之女干部 满月之夜](references/godot/cases/akuonna-fmn.md) | 整图菜单重复绘制、关闭信息页误触、收集进度隔离 |
| [巨乳幻想4](references/godot/cases/kf4.md) | 换装后预览不变、图鉴与剧情分开验图、动态拖影读档。用 `scripts/check_outfit.py` 核对两种构图的往返切换。 |
| [近月一代 · 错题本](references/godot/cases/moon1.md) | 跨句残留、插入图层后重入漏播、片头占位、同声道换音、分支回退。用 `scripts/check_entry.py` 对照顺读和重入的演出开关组合。 |
| [近月 2 FV](references/shared/cases/fv2.md) | 隐藏工具栏的点按归属、空快读、双端内存测量 |
| [魔女的夜宴](references/godot/cases/sanoba.md) | 章内漏选项、结局覆盖、读档换线、人物运镜与增量复测 |
| [橘光柠水随想曲](references/godot/cases/limelight.md) | 鉴赏中途闪图、差分残影、隐藏恢复、单 APK 高偏移读回 |
| [WanaKuri G1](references/godot/cases/wanakuri-g1.md) | 音效回绕、跨页续播、同号重触发与旧档游标 |
| [WanaKuri G2](references/godot/cases/wanakuri-g2.md) | 选项与 CG 首击恢复、全解锁浏览和自然收集隔离 |
| [WanaKuri G3](references/godot/cases/wanakuri-g3.md) | 临界分数、变量干扰、片尾前后分流与累计已读的局限 |

## 新增作品与沉淀经验

先把可公开的案例放进实际路线的 `references/<路线>/cases/`，写清版本、复现、首个差异、修复和未测范围。双端对照保留各端证据，跨路线比较放入 shared。再更新本表和仓库中英文首页，最后把经得起其他作品复验的规则提炼到共用方法。只分享原创文档与合成数据，排除游戏素材、私有工程、日志和个人路径。未经授权不发布。
