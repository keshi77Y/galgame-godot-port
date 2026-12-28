# Visual novel porting with Godot

[简体中文](README.md) · [Read the skill](skills/galgame-godot-port/SKILL.md) · [Download main](https://github.com/keshi77Y/galgame-godot-port/archive/refs/heads/main.zip) · [Illustrated guide](https://github.com/keshi77Y/galgame-godot-port/tree/artbook)

Build playable routes from authorized source material, then verify presentation, save recovery and Android behavior.

**Install once.** The main branch includes the complete skill, every case study, the tools and synthetic examples. Each case branch changes only the Chinese landing page. All field guides are in Chinese.

## Start with the complete skill

Copy the entire [`galgame-godot-port` directory](skills/galgame-godot-port/) into `~/.agents/skills/` for personal use or `.agents/skills/` for a single project. Try this prompt in Codex.

> Use $galgame-godot-port to compare the source with my current build. Find a missing branch or an incorrect jump. Save before the choice, exercise both paths after the fix, restart and check the restored state. Report what remains untested.

| Task | Guides |
| --- | --- |
| Start or resume a port | [Scope](skills/galgame-godot-port/references/workflow.md) · [Priorities](skills/galgame-godot-port/references/delivery.md) · [Compare inventories](skills/galgame-godot-port/references/validation.md#scope) |
| Bring scenes to life | [Godot runtime](skills/galgame-godot-port/references/engine.md) · [UI and motion](skills/galgame-godot-port/references/ui.md) · [Engine differences](skills/galgame-godot-port/references/differences.md) |
| Deliver on Android | [Touch and Back](skills/galgame-godot-port/references/android.md) · [Performance](skills/galgame-godot-port/references/performance.md) · [Validation](skills/galgame-godot-port/references/validation.md) · [Checklist](skills/galgame-godot-port/assets/checklist.csv) |

## Explore by title

The three Tsumamigui ports use AliceHub’s native runtimes. Their [route-selection and regression notes](skills/galgame-godot-port/references/native-runtime.md) also apply when evaluating a Godot rebuild.

| Case branch | Question | Read on main |
| --- | --- | --- |
| [Tsumamigui 1](https://github.com/keshi77Y/galgame-godot-port/tree/case/tsumamigui-g1) | What uses the return value of a missing image? | [Missing assets and endings](skills/galgame-godot-port/references/tsumamigui-g1.md) |
| [Tsumamigui 2](https://github.com/keshi77Y/galgame-godot-port/tree/case/tsumamigui-g2) | Why is a purchased replay locked after restart? | [Purchases and ordinary saves](skills/galgame-godot-port/references/tsumamigui-g2.md) |
| [Tsumamigui 3](https://github.com/keshi77Y/galgame-godot-port/tree/case/tsumamigui-g3) | Which lines can be recovered from damaged source messages? | [Voice evidence and missing text](skills/galgame-godot-port/references/tsumamigui-g3.md) |
| [Hitozuma Kasumi-san 1](https://github.com/keshi77Y/galgame-godot-port/tree/case/kasumi-g1) | Why does the ending skip the opening bars of the same song? | [Playback position and replay translations](skills/galgame-godot-port/references/kasumi-g1.md) |
| [Hitozuma Kasumi-san 2](https://github.com/keshi77Y/galgame-godot-port/tree/case/kasumi-g2) | Why does undoing one page lose the previous choice? | [Long gaps and branch state](skills/galgame-godot-port/references/kasumi-g2.md) |
| [Kyonyuu Fantasy 4](https://github.com/keshi77Y/galgame-godot-port/tree/case/kf4) | Why does the preview keep showing the bonus outfit? | [Costume changes, scene assets and restored transitions](skills/galgame-godot-port/references/kf4.md) |
| [Tsuki ni Yorisou Otome no Sahou](https://github.com/keshi77Y/galgame-godot-port/tree/case/moon1) | Why does a track go silent only on re-entry? | [Stage persistence and four entry traces](skills/galgame-godot-port/references/moon1.md) |
| [Tsuki ni Yorisou Otome no Sahou 2 FV](https://github.com/keshi77Y/galgame-godot-port/tree/case/fv2) | Why can tapping a hidden Save button advance the story? | [Input and memory](skills/galgame-godot-port/references/qlie.md) |
| [Sanoba Witch](https://github.com/keshi77Y/galgame-godot-port/tree/case/sanoba) | Why did 12 endings leave 561 rows unseen? | [Coverage and regression](skills/galgame-godot-port/references/sanoba.md) |
| [LimeLight Lemonade Jam](https://github.com/keshi77Y/galgame-godot-port/tree/case/limelight) | How can a correct final frame hide a stale thumbnail? | [Frame traces and packaging](skills/galgame-godot-port/references/limelight.md) |
| [WanaKuri G1](https://github.com/keshi77Y/galgame-godot-port/tree/case/wanakuri-g1) | Why does an effect repeat and follow the next line? | [Audio and saves](skills/galgame-godot-port/references/wanakuri-g1.md) |
| [WanaKuri G2](https://github.com/keshi77Y/galgame-godot-port/tree/case/wanakuri-g2) | Why does the first tap after hiding the UI select a choice or skip a CG? | [Input and unlocks](skills/galgame-godot-port/references/wanakuri-g2.md) |
| [WanaKuri G3](https://github.com/keshi77Y/galgame-godot-port/tree/case/wanakuri-g3) | Which ending wins a tie, and how can we check both sides of the credits? | [Ending thresholds](skills/galgame-godot-port/references/wanakuri-g3.md) |

<details>
<summary>Try the synthetic checks with Python 3.11+</summary>

From the repository root, run the following commands. All three should exit with code 0. They check sample traces only. No game, phone or Godot installation is needed.

```sh
python skills/galgame-godot-port/scripts/check_port.py
python skills/galgame-godot-port/scripts/check_native.py
python skills/galgame-godot-port/scripts/check_gallery.py
```

</details>

[Contributing](CONTRIBUTING.md) · [Ren’Py skill](https://github.com/keshi77Y/galgame-renpy-port) · [Regression tools](https://github.com/keshi77Y/zetesis-logon) · [Illustrated PDF](https://raw.githubusercontent.com/keshi77Y/galgame-godot-port/artbook/VN-Porting-Illustrated.pdf)

Original guides, tools and synthetic records use the [MIT license](LICENSE). Illustrations are managed separately. The main and case branches contain no game builds, original game assets or private device logs.
