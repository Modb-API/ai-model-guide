[返回模型指南](../README.md)

# Nano Banana 2 与 Gemini Flash Image：别名怎么迁移？

模型名和接口路径是两个变量。目录中别名指向的原生路径，不一定等于兼容客户端的 model 参数。

## 准备样本

先从可用列表复制完整 ID，选择双方都支持的图片生成接口，用“一枚三角形蓝色徽章，白底”测试。

## 执行对照

只替换 model，记录 HTTP 状态、响应格式和返回尺寸。改测原生协议时另建一组，路径与请求体一同更换。

## 判读结果

如果一个返回 URL、另一个返回编码内容，先把两者转成图片再比较。成功一次不能证明别名长期等价。

[nano-banana-2](../models/nano-banana-2.md) · [gemini-3.1-flash-image](../models/gemini-3.1-flash-image.md)

## 配套工具

- [Nano Banana API · 构图实验室](https://modb-api.github.io/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [Grok Imagine · 图片与视频 API](https://modb-api.github.io/grok-imagine-api/)：比较 Grok Imagine 图片、视频及 Lite 的输出规格，生成请求并用任务 ID 查询进度和下载结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=banana-alias&utm_term=tutorial)
