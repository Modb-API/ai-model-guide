[模型指南](../README.md) / [视频生成](../README.md#video)

# seedance2.0mini：批量分镜草稿

Seedance 2.0 Mini 面向轻量视频创作，适合用一组短片筛选最终分镜。

[在 ModbAPI 核对 seedance2.0mini 的可用性与价格 ↗](https://modbapi.com/zh/?utm_source=github)

## 怎么试用？

分别生成茶壶的俯拍、侧拍和推近镜头，检查三个片段能否按相同光线方向剪接。

## API 接入信息

模型 ID：`seedance2.0mini`

| 目录字段 | 记录值 |
| --- | --- |
| 任务 | 视频生成 |
| 输入 | 文本、图片、音频、视频 |
| 输出 | 视频 |
| 分辨率 | 480p、720p |
| 时长 | 4–15 秒 |

接口路径：

- `/api/v3/contents/generations/tasks`

**相关条目**：[seedance2.0](seedance2.0.md) · [seedance2.0fast](seedance2.0fast.md) · [seedance2.5](seedance2.5.md)

[目录数据](../data/models.json) · 2026-12-13 · [快照附带的参考资料](https://www.volcengine.com/docs/82379/1099320)

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。
