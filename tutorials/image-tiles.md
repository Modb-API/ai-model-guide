[返回模型指南](../README.md)

# 无缝纹样怎样用四宫格检查接缝？

单张图边缘看起来干净，平铺后仍可能出现断线。用偏移预览把接缝移到画面中间。

## 练习材料

```text
正方形重复纹样，米色底与连续藤蔓，无外框、无文字，四边可衔接。
```

## 准备样本

将素材规范为 512×512 像素，原样复制成两行两列，不做镜像。查看中央十字交界处的枝叶。

## 执行对照

再对单块做水平与垂直各 256 像素的循环偏移，放大新中心，检查枝条端点和底色跳变。

## 判读结果

横竖两条缝都应连续。若只有一条通过，修复偏移后的断口再反向偏移，重新平铺，检查四角交点。

[gemini-nano-banana-2.1](../models/gemini-nano-banana-2.1.md) · [gpt-image-2.6](../models/gpt-image-2.6.md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=image-tiles&utm_term=tutorial)
