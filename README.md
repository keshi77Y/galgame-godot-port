[← 总 Skill 首页](https://github.com/keshi77Y/galgame-godot-port/tree/main)　·　[全部方法](skills/galgame-godot-port/SKILL.md)　·　[English](https://github.com/keshi77Y/galgame-godot-port/blob/main/README.en.md)

# 《ずっと好きだったお好み焼き屋のオバちゃん》 · 四分到底进哪个结局


> 请用 $galgame-godot-port 给结局判断设计最少的原作对照。先列出临界分数的全部走法，再挑只差一题的样本。把片尾前、片尾后、直接观察和推断分栏，检查累计已读能否证明本次执行顺序。

## 先找最容易误判的走法

本作有七次二选一，每次命中指定选项加一分。只看正文无法得知加分、跳转和片尾后的调用。沿控制流分别记录每题前后的分数、其他变量和下一段。分数由事件推算，原版界面没有显示分值。

七题共有 128 种组合，恰好四分就占 35 种。若把“大于等于四”写成“大于四”，全对和全错仍然能通过。还要排除“只有等于四才进甲”的解释。用下面的合成例子可以先算出应当重点检查的范围。

```python
from itertools import product
from collections import Counter

scores = Counter(map(sum, product((0, 1), repeat=7)))
for label, test in [('>=', lambda s: s >= 4), ('>', lambda s: s > 4), ('==', lambda s: s == 4)]:
    print(label, sum(n for s, n in scores.items() if test(s)))
# >= 64, > 29, == 35
```

## 把片尾两侧拆开

下表用甲、乙代称两组结局。以四分那一轮为基准，只改变指定的一题。

| 原作样本 | 改动 | 片尾前 | 片尾后 | 证据限制 |
|---|---|---|---|---|
| 四分 | 基准 | 甲 | 甲 | 对照本轮新增的已读调用 |
| 三分 | 第六题 | 乙 | 乙 | 这一题还会改变另一变量，单独使用有干扰 |
| 五分 | 第七题 | 甲，推断 | 甲，实见 | 两组旧标记都已存在，片尾后用唯一匹配的首句辨认 |

五分这一轮能排除片尾后“仅等于四”的解释。片尾前没有取得本轮独有的执行记录，只能根据两处条件一致推断。若要补证，可在独立测试环境从同一干净基线重放，直接对照片尾前的可辨认画面或台词，保护玩家原档。

Godot 4.8 加速执行走过 128 种组合，两组各 64 次。这个结果描述移植版的可达性。原作只核过上表三组，不能把加速运行计入原作或手机实测。移植版还应在最后两题前存档，冷启动读回后换支，检查另一变量、片尾和后日谈是否一起正确恢复。

[覆盖与证据](skills/galgame-godot-port/references/validation.md) · [双端对照](skills/galgame-godot-port/references/differences.md) · [回到 Skill](skills/galgame-godot-port/SKILL.md)
