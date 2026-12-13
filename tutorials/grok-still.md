[返回模型指南](../README.md)

# Grok Imagine 两种图片路由如何测试主体一致性？

相似的产品图不代表主体细节正确。先把描述拆成可以逐项核对的约束。

## 准备样本

提示词指定“一只红色搪瓷杯，杯把朝右，杯身两条横纹，白色台面”，不加风格词。

## 执行对照

两条路由各生成一组，只对第二组增加“傍晚逆光”。逐张检查杯数、杯把、横纹与材质，记录缺项。

## 判读结果

如果主要错误是左右方向，优先尝试参考图工作流；若仅光照失败，保留原路线，改用更明确的灯位描述。

[grok-imagine-image](../models/grok-imagine-image.md) · [grok-imagine-image-2.0](../models/grok-imagine-image-2.0.md)

## 配套工具

- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [Nano Banana API · 构图实验室](https://modb-api.github.io/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。
- [Grok Imagine · 图片与视频 API](https://modb-api.github.io/grok-imagine-api/)：比较 Grok Imagine 图片、视频及 Lite 的输出规格，生成请求并用任务 ID 查询进度和下载结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-still&utm_term=tutorial)
