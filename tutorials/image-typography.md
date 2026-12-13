[返回模型指南](../README.md)

# GPT Image 2.6 Flare 与 Sunburst：海报小字测试

海报排版要分别评估文字准确性和可裁切空间。仅看缩略图容易漏掉字形错误。

## 准备样本

要求生成白色竖版门票，顶端仅写“LOOP 08”，底部两成留空。每条路线使用相同画幅和张数。

## 执行对照

把图片按相同比例缩到手机宽度，再放大检查字母 O 与数字 0。将票号逐字符转录，不接受近似拼写。

## 判读结果

统计完全正确且留白达标的图片。若文字经常出错，改让模型只生成底图，用排版软件覆盖可编辑文字。

[gpt-image-2.6-flare](../models/gpt-image-2.6-flare.md) · [gpt-image-2.6-sunburst](../models/gpt-image-2.6-sunburst.md)

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-typography&utm_term=tutorial)
