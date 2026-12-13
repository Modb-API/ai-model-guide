[模型指南](../README.md) / [视频生成](../README.md#video)

# grok-imagine-video：视频编辑与续写

Grok Imagine Video 的目录配置上限为 720p，并列出参考图、编辑与视频续写用途。

[在 ModbAPI 核对 grok-imagine-video 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-imagine-video&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/grok-imagine-video?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-imagine-video&utm_term=markdown)

## 怎么试用？

续写镜头中小船靠岸的动作，逐帧检查接缝处船速、水波方向与光照变化。

## API 接入信息

模型 ID：`grok-imagine-video`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 视频生成 |
| 输入 | 文本、图片、视频 |
| 输出 | 视频 |
| 分辨率 | 480p、720p |
| 画幅 | 16:9、9:16、1:1、4:3、3:4、3:2、2:3、21:9、5:2 |
| 时长 | 1–15 秒 |
| 附件上限 | 7 个 |

接口路径：

- `/v1/videos`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai-video、openai

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/videos \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "grok-imagine-video",
  "prompt": "固定机位，一只蓝色纸船缓慢向右漂过桥洞，水面泛起涟漪。",
  "duration": 5,
  "metadata": {
    "ratio": "16:9",
    "resolution": "720p"
  }
}'
```

保存任务 id，使用 GET /v1/videos/{id} 查询进度。提交成功不代表渲染完成。

没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。 [预算与实测方法](../BENCHMARK.md)

**验收建议**：先用短片验证主体与运动轨迹，再决定是否延长。比较时保持时长、分辨率和素材一致，并区分原生输出与放大输出。

[视频任务提交后怎样避免重复计费？](../tutorials/video-tasks.md) · [固定机位拍移动物体，怎样识别镜头偷移？](../tutorials/video-motion.md)

**相关条目**：[grok-imagine-video-1.5](grok-imagine-video-1.5.md) · [grok-imagine-video-1.5-lite](grok-imagine-video-1.5-lite.md) · [seedance2.0](seedance2.0.md)


## 配套工具

- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
- [Grok Imagine · 图片与视频 API](https://modb-api.github.io/grok-imagine-api/)：比较 Grok Imagine 图片、视频及 Lite 的输出规格，生成请求并用任务 ID 查询进度和下载结果。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://docs.grok.com/developers/models/grok-imagine-video)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
