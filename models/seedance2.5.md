[模型指南](../README.md) / [视频生成](../README.md#video)

# seedance2.5：长镜头叙事

Seedance 2.5 的目录时长上限为 30 秒，适合尝试较长的连续运动或多段动作。

[在 ModbAPI 核对 seedance2.5 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=seedance2.5&utm_term=markdown) · [查看当前模型详情](https://modbapi.com/zh/pricing/seedance2-5?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=seedance2.5&utm_term=markdown)

## 怎么试用？

拍摄二十秒的一镜到底街景，镜头先跟随自行车再转向花店，核对转场时是否跳帧。

## API 接入信息

模型 ID：`seedance2.5`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 视频生成 |
| 输入 | 文本、图片、音频、视频 |
| 输出 | 视频 |
| 分辨率 | 480p、720p、1080p |
| 画幅 | 16:9、9:16、1:1、4:3、3:4 |
| 时长 | 4–30 秒 |

接口路径：

- `/api/v3/contents/generations/tasks`

## 如何接入和核算费用？

2026-12-13 公开目录列出：openai、volcengine、openai-video

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
curl -fsS https://api.modbapi.com/v1/videos \
  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-raw '{
  "model": "seedance2.5",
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

[Seedance 2.0 与 2.5：20 秒短片怎么拆？](../tutorials/seedance-length.md) · [视频任务提交后怎样避免重复计费？](../tutorials/video-tasks.md) · [固定机位拍移动物体，怎样识别镜头偷移？](../tutorials/video-motion.md) · [两个镜头怎样用动作接点保持连续？](../tutorials/video-cut.md)

**相关条目**：[seedance2.0](seedance2.0.md) · [seedance2.0fast](seedance2.0fast.md) · [seedance2.0mini](seedance2.0mini.md)


## 配套工具

- [Seedance API · 分镜工作台](https://modb-api.github.io/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
- [视频分镜提示词生成器](https://modb-api.github.io/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://www.volcengine.com/docs/82379/1099320)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
