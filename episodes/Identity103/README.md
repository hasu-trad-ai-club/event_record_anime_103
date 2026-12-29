# アイデンティティ｜103 期 9 月度 · みらくらぱーく！

**C01 静态原画：S01–S10，52 张，覆盖前 53 秒。** 另有双人试画 3 张，位于下方独立表中。只核准静态作画；不是动画通过，也不是全曲定稿。仅供团队内部制作和校对，不公开分发，不含训练许可。

[人设和画风](https://github.com/hasu-trad-ai-club/hasu_art_library/blob/68163876c6ca41231e4b4d8588e70a18114f8661/styles/identity_v02/README.md) · [五图模板与局修示例](https://github.com/hasu-trad-ai-club/hasu_pipeline/blob/b69d3dae7dccff6aeff274b804c79e69112c378a/prompts/live-duo.md) · [本曲依赖锁](<dependencies.lock.json>) · [审核依据](<selection.json>) · [参考图 ID 与校验值](<references.json>)

例如 [S03-01 原图](<shots/S03/keyframes/S03_01_C0118_F0579_v01.png>) 的[英文原词](<shots/S03/prompts/S03_01_C0118_F0579_v01.txt>)对应五图：F0579 实录、同镜时序、双人 B、慈 G、衣装。下方**点编号看原图，点「原词」看当次请求，点镜号查版本、图序和校验值**。原画编号按播放顺序排列，不代表绘制顺序。

## C01 · 一校回传

按 2026-12-29 项目负责人回传表的「评审意见」选择通过版本，未使用旧「状态」或目录中版本号最大者。未纳入 37 张重做、29 张空白及后来的待审重画。C 为半曲片内帧，F 为实录帧；均从 0 起，30 fps，区间左闭右开。此处 S01–S10 满足 F = C + 461。

| 镜号 / 记录 | 内容 | C 区间 | F 区间 | 原画数 |
| --- | --- | --- | --- | ---: |
| [S01](<shots/S01/shot.json>) | 蓝幕下相望 | [0, 38) | [461, 499) | 3 |
| [S02](<shots/S02/shot.json>) | 双人亮相 | [38, 118) | [499, 579) | 4 |
| [S03](<shots/S03/shot.json>) | 双人环绕长镜 | [118, 671) | [579, 1132) | 15 |
| [S04](<shots/S04/shot.json>) | 相望、对唱 | [671, 834) | [1132, 1295) | 5 |
| [S05](<shots/S05/shot.json>) | 前后换位 | [834, 1051) | [1295, 1512) | 5 |
| [S06](<shots/S06/shot.json>) | 瑠璃乃抬袖 | [1051, 1176) | [1512, 1637) | 5 |
| [S07](<shots/S07/shot.json>) | 从舞台后反打 | [1176, 1228) | [1637, 1689) | 3 |
| [S08](<shots/S08/shot.json>) | 慈走到前景 | [1228, 1402) | [1689, 1863) | 4 |
| [S09](<shots/S09/shot.json>) | 俯身、回转 | [1402, 1540) | [1863, 2001) | 4 |
| [S10](<shots/S10/shot.json>) | 双人蓄力 | [1540, 1590) | [2001, 2051) | 4 |

**S03-02 / C160 使用提醒**：这张原画通过了静态审核，但同帧人物和舞台柱位置与实录不完全重合。用作运动锚点前需另核相邻帧；本次保存回传版本，不以试验校正图替换。

### 逐张取图与原词

| 原画 | C | F | 提示词 | 参考顺序（从图 1 开始） |
| --- | ---: | ---: | --- | --- |
| [S01-01 v01](<shots/S01/keyframes/S01_01_C0021_F0482_v01.png>) | 21 | 482 | [原词](<shots/S01/prompts/S01_01_C0021_F0482_v01.txt>) | F0482 → 同镜时序 → S01-02-v01 → 衣装 |
| [S01-02 v01](<shots/S01/keyframes/S01_02_C0033_F0494_v01.png>) | 33 | 494 | [原词](<shots/S01/prompts/S01_02_C0033_F0494_v01.txt>) | F0494 → 同镜时序 → Duo01-B → 衣装 |
| [S01-03 v01](<shots/S01/keyframes/S01_03_C0037_F0498_v01.png>) | 37 | 498 | [原词](<shots/S01/prompts/S01_03_C0037_F0498_v01.txt>) | F0498 → 同镜时序 → S01-02-v01 → 衣装 |
| [S02-01 v02](<shots/S02/keyframes/S02_01_C0038_F0499_v02.png>) | 38 | 499 | [原词](<shots/S02/prompts/S02_01_C0038_F0499_v02.txt>) | F0499 → S01-03-v01 → 衣装 |
| [S02-02 v03](<shots/S02/keyframes/S02_02_C0065_F0526_v03.png>) | 65 | 526 | [原词](<shots/S02/prompts/S02_02_C0065_F0526_v03.txt>) | F0526 → 旧稿 S02-02-v02 → 定位图 |
| [S02-03 v02](<shots/S02/keyframes/S02_03_C0085_F0546_v02.png>) | 85 | 546 | [原词](<shots/S02/prompts/S02_03_C0085_F0546_v02.txt>) | F0546 → 旧稿 S02-02-v01 → 旧稿 S02-03-v01 |
| [S02-04 v01](<shots/S02/keyframes/S02_04_C0117_F0578_v01.png>) | 117 | 578 | [原词](<shots/S02/prompts/S02_04_C0117_F0578_v01.txt>) | F0578 → 同镜时序 → 旧稿 S02-03-v01 → 衣装 |
| [S03-01 v01](<shots/S03/keyframes/S03_01_C0118_F0579_v01.png>) | 118 | 579 | [原词](<shots/S03/prompts/S03_01_C0118_F0579_v01.txt>) | F0579 → 同镜时序 → Duo01-B → 慈 G → 衣装 |
| [S03-02 v01](<shots/S03/keyframes/S03_02_C0160_F0621_v01.png>) | 160 | 621 | [原词](<shots/S03/prompts/S03_02_C0160_F0621_v01.txt>) | F0621 → 同镜时序 → S03-01-v01 → Duo01-B → 衣装 |
| [S03-03 v01](<shots/S03/keyframes/S03_03_C0197_F0658_v01.png>) | 197 | 658 | [原词](<shots/S03/prompts/S03_03_C0197_F0658_v01.txt>) | F0658 → 同镜时序 → S03-02-v01 → 衣装 |
| [S03-04 v02](<shots/S03/keyframes/S03_04_C0253_F0714_v02.png>) | 253 | 714 | [原词](<shots/S03/prompts/S03_04_C0253_F0714_v02.txt>) | F0714 → 旧稿 S03-04-v01 → 衣装 |
| [S03-05 v02](<shots/S03/keyframes/S03_05_C0289_F0750_v02.png>) | 289 | 750 | [原词](<shots/S03/prompts/S03_05_C0289_F0750_v02.txt>) | F0750 → 旧稿 S03-05-v01 → 衣装 |
| [S03-06 v01](<shots/S03/keyframes/S03_06_C0349_F0810_v01.png>) | 349 | 810 | [原词](<shots/S03/prompts/S03_06_C0349_F0810_v01.txt>) | F0810 → 同镜时序 → 旧稿 S03-05-v01 → S03-03-v01 → 衣装 |
| [S03-07 v01](<shots/S03/keyframes/S03_07_C0398_F0859_v01.png>) | 398 | 859 | [原词](<shots/S03/prompts/S03_07_C0398_F0859_v01.txt>) | F0859 → 同镜时序 → 旧稿 S03-04-v01 → S03-03-v01 → 衣装 |
| [S03-08 v01](<shots/S03/keyframes/S03_08_C0439_F0900_v01.png>) | 439 | 900 | [原词](<shots/S03/prompts/S03_08_C0439_F0900_v01.txt>) | F0900 → 同镜时序 → 慈 G → 旧稿 S03-05-v01 → 衣装 |
| [S03-09 v01](<shots/S03/keyframes/S03_09_C0454_F0915_v01.png>) | 454 | 915 | [原词](<shots/S03/prompts/S03_09_C0454_F0915_v01.txt>) | F0915 → 同镜时序 → S03-08-v01 → 慈 G → 衣装 |
| [S03-10 v02](<shots/S03/keyframes/S03_10_C0484_F0945_v02.png>) | 484 | 945 | [原词](<shots/S03/prompts/S03_10_C0484_F0945_v02.txt>) | F0945 → 旧稿 S03-10-v01 → 定位图 |
| [S03-11 v02](<shots/S03/keyframes/S03_11_C0502_F0963_v02.png>) | 502 | 963 | [原词](<shots/S03/prompts/S03_11_C0502_F0963_v02.txt>) | F0963 → 旧稿 S03-11-v01 → 定位图 |
| [S03-12 v01](<shots/S03/keyframes/S03_12_C0526_F0987_v01.png>) | 526 | 987 | [原词](<shots/S03/prompts/S03_12_C0526_F0987_v01.txt>) | F0987 → 同镜时序 → 旧稿 S03-11-v01 → 慈 G → 衣装 |
| [S03-13 v01](<shots/S03/keyframes/S03_13_C0553_F1014_v01.png>) | 553 | 1014 | [原词](<shots/S03/prompts/S03_13_C0553_F1014_v01.txt>) | F1014 → 同镜时序 → S03-07-v01 → S03-12-v01 → 衣装 |
| [S03-14 v01](<shots/S03/keyframes/S03_14_C0607_F1068_v01.png>) | 607 | 1068 | [原词](<shots/S03/prompts/S03_14_C0607_F1068_v01.txt>) | F1068 → 同镜时序 → S03-12-v01 → 慈 G → 衣装 |
| [S03-15 v01](<shots/S03/keyframes/S03_15_C0670_F1131_v01.png>) | 670 | 1131 | [原词](<shots/S03/prompts/S03_15_C0670_F1131_v01.txt>) | F1131 → 同镜时序 → S03-14-v01 → S03-12-v01 → 衣装 |
| [S04-01 v01](<shots/S04/keyframes/S04_01_C0671_F1132_v01.png>) | 671 | 1132 | [原词](<shots/S04/prompts/S04_01_C0671_F1132_v01.txt>) | F1132 → 同镜时序 → Duo01-B → 衣装 → 慈 G |
| [S04-02 v01](<shots/S04/keyframes/S04_02_C0704_F1165_v01.png>) | 704 | 1165 | [原词](<shots/S04/prompts/S04_02_C0704_F1165_v01.txt>) | F1165 → 同镜时序 → S04-01-v01 → 衣装 |
| [S04-03 v02](<shots/S04/keyframes/S04_03_C0748_F1209_v02.png>) | 748 | 1209 | [原词](<shots/S04/prompts/S04_03_C0748_F1209_v02.txt>) | F1209 → 同镜时序 → S04-02-v01 → 衣装 |
| [S04-04 v01](<shots/S04/keyframes/S04_04_C0805_F1266_v01.png>) | 805 | 1266 | [原词](<shots/S04/prompts/S04_04_C0805_F1266_v01.txt>) | F1266 → 同镜时序 → S04-03-v02 → 衣装 |
| [S04-05 v01](<shots/S04/keyframes/S04_05_C0833_F1294_v01.png>) | 833 | 1294 | [原词](<shots/S04/prompts/S04_05_C0833_F1294_v01.txt>) | F1294 → 同镜时序 → S04-04-v01 → 衣装 |
| [S05-01 v01](<shots/S05/keyframes/S05_01_C0834_F1295_v01.png>) | 834 | 1295 | [原词](<shots/S05/prompts/S05_01_C0834_F1295_v01.txt>) | F1295 → 同镜时序 → S04-05-v01 → 衣装 |
| [S05-02 v01](<shots/S05/keyframes/S05_02_C0879_F1340_v01.png>) | 879 | 1340 | [原词](<shots/S05/prompts/S05_02_C0879_F1340_v01.txt>) | F1340 → 同镜时序 → S05-01-v01 → 衣装 |
| [S05-03 v02](<shots/S05/keyframes/S05_03_C0949_F1410_v02.png>) | 949 | 1410 | [原词](<shots/S05/prompts/S05_03_C0949_F1410_v02.txt>) | F1410 → 同镜时序 → S05-02-v01 → 衣装 |
| [S05-04 v02](<shots/S05/keyframes/S05_04_C1007_F1468_v02.png>) | 1007 | 1468 | [原词](<shots/S05/prompts/S05_04_C1007_F1468_v02.txt>) | F1468 → 同镜时序 → S05-03-v02 → 衣装 |
| [S05-05 v01](<shots/S05/keyframes/S05_05_C1050_F1511_v01.png>) | 1050 | 1511 | [原词](<shots/S05/prompts/S05_05_C1050_F1511_v01.txt>) | F1511 → 同镜时序 → S05-04-v02 → 衣装 |
| [S06-01 v02](<shots/S06/keyframes/S06_01_C1051_F1512_v02.png>) | 1051 | 1512 | [原词](<shots/S06/prompts/S06_01_C1051_F1512_v02.txt>) | F1512 → 旧稿 S06-01-v01 → 定位图 → 衣装 |
| [S06-02 v01](<shots/S06/keyframes/S06_02_C1074_F1535_v01.png>) | 1074 | 1535 | [原词](<shots/S06/prompts/S06_02_C1074_F1535_v01.txt>) | F1535 → 同镜时序 → 旧稿 S06-01-v01 → 衣装 |
| [S06-03 v02](<shots/S06/keyframes/S06_03_C1110_F1571_v02.png>) | 1110 | 1571 | [原词](<shots/S06/prompts/S06_03_C1110_F1571_v02.txt>) | F1571 → 旧稿 S06-03-v01 → 定位图 |
| [S06-04 v02](<shots/S06/keyframes/S06_04_C1138_F1599_v02.png>) | 1138 | 1599 | [原词](<shots/S06/prompts/S06_04_C1138_F1599_v02.txt>) | F1599 → 同镜时序 → 旧稿 S06-03-v01 → 衣装 |
| [S06-05 v01](<shots/S06/keyframes/S06_05_C1175_F1636_v01.png>) | 1175 | 1636 | [原词](<shots/S06/prompts/S06_05_C1175_F1636_v01.txt>) | F1636 → 同镜时序 → S06-04-v02 → 衣装 |
| [S07-01 v02](<shots/S07/keyframes/S07_01_C1176_F1637_v02.png>) | 1176 | 1637 | [原词](<shots/S07/prompts/S07_01_C1176_F1637_v02.txt>) | F1637 → 同镜时序 → 旧稿 S07-01-v01 → S07-02-v01 |
| [S07-02 v01](<shots/S07/keyframes/S07_02_C1203_F1664_v01.png>) | 1203 | 1664 | [原词](<shots/S07/prompts/S07_02_C1203_F1664_v01.txt>) | F1664 → 同镜时序 → Duo01-B → 衣装 → 旧稿 S07-01-v01 |
| [S07-03 v01](<shots/S07/keyframes/S07_03_C1227_F1688_v01.png>) | 1227 | 1688 | [原词](<shots/S07/prompts/S07_03_C1227_F1688_v01.txt>) | F1688 → 同镜时序 → 旧稿 S07-01-v01 → 衣装 → Duo01-B |
| [S08-01 v01](<shots/S08/keyframes/S08_01_C1228_F1689_v01.png>) | 1228 | 1689 | [原词](<shots/S08/prompts/S08_01_C1228_F1689_v01.txt>) | F1689 → 同镜时序 → S08-02-v01 → 衣装 |
| [S08-02 v01](<shots/S08/keyframes/S08_02_C1290_F1751_v01.png>) | 1290 | 1751 | [原词](<shots/S08/prompts/S08_02_C1290_F1751_v01.txt>) | F1751 → 同镜时序 → Duo01-B → 衣装 → 慈 G |
| [S08-03 v01](<shots/S08/keyframes/S08_03_C1351_F1812_v01.png>) | 1351 | 1812 | [原词](<shots/S08/prompts/S08_03_C1351_F1812_v01.txt>) | F1812 → 同镜时序 → S08-02-v01 → 衣装 → Duo01-B |
| [S08-04 v02](<shots/S08/keyframes/S08_04_C1401_F1862_v02.png>) | 1401 | 1862 | [原词](<shots/S08/prompts/S08_04_C1401_F1862_v02.txt>) | F1862 → 同镜时序 → S08-03-v01 → 衣装 |
| [S09-01 v01](<shots/S09/keyframes/S09_01_C1402_F1863_v01.png>) | 1402 | 1863 | [原词](<shots/S09/prompts/S09_01_C1402_F1863_v01.txt>) | F1863 → 同镜时序 → S08-02-v01 → 衣装 |
| [S09-02 v02](<shots/S09/keyframes/S09_02_C1439_F1900_v02.png>) | 1439 | 1900 | [原词](<shots/S09/prompts/S09_02_C1439_F1900_v02.txt>) | F1900 → 同镜时序 → 旧稿 S09-02-v01 |
| [S09-03 v03](<shots/S09/keyframes/S09_03_C1489_F1950_v03.png>) | 1489 | 1950 | [原词](<shots/S09/prompts/S09_03_C1489_F1950_v03.txt>) | F1950 → 同镜时序 → 旧稿 S09-03-v02 |
| [S09-04 v02](<shots/S09/keyframes/S09_04_C1539_F2000_v02.png>) | 1539 | 2000 | [原词](<shots/S09/prompts/S09_04_C1539_F2000_v02.txt>) | F2000 → 同镜时序 → 旧稿 S09-04-v01 |
| [S10-01 v01](<shots/S10/keyframes/S10_01_C1540_F2001_v01.png>) | 1540 | 2001 | [原词](<shots/S10/prompts/S10_01_C1540_F2001_v01.txt>) | F2001 → 同镜时序 → Duo01-B → 衣装 |
| [S10-02 v01](<shots/S10/keyframes/S10_02_C1553_F2014_v01.png>) | 1553 | 2014 | [原词](<shots/S10/prompts/S10_02_C1553_F2014_v01.txt>) | F2014 → 同镜时序 → S10-01-v01 → 衣装 |
| [S10-03 v02](<shots/S10/keyframes/S10_03_C1575_F2036_v02.png>) | 1575 | 2036 | [原词](<shots/S10/prompts/S10_03_C1575_F2036_v02.txt>) | F2036 → 旧稿 S10-03-v01 → S10-02-v01 |
| [S10-04 v02](<shots/S10/keyframes/S10_04_C1589_F2050_v02.png>) | 1589 | 2050 | [原词](<shots/S10/prompts/S10_04_C1589_F2050_v02.txt>) | F2050 → 旧稿 S10-04-v01 → S10-03-v02 |

## 双人试画 · 不在半曲 C01 时间线上

[Duo01 原画记录](<shots/Duo01/shot.json>)。2026-12-28 项目负责人认可这组三张并同意试拍。B 先画，A 和 C 取其造型与线色，C 采用重画版。只记 F，不将三张计入前 53 秒。

| 原画 | C | F | 提示词 | 参考顺序（从图 1 开始） |
| --- | ---: | ---: | --- | --- |
| [A 展臂](<shots/Duo01/keyframes/ID103_A_3164.png>) | — | 3164 | [原词](<shots/Duo01/prompts/ID103_A_3164.txt>) | F3164 → 同镜九帧 → Duo01-B → 慈 G → 衣装 |
| [B 眼旁敬礼](<shots/Duo01/keyframes/ID103_B_3180.png>) | — | 3180 | [原词](<shots/Duo01/prompts/ID103_B_3180.txt>) | F3180 → 同镜九帧 → 脸部 → 慈 G → 衣装 |
| [C 靠近 · 翻掌](<shots/Duo01/keyframes/ID103_C_3233.png>) | — | 3233 | [原词](<shots/Duo01/prompts/ID103_C_3233.txt>) | F3233 → 同镜九帧 → 脸部 → Duo01-B → 衣装 |

## 如何复核

- `shot.json` 中的文件相对本镜目录，`reference_order` 按当时输入顺序指向本曲 `references.json`。`project` 的文件相对本曲目录，`hasu_art_library` 的文件相对所锁美术库根目录。人设不在各镜重复存放。
- `local-only` 只登记逻辑 ID、用途和 SHA-256。实录、时序板、定位图、未入选的历史底稿都不在仓内。表中「旧稿」说明本次修订实际依赖的旧版本，不可用同编号定稿冒充。即使原词齐全，也不表示可仅凭此仓重跑。
- 原词来自与交付 PNG 的 SHA-256 相符的实际生图请求，不是模板回填。保留中、日、英文和分段；文本文件末尾增加一个换行。回执为 `gpt-image-2` / `gpt-image-2-codex`，申请 1792×1008，实际像素见各镜记录，未重采样。
- 在作品仓根目录执行下列命令，按需下载已审静帧。实录、音频、模型、试片和工作日志均不随仓提供。

```bash
git lfs pull --include='episodes/Identity103/shots/S*/keyframes/*.png'
git lfs pull --include='episodes/Identity103/shots/Duo01/keyframes/*.png'
```
