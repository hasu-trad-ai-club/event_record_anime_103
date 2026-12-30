# 第 1 话 PART 1 · 早班校车

**推荐从 [R02 晨间版](R02/README.md) 和 [24 镜取帧与画布](shots.md) 看起。** 这段从花帆许下心愿开始，到沙耶香听到自己的名字为止。内部审片，时长 67.25 秒，24 fps，共 1,614 帧。原片对应 00:31.750 至 01:39.000。

| 想解决的问题 | 从这里进入 |
|---|---|
| 为什么删掉多余推拉，窗外该出现什么 | [各轮经验与剧情判断](retrospective.md) · [R01 机位动机](R01/production/机位表.csv) |
| 某个切点选了哪一条，余量怎么算 | [逐镜对照](shots.md) · [编辑决定表](edits.csv) · [素材与脚本边界](handoff.md) |
| 花帆的「等一下」和「再聊一会儿」如何分开 | [单镜 C15](R02/workflows/C15_morning.json) · [三点引导 C16](R02/workflows/C16_cadence.json) · [冬服表情补表](https://github.com/hasu-trad-ai-club/hasu_art_library/blob/5f9e7400f827427f270578ed1da4ca822eae95b4/styles/winter_v02/dialogue_r02/README.md) |
| 怎么接前一镜的动作，哪里保留固定机位 | [起身道别](R02/workflows/C_Goodbye.json) · [先后落座](R02/workflows/E_Seat.json) · [唯一的强调 D18](R02/workflows/D18_keyed.json) |
| 怎样继续重用和检查 | [工具链手册](https://github.com/hasu-trad-ai-club/hasu_pipeline/blob/7125fab144a190dda12101f0a72b743ee20d46ae/workflows/h3-dialogue.md) · [仓库版本锁](dependencies.lock.json) · [画布重载记录](R02/production/import_check.json) |
| 本次实际生成了什么 | [绘制与逐镜提示词](R02/production/Asa_prompts.json) · [输入、原条与跨镜依赖](R02/production/index.json) · [成片校验结果](R02/production/checks/validation.json) |

## 版本关系

[十秒声画试验与早期分镜](baseline/README.md) → [SV3 六镜](SV3/README.md) → [R01 固定机位版](R01/README.md) → [R02 晨间版](R02/README.md)

- R02 按入学日晴朗的早晨设计。统一车厢、太阳和连续道路。23 镜固定，只有 48.417 至 50.667 秒向花帆靠近，收在闭眼浅笑。
- 在两版均能稳定跟踪的 17 镜里，植被向左位移的占比从 25.4% 到 99.3%。C15 的张口幅度估计从 22.9% 到 10.2%。[样本、方法和例外](R02/README.md) 都保留，不把这些测量折算为综合评分。
- 4 个导演台双镜单元实际运行并接入 5 帧上下文。只在动作与机位都合适时选用二采原条，另外几处把动作或表演帧交给本镜原画和三维构图。

此目录保存文字、参数、画布、实测结果与离线摄影代码。交付视频、音轨、模型、预演素材、整包和运行日志均留在仓外。两张补表及引用单格在私有美术库独立待审，原人设定稿未变动。

本次归档的原创部分采用 [MITNC-1.0](../../LICENSE-MITNC.md)，[许可范围](../../README.md#第一话早班校车归档许可)不含原作及第三方素材。
