[返回模型指南](../README.md)

# Nano Banana 2 和 Pro：商品图怎样比光线？

顶光会改变瓶盖反光，构图变化也会影响判断。先在同一光线下比较模型，再单独调整光线。

## 准备样本

统一描述为“单只磨砂香水瓶，金色瓶盖，青色背景，右侧留白三分之一”。每个模型先生成三张窗边柔光图。

## 执行对照

只把柔光换成棚拍硬光。隐藏文件名，按瓶盖是否完整、留白是否足够、背景是否干净分别打勾。

## 判读结果

按六张图中可直接排版的数量算通过率。若两组都失败，先缩短商品描述，再加光线，避免把提示词问题归因于模型。

[nano-banana-2](../models/nano-banana-2.md) · [nano-banana-pro](../models/nano-banana-pro.md)

## 配套工具

- [Nano Banana API · 构图实验室](https://modb-api.github.io/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [Grok Imagine · 图片与视频 API](https://modb-api.github.io/grok-imagine-api/)：比较 Grok Imagine 图片、视频及 Lite 的输出规格，生成请求并用任务 ID 查询进度和下载结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=banana-light&utm_term=tutorial)
