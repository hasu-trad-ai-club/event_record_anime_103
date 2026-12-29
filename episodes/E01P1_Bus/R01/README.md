# Mado · 审片 R01

[24 镜选条台账](production/selected.json) · [机位表](production/机位表.csv) · [逐镜审片](production/逐镜复核.csv) · [二采推拉测量](production/推拉复核.csv) · [1080p 母版测量](production/master_camera.json)

这一版解决无动机的推拉和动作衔接。23 镜锁住三维相机位置、瞄准点与水平视角。只有 [D18](workflows/D18.ui.json) 沿用首批六镜中选定的 54 帧。机位表里的时间是巴士片内帧号，0 对应母带第 762 帧，末端 1614 不含。

## 怎样复查接戏

- **领口**　[A04](workflows/A04.ui.json) 抬手，[A05](workflows/A05.ui.json) 交代双金线，[A06](workflows/A06.ui.json) 再放手。前镜落幅可作为动作参考，避免特写切回后又从头指一次。
- **起身**　[C14](workflows/C14.ui.json) 先给头顶余量。[E21](workflows/E21.ui.json) 落座场景中，预演头顶从越界 13.3% 调成留出 7.5% 画高，再给同机位全身参考。角色站直时还能看见眼神。
- **挽留和空座**　[C15](workflows/C15.ui.json) 短反应，[C16](workflows/C16.ui.json) 两张脸靠近，[D17](workflows/D17.ui.json) 俯视摊手。两张图分别给本镜构图和上镜表演，同一段手腕运动跨镜延续。
- **收尾**　[E22](workflows/E22.ui.json) 让两人先后坐下，眼线归平。继续关注称呼前的停顿、手指接触和低头时的口型。

R01 无字母版中，23 个固定机位都找到持续跟踪的参照点。21 镜能跟踪两件相距较远的固体，首尾四帧的间距变化最大约 0.10%。领口与按钮特写缺少合格长基线。此处是母版的首尾间距变化。R02 报告中的全镜尺度峰值是另一项测量，不能直接相减。

## 怎么用这批文件

从[逐镜索引](../shots.md)打开 UI 图。执行参数和原条 SHA-256 见选条台账，完整的 68 份输入文件名与 SHA-256 在[输入表](production/selected_inputs.json)。每镜跳过 trim，保留 end − first 帧。两张全局图、同长线稿和原声音频的次序由 API 指定。

这次交接把原画布的命名控件副本与执行图同步，清掉母模板遗留的文件名、提示词及种子等旧值。原执行图未改。[画布登记](production/canvases.json) 同时保留初次画布和交接画布散列。24 张交接画布均在本地 CPU 前端重新打开并回读为执行图，没有排入生成任务。[重载核对](production/import_check.json) · [声画与资源抽测](production/checks.json)

R01 的车窗仍有倒向，暗暖逆光接近傍晚，花帆遇到挽留时张口过大。下一版把这些问题放回[晨间道路、表演参考与统一光照](../R02/README.md)处理。
