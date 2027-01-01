# Visual novel porting · Galgame Port

[简体中文](README.md) · [Skill](skills/galgame-port/SKILL.md) · [Contribute](CONTRIBUTING.md)

Will loading a save lead to the same next line? Trace one choice from the original through the build to the player’s actual input. Install `$galgame-port` once for all three approaches. The field guides are in Chinese.

| Approach | Start here | Example |
| --- | --- | --- |
| [Godot](skills/galgame-port/references/godot/engine.md) | Scene tree, events and asynchronous requests | [Stale thumbnails](skills/galgame-port/references/godot/cases/limelight.md) |
| [Ren’Py](skills/galgame-port/references/renpy/engine.md) | Scripts, screens, ATL, rollback and external interpreters | [Empty quickload slot](skills/galgame-port/references/renpy/cases/quickload.md) |
| [Native engines](skills/galgame-port/references/native/engine.md) | Original scripts with a native or compatible runtime | [Persistent unlocks](skills/galgame-port/references/native/cases/tsumamigui-g2.md) |

**Shared methods** · [Scope](skills/galgame-port/references/shared/workflow.md) · [Priorities](skills/galgame-port/references/shared/delivery.md) · [Coverage](skills/galgame-port/references/shared/validation.md#scope) · [UI](skills/galgame-port/references/shared/ui.md) · [Touch](skills/galgame-port/references/shared/android.md) · [Performance](skills/galgame-port/references/shared/performance.md) · [Comparison](skills/galgame-port/references/shared/differences.md)

## Install from the command line

Choose PowerShell or a POSIX shell with Python 3.11+ and the Codex skill installer. Adjust the installer path for a custom CODEX_HOME. Check local changes before replacing an existing installation.

```powershell
py "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo keshi77Y/galgame-port --path skills/galgame-port
```

```sh
python3 "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo keshi77Y/galgame-port --path skills/galgame-port
```

> Use $galgame-port to identify the runtime, find a missing branch and test both choices from one save. Compare the next line after restart and report gaps.

## Browse by title

The title opens a case branch. The last column links to the same material on main. Tsumamigui uses AliceHub. The FV study covers two engines. The quickload example uses synthetic data.

| Title or example | Approach | Question | Read on main |
| --- | --- | --- | --- |
| [Empty slot](https://github.com/keshi77Y/galgame-port/tree/case/renpy-quickload) | Ren’Py | Why does a disabled button advance dialogue? | [Step 7](skills/galgame-port/references/renpy/cases/quickload.md) |
| [邪娠娼館](https://github.com/keshi77Y/galgame-port/tree/case/jashin) | Ren’Py | Why did one replay add five CGs to story progress? | [Replay isolation and APK filenames](skills/galgame-port/references/renpy/cases/jashin.md) |
| [孕女](https://github.com/keshi77Y/galgame-port/tree/case/harame) | Ren’Py | Why does the gallery still show a numbered list when every image opens? | [Gallery artwork, hit masks and audio sampling](skills/galgame-port/references/renpy/cases/harame.md) |
| [妻蜜ねぶり](https://github.com/keshi77Y/galgame-port/tree/case/tumamitu) | Ren’Py | Does a fast-forwarding replay stay on the same line when the UI is hidden? | [First tap and replay timers](skills/galgame-port/references/renpy/cases/tumamitu.md) |
| [らぶらぶらいふ](https://github.com/keshi77Y/galgame-port/tree/case/lll) | Ren’Py | Which button did the player use when two choices show the same character? | [Time slots and conditional dialogue](skills/galgame-port/references/renpy/cases/lll.md) |
| [らぶらぶ☆プリンセス](https://github.com/keshi77Y/galgame-port/tree/case/llp) | Ren’Py | Why is the bonus story still locked after the credits? | [Shared chapters and completion flags](skills/galgame-port/references/renpy/cases/llp.md) |
| [らぶらぶシスターズ](https://github.com/keshi77Y/galgame-port/tree/case/lls) | Ren’Py | Does the group route open in a different play order? | [Route order and restored choices](skills/galgame-port/references/renpy/cases/lls.md) |
| [Wannya Café](https://github.com/keshi77Y/galgame-port/tree/case/exhibit-wn) | Ren’Py | Why does a save show the pause menu? | [Thumbnails and outfit changes](skills/galgame-port/references/renpy/cases/exhibit-wn.md) |
| [Nyan Café Macchiato](https://github.com/keshi77Y/galgame-port/tree/case/exhibit-nc) | Ren’Py | How can a replay skip lines without shifting dialogue? | [Voice slots and skip controls](skills/galgame-port/references/renpy/cases/exhibit-nc.md) |
| [Tsumamigui 1](https://github.com/keshi77Y/galgame-port/tree/case/tsumamigui-g1) | Native | What uses the return value of a missing image? | [Missing assets and endings](skills/galgame-port/references/native/cases/tsumamigui-g1.md) |
| [Tsumamigui 2](https://github.com/keshi77Y/galgame-port/tree/case/tsumamigui-g2) | Native | Why is a purchased replay locked after restart? | [Purchases and ordinary saves](skills/galgame-port/references/native/cases/tsumamigui-g2.md) |
| [Tsumamigui 3](https://github.com/keshi77Y/galgame-port/tree/case/tsumamigui-g3) | Native | How do you match scenes when message IDs shift in the official Chinese edition? | [Missing text, edition changes and saves](skills/galgame-port/references/native/cases/tsumamigui-g3.md) |
| [Oyakorankan](https://github.com/keshi77Y/galgame-port/tree/case/oyakorankan) | Native | Why can the touch panel start auto-play but fail to stop it? | [Direct APK reads, hover feedback and cross-route saves](skills/galgame-port/references/native/cases/oyakorankan.md) |
| [Haharanman](https://github.com/keshi77Y/galgame-port/tree/case/haharanman) | Native | Why does returning from the unlocked gallery hang? | [Direct APK reads, SDL shutdown and mixed encodings](skills/galgame-port/references/native/cases/haharanman.md) |
| [Okusama](https://github.com/keshi77Y/galgame-port/tree/case/okusama) | Native | Why does background audio repeat after a line ends in replay? | [Loop boundaries, mixer groups and separate saves for two chapters](skills/galgame-port/references/native/cases/okusama.md) |
| [Tsuma Shibori](https://github.com/keshi77Y/galgame-port/tree/case/tsumashibori) | Native | Why does the dialogue remain after hiding the toolbar? | [Story and replay input, accidental advances and movie offsets](skills/galgame-port/references/native/cases/tsumashibori.md) |
| [Hitozuma Kasumi-san 1](https://github.com/keshi77Y/galgame-port/tree/case/kasumi-g1) | Godot | Why does the ending skip the opening bars of the same song? | [Playback position and replay translations](skills/galgame-port/references/godot/cases/kasumi-g1.md) |
| [Hitozuma Kasumi-san 2](https://github.com/keshi77Y/galgame-port/tree/case/kasumi-g2) | Godot | Why does undoing one page lose the previous choice? | [Long gaps and branch state](skills/galgame-port/references/godot/cases/kasumi-g2.md) |
| [Aku no Onna Kanbu 2](https://github.com/keshi77Y/galgame-port/tree/case/akuonna2) | Godot | Why are system bars still visible in immersive mode? | [Window preferences, Back during name entry and anonymous speakers](skills/galgame-port/references/godot/cases/akuonna2.md) |
| [Aku no Onna Kanbu Full Moon Night](https://github.com/keshi77Y/galgame-port/tree/case/akuonna-fmn) | Godot | Why do larger buttons reveal a second menu? | [Focus artwork, tap handling and collection isolation](skills/galgame-port/references/godot/cases/akuonna-fmn.md) |
| [Kyonyuu Fantasy 4](https://github.com/keshi77Y/galgame-port/tree/case/kf4) | Godot | Why does the preview keep showing the bonus outfit? | [Costume changes, scene assets and restored transitions](skills/galgame-port/references/godot/cases/kf4.md) |
| [Tsuki ni Yorisou Otome no Sahou](https://github.com/keshi77Y/galgame-port/tree/case/moon1) | Godot | Why does a track go silent only on re-entry? | [Stage persistence and four entry traces](skills/galgame-port/references/godot/cases/moon1.md) |
| [Tsuki ni Yorisou Otome no Sahou 2 FV](https://github.com/keshi77Y/galgame-port/tree/case/fv2) | Godot + Ren’Py | Why can tapping a hidden Save button advance the story? | [Input and memory](skills/galgame-port/references/shared/cases/fv2.md) |
| [Sanoba Witch](https://github.com/keshi77Y/galgame-port/tree/case/sanoba) | Godot | Why did 12 endings leave 561 rows unseen? | [Coverage and regression](skills/galgame-port/references/godot/cases/sanoba.md) |
| [LimeLight Lemonade Jam](https://github.com/keshi77Y/galgame-port/tree/case/limelight) | Godot | How can a correct final frame hide a stale thumbnail? | [Frame traces and packaging](skills/galgame-port/references/godot/cases/limelight.md) |
| [WanaKuri G1](https://github.com/keshi77Y/galgame-port/tree/case/wanakuri-g1) | Godot | Why does an effect repeat and follow the next line? | [Audio and saves](skills/galgame-port/references/godot/cases/wanakuri-g1.md) |
| [WanaKuri G2](https://github.com/keshi77Y/galgame-port/tree/case/wanakuri-g2) | Godot | Why does the first tap after hiding the UI select a choice or skip a CG? | [Input and unlocks](skills/galgame-port/references/godot/cases/wanakuri-g2.md) |
| [WanaKuri G3](https://github.com/keshi77Y/galgame-port/tree/case/wanakuri-g3) | Godot | Which ending wins a tie, and how can we check both sides of the credits? | [Ending thresholds](skills/galgame-port/references/godot/cases/wanakuri-g3.md) |

## Run from the repository root

These checks use synthetic records. Collect separate evidence for real projects. See the [validation guide](skills/galgame-port/references/shared/validation.md).

```sh
python skills/galgame-port/scripts/check_port.py
python skills/galgame-port/scripts/check_native.py
python skills/galgame-port/scripts/check_gallery.py
```

File new cases under their implementation first, update the index, then extract reusable methods. See [maintenance](CONTRIBUTING.md).

[Engine study](https://github.com/keshi77Y/renpy-godot-porting-study) · [Visual review](https://github.com/keshi77Y/galgame-gpu-review) · [Regression](https://github.com/keshi77Y/zetesis-logon)

[MIT](LICENSE) covers original guides, code and synthetic examples. Artwork, character designs, screenshots and the illustrated PDF are excluded. No games, source assets or private traces are included in the skill.

<details>
<summary>Bonus · The original porting sketchbook</summary>

Eight illustrated pages from the early days of the project.

[Read online](https://github.com/keshi77Y/galgame-port/tree/artbook) · [Download PDF (24.2 MiB)](https://raw.githubusercontent.com/keshi77Y/galgame-port/artbook/VN-Porting-Illustrated.pdf)

</details>
