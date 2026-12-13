[返回模型指南](../README.md)

# 同一商品做三张场景图，怎样保住外观特征？

一组场景图可以改变背景，但不能凭空多出拉链。先做商品特征卡，再分场景验收。

## 练习材料

```text
帆布包：短提带两条、正面圆袋一个、右下角绿标。场景分别为木凳、书桌、石阶。
```

## 准备样本

用自有白底样图作为统一参照，固定朝向。把特征卡放在提示开头，每次只替换场景词。

## 执行对照

按相同包身高度并排三张图，给每个特征记“符合、错误、遮挡”。把遮挡和生成错误分别统计。

## 判读结果

三张图共有九个检查位。若一处被书挡住，先改道具位置；若绿标跑到左侧，检查是否发生整体镜像。

[nano-banana-pro](../models/nano-banana-pro.md) · [grok-imagine-image-2.0](../models/grok-imagine-image-2.0.md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-series&utm_term=tutorial)
