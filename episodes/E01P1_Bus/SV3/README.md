# 首轮 Singularity V3 · 六镜双采

[24 镜计划](production/sequence.json) 覆盖 1,614 帧和 70 个输入。[实际完成](production/completed.json) 只有 C13–D18 六镜，共 358 帧。其余 18 镜在当时的整段预演里沿用占位。成片片内范围 [858,1216)，母带范围 [1620,1978)。

| 镜号 | 计划图 | 当次实际图 | 观察 |
|---|---|---|---|
| C13 | [计划](production/plans/C13.api.json) | [执行](production/C13_dual.api.json) | 回答和垂眼成立，蓝眼有偏绿倾向 |
| C14 | [计划](production/plans/C14.api.json) | [执行](production/C14_dual.api.json) | 起身有方向，取景未给站姿足够余地 |
| C15 | [计划](production/plans/C15.api.json) | [执行](production/C15_dual.api.json) | 喊停与追问之间有换气，快速张手有拖影。另存[原版同题](production/C15_base.api.json) |
| C16 | [计划](production/plans/C16.api.json) | [执行](production/C16_dual.api.json) | 前探有动势，另一人的反馈偏弱 |
| D17 | [计划](production/plans/D17.api.json) | [执行](production/D17_dual.api.json) | 俯拍被参考图压住，重复前探 |
| D18 | [计划](production/plans/D18.api.json) | [执行](production/D18_dual.api.json) | 眼神、靠近与闭眼笑形成一个动作。后续用作表演参照 |

**C14 和 C15 请区分计划与执行。** 当时先在已有实例完成的两镜使用 8 块注意力和 8 块前馈，条件连线经过节点 70 的 ReservedVRAMSetter。整理后的计划是 14 与 16 块，去掉该节点。其他四镜两份文件的 SHA-256 相同。比较模型用 C15 的原版与实际 V3 一采，同一随机种子 267215443，仅改模型和输出名称。这个单样本不足以推断所有镜头的模型优劣。

## 哪些后处理实际试过

| 方法 | 用法和判断 |
|---|---|
| 原生 3D 潜空间放大 | 1024 × 576 一采再到 1536 × 864 二采，4+2 步。定时原画在第二分辨率重编码。1080p 是摄影输出尺寸 |
| [AnimeCadence](https://github.com/tazmannner/ComfyUI-H3-AnimeCadence) 的 Satsuei | 墨线 0.061，亮部扩散 0.115，阈值 0.845，半径 11，颗粒 0.0048。沿用到 R01。R02 转向空间受光和统一的材质曝光 |
| [RelayHires](https://github.com/tazmannner/ComfyUI-H3-RelayHires) 内的 AnimeSR 与节拍对照 | 从一采分支选出 173 张，仍输出 358 帧。全画面一起停格会冻结窗外，不选入本段。此次只用了轻量组件 |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN/blob/master/docs/anime_video_model.md) 和 [TencentARC AnimeSR](https://github.com/TencentARC/AnimeSR) | 只作为资料对照，未整套实跑。与上行同名组件区分记录 |

[实测工具文件锁](production/resources.lock.json) 记录当时文件的散列。未随仓分发第三方实现和权重。[媒体检查](production/check.json) 覆盖双版本、自动节拍、四路对照、预演插回位置及资源抽样。原片时钟从 67.500 秒进入这场六镜，单独审片时钟从 0 开始。

[回到版本复盘](../retrospective.md) · [R01 固定机位](../R01/README.md)
