# 贡献指南

欢迎提交能复现的 视觉小说移植问题、文档修订或合成测试。请先搜索相似记录，再把问题缩小到一次交互。

1. 写明引擎版本、平台、起始状态和最短操作。说明预期依据来自原作观察、移植约定还是待验证的假设。
2. 记录动作前后的事件、界面、历史长度或触控区域。使用虚构的编号和文本，参考[合成反例](skills/galgame-port/assets/examples/mistap.json)与[记录格式](skills/galgame-port/references/shared/validation.md)。
3. 修改脚本时附上失败和成功用例。在根目录执行 `python -m unittest discover -s tests -v`，写清真实设备或引擎上另行验证过的项目。
4. 性能问题附上指标单位、采样时点和复测次数。一次操作后内存升高还需检查后续变化。

请只提交有权按 [MIT](LICENSE) 分享的原创内容。请勿上传游戏包、原作脚本、图片、存档、完整日志、个人路径或设备标识。插画另行管理。

## 先归档作品，再更新索引，最后提炼共用方法

`main` 是唯一维护入口。作品分支只有根目录的中文版 README 不同，正文直接取自总 Skill 的案例。图册 `artbook` 单独维护。

1. 按实际实现，在 `skills/galgame-port/references/` 下的 `godot/cases/`、`renpy/cases/` 或 `native/cases/` 新建案例。跨路线对照放在 `shared/cases/`，注明每端独立的测量范围，标题下放一行独立标记，例如 `<!-- case: sample -->`。标记是长期使用的分支名后缀。写一个玩家会遇到的问题、可直接使用的提问、复现步骤、证据与适用范围。相对链接使用普通 Markdown，指向随 Skill 安装的文件。
2. 把新案例加入 `SKILL.md` 的作品表。在中英文首页各加一行，分别链接 `https://github.com/keshi77Y/galgame-port/tree/case/sample` 和主分支的案例文件。作品特有的数值和素材说明留在案例内。
3. 对照第二个入口或另一部作品验证适用范围，把共用方法放在 `references/shared/`，引擎细节留在各路线的 `engine.md`。
4. 在仓库根目录运行 `python tools/case_branches.py` 检查目录与相对链接。这一步不联网。必要时用合成记录补充测试，确认单独安装总 Skill 也能找到新方法。
5. 发布者将变更合入并推送 `main` 后，在干净的主分支运行 `python tools/case_branches.py --publish`。该命令会向 origin 发布作品分支，保留前一次提交。发现独立修改时先核对，禁止用强推抹去他人的工作。发布后用 `git diff --name-only origin/main origin/case/sample` 检查，正常只列出 `README.md`。

## Reporting in English

Include the engine version, platform, starting state, shortest input sequence and the first observed difference. Share synthetic data only. Run the tests above and distinguish checks on fixtures from observations on hardware.

## 合并前的版本

[Godot 主线](https://github.com/keshi77Y/galgame-port/commit/d42f8c8c7f0e5489591675b64c0e48bef6bc3c17) 与 [Ren’Py 主线](https://github.com/keshi77Y/galgame-port/commit/5088cec3ca7c489aaa39d3e31cd1c9447b05d3c0) 的历史分别作为合并提交的两个父系保留。原始发布标签分别为 `v0.1.0` 和 `renpy-v0.1.0`。旧版说明只适用于历史版本。当前安装命令见[首页](README.md)。
