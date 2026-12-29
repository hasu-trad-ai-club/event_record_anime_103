# 交接与复核

## 三个仓怎么配合

[独立版本锁](dependencies.lock.json) 只覆盖本次巴士归档。原仓 E00 和其他片段使用原有版本锁。锁定的是这次整理工具和参考的提交，不推断为所有历史镜头生成当天的工作区状态。

| 角色 | 文件或提交 | 用途 |
|---|---|---|
| 本目录 | [逐镜索引](shots.md) · [取帧](edits.csv) | 展开的工作流、提示、上游依赖、选条结果和声音时间轴 |
| 工具仓 | [hasu_pipeline · 26f11889](https://github.com/hasu-trad-ai-club/hasu_pipeline/blob/26f1188921be887e603427728cd63c2a2884a1fa/workflows/h3-dialogue.md) | 原生单镜模板、双采定时原画绑定、跨镜检查与测试 |
| 美术库 | [hasu_art_library · 72165330](https://github.com/hasu-trad-ai-club/hasu_art_library/blob/721653306673ad1373966831e036260e707b9e2c/styles/winter_v02/dialogue_r02/README.md) | 确认过的 winter_v02 定稿和独立待审的 12 格对白参考。按原始文件名核验散列 |

同一目录下放好三个仓库，在工具仓根目录用 Python 3.11 或以上版本运行。基础校验无需联网或安装模型。

~~~bash
python -B tools/h3_dialogue.py ../event_record_anime_103/episodes/E01P1_Bus/R02 --history
python -B tools/test_h3_dialogue.py ../event_record_anime_103/episodes/E01P1_Bus/R02 -v
~~~

期望结果为 R02 24 镜、1,614 帧、29 组工作流、97 个去重输入、4 个导演台双镜单元、10 份跨镜参考。初轮 SV3 有 24 镜计划和 6 个执行结果，C14 和 C15 的实际图与计划有差异。R01 有 24 张画布、68 个输入。

## 复现某一镜

1. 先看 [R02 选条](R02/production/selection.json)。本镜的 unit 对应 [UI 画布](R02/workflows) 中的同名 JSON。[实际执行图](R02/production/plans) 后缀为 .api.json。导演台的 .timeline.json 是单独导出的分段数据。
2. 从同名 .refs.json 找出文件名和 SHA-256。必要时按 [跨镜依赖](R02/production/index.json) 找上游 take。键名 director 也用于指明原生上游，单位类型以 jobs 为准。若两张表演图取自同一条原片，保留它们不同的源帧。
3. 使用有权访问的本地输入。分支存放目标文件名和散列，无法仅靠 Git 里的图重新出片。使用已有的仓外工程包时，将解压目录 Asa_R02 下的 input 作为单独的 ComfyUI 输入根。无需在共享实例覆盖同名文件。
4. 编辑原生图优先使用工具仓 h3_keys.py 保留全局图顺序和两采相同的锚点。导演台成对修改时核对第二段引用上段、保护帧与实际报告。D18 是原生图，E21 与 E22 来自同一个 E_Seat 原条。
5. 从前后各一镜开始审片。切点、取帧和母带要一起核，避免拿带余量的引导音频拼成成片。画面已含摄影的镜头不再叠一次光效。

## 仓外工程包与 CPU 重合成

[交付清单](R02/production/delivery.json) 记录 8 个文件的大小和 SHA-256。Asa_R02_Project.zip 是本机归档名，含 2,363 个条目。仓内没有可下载的私有成片或输入。只有取得该包或等价素材后，以下命令才可使用。

在解压后的 Asa_R02 根目录运行。需要 Python 3.11、NumPy、OpenCV、PyAV、psutil、FFmpeg 和 ffprobe。FFmpeg 使用 libx264、libx264rgb、libass，原片字幕使用微软雅黑。缓存建议留出 10 GB 以上。只做校验用第一行，第二行合成 720p 六镜预览，第三行导出两版 1080p 和外挂简体字幕。

~~~bash
python -B -X utf8 work/replay.py verify
python -B -X utf8 work/replay.py preview --start C13 --end D18
python -B -X utf8 work/replay.py render
~~~

仓内 [work](R02/work) 保留本次实际交付的 CPU 合成源码，依赖仓外的二采素材、光照、遮罩、窗景、原声和字幕。源码按原始字节保留，独立运行优先从本地解压包进入。重新摆机位还依赖 SpringRide 的车厢、角色与骨骼资产。[着色器](R02/stage_source) 便于检查投影和光照，单独三份着色器不构成完整的三维工程。

[复算记录](R02/production/checks/replay.json) 覆盖 C13 到 D18。首次以默认 720p 预览与 1080p 交付片比较时尺寸不同。重设为相同 1080p 输出后，解码图像、PCM、字幕、封装文件 SHA-256 均吻合。全段另完成逐帧核对。

## 不让试片影响其他项目

[资源记录](R02/production/checks/resources.json) 汇总了 11 段监测，9,783 个样本。最低空闲显存 7.56 GiB、可用内存 19.20 GiB，属于整机抽样余量。此处的 UI 画布没有原外层监控器。照搬节点不能保证仍有相同余量。使用隔离实例、串行作业，保持其他服务和待处理队列不变。

## 需要继续看的问题

- 开头、道别和自我介绍分开看目光。补表处于待审阶段，人物发饰、瞳色和嘴角仍需人工判断。
- 领口和摊手处看手与衣领的接触。低头转侧脸时看前后帧，不通过自动张口分数替代表演审查。
- 树层的运动和受光由同一路线约束，最终细碎树叶有重绘误差。光流占比不代表同一枝叶跨镜完全连续。
