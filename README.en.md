# Visual novel porting with Godot

[简体中文](README.md) · [Ren’Py skill](https://github.com/keshi77Y/galgame-renpy-port) · [Illustrated guide](https://github.com/keshi77Y/galgame-godot-port/tree/artbook) · [PDF](https://raw.githubusercontent.com/keshi77Y/galgame-godot-port/artbook/VN-Porting-Illustrated.pdf) · [Skill instructions in Chinese](skills/galgame-godot-port/SKILL.md)

This Codex skill guides a visual novel port from a recorded interaction to a reproducible check. It covers Godot scene ownership, event routing, animation, resource scheduling and save restoration. The Chinese field guides cover source-engine behavior, UI fidelity, performance, Android controls, testing and the first QLiE case study.

## LimeLight Lemonade Jam · A stale thumbnail that disappears by the last frame

[Field notes in Chinese](skills/galgame-godot-port/references/limelight.md) · [Replay UI before and after hiding the controls](https://github.com/keshi77Y/galgame-godot-port/tree/artbook/cases/limelight) · [Synthetic failure](examples/stale-gallery.json)

![Opening eight thumbnails on Windows, one run per build](skills/galgame-godot-port/assets/limelight-timing.svg)

Run both commands from the repository root. The second exits with code 1 at `b frame 1 slot 1`. A late callback came from the previous visit even though both pages expected the same asset ID. This synthetic test illustrates a failure mode. The reported phone incident remains unconfirmed.

```sh
python skills/galgame-godot-port/scripts/check_gallery.py
python skills/galgame-godot-port/scripts/check_gallery.py examples/stale-gallery.json
```

## Taking over a playable but incomplete build

In the earlier build, 14 missing choice points were inside chapters that were already present. Compare independent source IDs with the build before prioritizing polish. The [production guide](skills/galgame-godot-port/references/delivery.md) covers branch recovery, selective retests and evidence reuse. The [retrospective](skills/galgame-godot-port/references/sanoba.md#lessons) explains which decisions helped or hurt.

From the installed skill directory, run this synthetic counterexample. Expect exit code 1. The build omits an entire chapter and a choice inside another chapter. A preview replaces a CG group even though the group counts agree.

```sh
python scripts/check_coverage.py assets/scope/source.json assets/scope/runs.json --compiled assets/scope/compiled.json
```

Omit the runs file for a preflight comparison. Observation fields stay null until you supply runs. A zero exit code indicates agreement only for the dimensions and stages supplied.

## Sanoba Witch case study

Twelve desktop playthroughs reached all twelve endpoints, but left 561 of 53,196 compiled rows unseen across 25 chapters. [Read the case study in Chinese](skills/galgame-godot-port/references/sanoba.md) or [try the synthetic example](examples/coverage/).

```sh
python skills/galgame-godot-port/scripts/check_coverage.py examples/coverage/source.json examples/coverage/runs.json
```

Expect exit code 1. Both endings were recorded, but the union of visits omits `garden.2`. The checker compares sets of chapter, choice point, ending and row IDs. It cannot validate event order, individual options or rendering.

## Try the offline checks

Run from the repository root with Python 3.11 or later. The fixtures contain only synthetic actions and geometry.

```sh
python skills/galgame-godot-port/scripts/check_port.py
python -m unittest discover -s tests
```

The first command compares 16 steps and three button rectangles. The tests deliberately introduce faults including stale input, skipped navigation levels and unsafe hit areas. Try a [single injected fault](examples/mistap.json).

```sh
python skills/galgame-godot-port/scripts/check_port.py --observed examples/mistap.json
```

Expect exit code `1` at step 12. The touch should only wake the hidden toolbar. The faulty record also advances the event and history counters. Every other row is unchanged to isolate this difference.

For the optional engine model, replace the path in the command below.

```sh
python skills/galgame-godot-port/scripts/run_probe.py --godot "PATH/TO/Godot_console.exe"
```

Godot runs a headless GDScript scene tree in a temporary project. The engine receives only the input sequence. The Python runner checks the resulting state transitions. This exercise does not test actual taps, rendering, persistent saves or the Android build.

## Use with a project

Copy [the skill folder](skills/galgame-godot-port/) to `~/.agents/skills/galgame-godot-port/` for a personal installation. For a project, use `.agents/skills/galgame-godot-port/` at the project root. See [Codex skills](https://developers.openai.com/codex/skills/). Keep the bundled resources together. Ask `$galgame-godot-port` to trace one interaction in a project you are authorized to use. Preserve a copy of the original behavior, explain mobile layout changes, then compare the resulting events and hit areas.

Use `--contract` and `--observed` with `check_port.py` for independently captured records. See the [expected](skills/galgame-godot-port/assets/contract.json) and [observed](skills/galgame-godot-port/assets/observed.json) formats. The optional `check_ui.py` requires Pillow and compares aligned opaque PNG captures. Check a small region separately from a full frame. A match cannot establish branch correctness or natural unlocks.

## Scope and license

The [Android study](https://github.com/keshi77Y/renpy-godot-porting-study) covers two implementations of one QLiE title. Each additional game needs independent verification. This repository contains no game assets, proprietary conversion pipeline or device logs.

[Download the main branch ZIP](https://github.com/keshi77Y/galgame-godot-port/archive/refs/heads/main.zip) for the small standalone package. The original guides, scripts and synthetic fixtures are available under the [MIT license](LICENSE). The separately hosted illustrations, character designs and PDF are outside that license. See [contributing](CONTRIBUTING.md) for a minimal issue report.
