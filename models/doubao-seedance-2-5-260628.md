[模型指南](../README.md) / [视频生成](../README.md#video)

# doubao-seedance-2-5-260628：长镜头版本测试

豆包 Seedance 2.5 的日期标识列出最长 30 秒的时长选项。它与短名称的接口记录不同，接入前要确认路由。

[在 ModbAPI 核对 doubao-seedance-2-5-260628 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seedance-2-5-260628&utm_term=markdown) · 历史记录

## 怎么试用？

设计从花店门口缓慢推进至桌面花束的镜头，检查长片段中花束颜色和运动方向是否连续。

## API 接入信息

模型 ID：`doubao-seedance-2-5-260628`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 视频生成 |
| 输入 | 视频 |
| 输出 | 视频 |
| 分辨率 | 480p、720p、1080p |
| 画幅 | 16:9、9:16、1:1、4:3、3:4 |
| 时长 | 4–30 秒 |

接口路径：

快照未注明路径，请先确认接入协议。

## 如何接入和核算费用？

2026-12-13 公开目录未列出该 ID。仅作历史参考，请先选择可用替代项。

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/models \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"
```

只检查当前令牌能看到的模型列表。查找完整 ID：doubao-seedance-2-5-260628。列表查询不能验证具体任务，确认专用接口后再提交。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用短片验证主体与运动轨迹，再决定是否延长。比较时保持时长、分辨率和素材一致，并区分原生输出与放大输出。



**相关条目**：[seedance2.5](seedance2.5.md) · [seedance2.0](seedance2.0.md) · [seedance2.0fast](seedance2.0fast.md)


## 配套工具

- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
- [Grok Imagine · 图片与视频 API](https://modb-api.github.io/grok-imagine-api/)：比较 Grok Imagine 图片、视频及 Lite 的输出规格，生成请求并用任务 ID 查询进度和下载结果。
- [SRT 字幕校时器 · Subtitle Timing Editor](https://modb-api.github.io/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。

[目录数据](../data/models.json) · 2026-12-13

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
