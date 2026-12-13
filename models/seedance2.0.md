[模型指南](../README.md) / [视频生成](../README.md#video)

# seedance2.0：音画同步短片

Seedance 2.0 可结合多种参考素材进行短片创作。目录给出的可选时长为 4 至 15 秒。

[在 ModbAPI 核对 seedance2.0 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

制作八秒鼓点短片，每次敲击时切换灯光，检查第三拍后是否出现音画漂移。

## API 接入信息

模型 ID：`seedance2.0`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 视频生成 |
| 输入 | 文本、图片、音频、视频 |
| 输出 | 视频、音频 |
| 分辨率 | 480p、720p、1080p |
| 画幅 | 16:9、9:16、1:1、4:3、3:4 |
| 时长 | 4–15 秒 |

接口路径：

- `/api/v3/contents/generations/tasks`

**相关条目**：[seedance2.0fast](seedance2.0fast.md) · [seedance2.0mini](seedance2.0mini.md) · [seedance2.5](seedance2.5.md)

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://www.volcengine.com/docs/82379/1099320)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
