# 24 镜取帧和工作流

先选镜号，点工作流名称打开可编辑画布，API 列查看真实执行参数。最后两列区分核心表演来自哪张图、这条素材取了多少帧。区间从零起算，末帧不含。点击镜号可查看最初 SV3 计划。第一轮只执行了 C13 到 D18。

| 镜号 | 片内起点 | 镜名 | R01 | R02 | 执行图 | R02 上游 | R02 素材区间 |
|---|---:|---|---|---|---|---|---|
| [A01](SV3/production/plans/A01.api.json) | 00:00+00f | 绽放的心愿 | [A01_fix](R01/workflows/A01.ui.json) | [A01_resolve](R02/workflows/A01_resolve.json) | [API](R02/production/plans/A01_resolve.api.json) | — | [0, 68) |
| [A02](SV3/production/plans/A02.api.json) | 00:02+20f | 身旁的声音 | [A02_brief](R01/workflows/A02.ui.json) | [A02_listen](R02/workflows/A02_listen.json) | [API](R02/production/plans/A02_listen.api.json) | — | [4, 86) |
| [A03](SV3/production/plans/A03.api.json) | 00:06+06f | 我们见过吗 | [A03_fix](R01/workflows/A03.ui.json) | [A03_keyed](R02/workflows/A03_keyed.json) | [API](R02/production/plans/A03_keyed.api.json) | — | [0, 81) |
| [A04](SV3/production/plans/A04.api.json) | 00:09+15f | 都是新生 | [A04_fix](R01/workflows/A04.ui.json) | [A04_collar](R02/workflows/A04_collar.json) | [API](R02/production/plans/A04_collar.api.json) | [A_Ribbon](R02/workflows/A_Ribbon.json) | [3, 100) |
| [A05](SV3/production/plans/A05.api.json) | 00:13+16f | 领口的双金线 | [A05_handoff](R01/workflows/A05.ui.json) | [A_Ribbon](R02/workflows/A_Ribbon.json) | [API](R02/production/plans/A_Ribbon.api.json) | 导演台直用 | [132, 172) |
| [A06](SV3/production/plans/A06.api.json) | 00:15+08f | 也在莲之空 | [A06_handoff](R01/workflows/A06.ui.json) | [A06_keyed](R02/workflows/A06_keyed.json) | [API](R02/production/plans/A06_keyed.api.json) | — | [6, 67) |
| [A07](SV3/production/plans/A07.api.json) | 00:17+21f | 请多关照 | [A07_fix](R01/workflows/A07.ui.json) | [A07_keyed](R02/workflows/A07_keyed.json) | [API](R02/production/plans/A07_keyed.api.json) | — | [10, 50) |
| [A08](SV3/production/plans/A08.api.json) | 00:19+13f | 真健谈啊 | [A08_fix](R01/workflows/A08.ui.json) | [A08_keyed](R02/workflows/A08_keyed.json) | [API](R02/production/plans/A08_keyed.api.json) | — | [7, 90) |
| [B09](SV3/production/plans/B09.api.json) | 00:23+00f | 身体好轻 | [B09_portrait](R01/workflows/B09.ui.json) | [B09_release](R02/workflows/B09_release.json) | [API](R02/production/plans/B09_release.api.json) | [B09_arc](R02/workflows/B09_arc.json) | [8, 120) |
| [B10](SV3/production/plans/B10.api.json) | 00:27+16f | 关在仓房里 | [B10_boardfix](R01/workflows/B10.ui.json) | [B10_daylight](R02/workflows/B10_daylight.json) | [API](R02/production/plans/B10_daylight.api.json) | [B09_arc](R02/workflows/B09_arc.json) | [0, 90) |
| [B11](SV3/production/plans/B11.api.json) | 00:31+10f | 窗格的树影 | [B11_dual](R01/workflows/B11.ui.json) | [B11_ride](R02/workflows/B11_ride.json) | [API](R02/production/plans/B11_ride.api.json) | [B11_morning](R02/workflows/B11_morning.json) | [3, 35) |
| [B12](SV3/production/plans/B12.api.json) | 00:32+18f | 终于自由了 | [B12_dual](R01/workflows/B12.ui.json) | [B12_keyed](R02/workflows/B12_keyed.json) | [API](R02/production/plans/B12_keyed.api.json) | — | [0, 72) |
| [C13](SV3/production/plans/C13.api.json) | 00:35+18f | 礼貌地回应 | [C13_fix](R01/workflows/C13.ui.json) | [C13_nod](R02/workflows/C13_nod.json) | [API](R02/production/plans/C13_nod.api.json) | [C_Goodbye](R02/workflows/C_Goodbye.json) | [0, 48) |
| [C14](SV3/production/plans/C14.api.json) | 00:37+18f | 起身道别 | [C14_cue](R01/workflows/C14.ui.json) | [C14_rise](R02/workflows/C14_rise.json) | [API](R02/production/plans/C14_rise.api.json) | [C_Goodbye](R02/workflows/C_Goodbye.json) | [4, 71) |
| [C15](SV3/production/plans/C15.api.json) | 00:40+13f | 等一下 | [C15_fix](R01/workflows/C15.ui.json) | [C15_morning](R02/workflows/C15_morning.json) | [API](R02/production/plans/C15_morning.api.json) | — | [2, 48) |
| [C16](SV3/production/plans/C16.api.json) | 00:42+11f | 再聊一会儿 | [C16_expressive](R01/workflows/C16.ui.json) | [C16_cadence](R02/workflows/C16_cadence.json) | [API](R02/production/plans/C16_cadence.api.json) | [C16_keyed](R02/workflows/C16_keyed.json) | [5, 84) |
| [D17](SV3/production/plans/D17.api.json) | 00:45+18f | 相邻的空座 | [D17_reply](R01/workflows/D17.ui.json) | [D17_keyed](R02/workflows/D17_keyed.json) | [API](R02/production/plans/D17_keyed.api.json) | — | [4, 68) |
| [D18](SV3/production/plans/D18.api.json) | 00:48+10f | 这就是命运 | [D18_dual](R01/workflows/D18.ui.json) | [D18_keyed](R02/workflows/D18_keyed.json) | [API](R02/production/plans/D18_keyed.api.json) | — | [1, 55) |
| [D19](SV3/production/plans/D19.api.json) | 00:50+16f | 算不上缘分 | [D19_dual](R01/workflows/D19.ui.json) | [D19_keyed](R02/workflows/D19_keyed.json) | [API](R02/production/plans/D19_keyed.api.json) | — | [8, 82) |
| [D20](SV3/production/plans/D20.api.json) | 00:53+18f | 你的名字 | [D20_dual](R01/workflows/D20.ui.json) | [D20_keyed](R02/workflows/D20_keyed.json) | [API](R02/production/plans/D20_keyed.api.json) | — | [4, 86) |
| [E21](SV3/production/plans/E21.api.json) | 00:57+04f | 村野沙耶香 | [E21_cue](R01/workflows/E21.ui.json) | [E_Seat](R02/workflows/E_Seat.json) | [API](R02/production/plans/E_Seat.api.json) | 导演台直用 | [1, 55) |
| [E22](SV3/production/plans/E22.api.json) | 00:59+10f | 日野下同学 | [E22_cue](R01/workflows/E22.ui.json) | [E_Seat](R02/workflows/E_Seat.json) | [API](R02/production/plans/E_Seat.api.json) | 导演台直用 | [73, 162) |
| [E23](SV3/production/plans/E23.api.json) | 01:03+03f | 叫我花帆就好 | [E23_boardfix](R01/workflows/E23.ui.json) | [E23_introduce](R02/workflows/E23_introduce.json) | [API](R02/production/plans/E23_introduce.api.json) | — | [4, 72) |
| [E24](SV3/production/plans/E24.api.json) | 01:05+23f | 欲言又止 | [E24_brief](R01/workflows/E24.ui.json) | [E24_cadence](R02/workflows/E24_cadence.json) | [API](R02/production/plans/E24_cadence.api.json) | [E24_keyed](R02/workflows/E24_keyed.json) | [1, 32) |

[表情编号、余量、母带位置和中调](edits.csv) · [29 组工作流依赖](R02/production/index.json) · [绘制与视频提示词](R02/production/Asa_prompts.json) · [回到审片记录](README.md)
