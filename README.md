[← 总 Skill 首页](https://github.com/keshi77Y/galgame-port/tree/main)　·　[全部方法](skills/galgame-port/SKILL.md)　·　[English](https://github.com/keshi77Y/galgame-port/blob/main/README.en.md)

# Ren’Py · 快读键变灰，为什么对白还会前进？


> 请用 $galgame-port 检查 Ren’Py 的空快档。点一次灰色快读键，再点一次旁边的正文，记录两次输入分别到达了哪个 Screen、哪个 Action 和哪一句。

## 先定位第七步

在安装后的 Skill 根目录用 Python 3.11+ 运行。第一条应通过 16 步和 3 个控件，第二条应返回 1 并报告 `step 7`。

```sh
python scripts/check_port.py
python scripts/check_port.py --observed assets/examples/renpy-mistap.json
```

对照[正常记录](skills/galgame-port/assets/observed.json)和[空快档反例](skills/galgame-port/assets/examples/renpy-mistap.json)。本应留在原句，反例把事件编号和历史长度都从 0 改成了 1。其余步骤刻意保持一致。这是合成故障，不能据此断言某部作品已经出现误触。

## 追踪同一次触摸

1. 用独立测试目录保证快档为空，记录按下和抬起各自的目标。把 Screen 的层级、按钮矩形和实际命中范围画在同一视口里。
2. 分开查禁用外观、Action 是否可执行、底层对白有没有收到推进。若约定空档要拦截输入，保留可命中的区域并给出反馈。仅把图片换灰可能仍会穿透。
3. 对照空档、已有快档、相邻正文三次操作。空档不变，已有快档恢复正确历史，正文只前进一句。涉及外置解释器时，还要比对它的游标和回滚状态。

[Ren’Py 的 Screen 与回滚](skills/galgame-port/references/renpy/engine.md) · [探针和实测范围](skills/galgame-port/references/shared/validation.md) · [近月 2 FV 双端记录](skills/galgame-port/references/shared/cases/fv2.md)
