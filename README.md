# 莲之空传统AI部 · 103 期活动记录动画

这里记录每一镜拍什么、依据哪些设定、实际用了哪一条、剪辑时取哪些帧。共享工具和通用设定分别来自 [工具链](<https://github.com/hasu-trad-ai-club/hasu_pipeline>) 与 [美术库](<https://github.com/hasu-trad-ai-club/hasu_art_library>)。

[第 1 话早班校车 · R02 晨间版](episodes/E01P1_Bus/README.md)　24 镜，67.25 秒。[制作复盘](episodes/E01P1_Bus/retrospective.md) · [逐镜工作流](episodes/E01P1_Bus/shots.md) · [校验与接手](episodes/E01P1_Bus/handoff.md)。本段使用独立版本锁。

## 先看一镜

[E00 巴士 T01](<episodes/E00/shots/T01/README.md>) 是内部试验记录，不是正式集数或画风定稿。两行分镜实际是一次连续拉远。仓内保留 [分镜摘录](<episodes/E00/storyboard/shots.csv>)、[镜头卡](<episodes/E00/shots/T01/shot.json>) 和实际执行过的 [ComfyUI API 图](<episodes/E00/shots/T01/workflow.api.json>)。**不附音视频、原始参考图、未审原画和模型**，不具备开箱即渲染的输入条件。

将三个仓库并排克隆，安装 Git LFS 和 Python 3.10+。在本仓根目录运行：

```bash
git lfs install --local
python3 ../hasu_pipeline/tools/check_shot.py episodes/E00/shots/T01
```

[依赖锁](<dependencies.lock.json>) 记录当前工程采用的两个仓库提交，不代表 POC 当时的环境。复核历史版本时在干净克隆中按锁定提交 `git checkout --detach <commit>`。升级依赖用单独 PR，写明受影响的镜头。

## 新镜头交接

| `episodes/<集号>/` 下的位置 | 维护内容 |
| --- | --- |
| `script/` | 经许可的台词、字幕、说话人和音轨时间码；见 [台词表模板](<templates/dialogue.csv>) |
| `storyboard/` | 分镜行、取景、动作、真实切点和连续单元；审核过的分镜图放 `boards/` |
| `shots/<连续单元>/` | 镜头卡、实际提示词与有序参考、UI/API 图、候选与选条理由；正式原画放 `keyframes/` |
| `editing/` | 取帧和层次、剪辑时间线、字幕和声音偏移、调色、成片 QC |

以连续机位为制作单位，一镜可多条、多层。使用从 0 起的半开区间 `[in,out)`，不要把分镜行边界当切点。一次 PR 只改一镜或一组相关切点，注明动机、需要对比的帧、遗留问题及审核人。

## 文件边界

- 定稿图需先确认共享权限，再按 [LFS 规则](<.gitattributes>) 提交。按镜取图：`git lfs pull --include='episodes/E00/shots/T01/keyframes/**'`。当前 T01 只有文字记录，此命令不会下载原画。
- 生成原条、审片版、**最终成片**、母带、音频、模型和压缩包不进 Git 或 LFS。仓外用稳定媒体 ID 与 SHA-256 定位。不要提交签名 URL、个人地址或嵌入媒体的 JSON/HTML。
- 本地输入放 `private/`，临时生成放 `output/`。提交前核对 `git status` 与 `git lfs status`；只提交 [白名单](<.gitignore>) 允许的源文件。固定种子无法代替保留入选原条。

## 第一话早班校车归档许可

[早班校车归档](episodes/E01P1_Bus/README.md) 中新增的原创脚本、工作流配置、制作记录及说明文档采用 [MITNC-1.0（MIT + No Claude）](LICENSE-MITNC.md)。许可仅限贡献者有权授权的部分。原作角色、台词、音视频、既有设定及其他第三方内容保留原有权利。
## 许可

本仓原创镜头卡、模板与制作文本按 [MITNC-1.1](<LICENSE>)（MIT + No Capture License，SPDX：`LicenseRef-MITNC-1.1`）许可。这是 source-available 许可，不是 OSI 开源许可；完整条款及排除范围见 [LICENSE](<LICENSE>)。

**本许可不覆盖仓内角色形象、原片、参考素材或其他人拥有权利的内容**；这些素材仍归各权利人所有，使用前须另行确认授权。
