[模型指南](../README.md) / [视频生成](../README.md#video)

# seedance2.5：长镜头叙事

Seedance 2.5 的目录时长上限为 30 秒，适合尝试较长的连续运动或多段动作。

[在 ModbAPI 核对 seedance2.5 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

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

**相关条目**：[doubao-seedance-2-5-260628](doubao-seedance-2-5-260628.md) · [seedance2.0](seedance2.0.md) · [seedance2.0fast](seedance2.0fast.md)

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://www.volcengine.com/docs/82379/1099320)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
