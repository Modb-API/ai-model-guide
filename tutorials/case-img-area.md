[自测题库](practice.md) / 图片尺寸、裁切与交付

# 边长翻倍后像素开销

## 题目

```text
从 512×512 到 1024×1024，总像素是原来的几倍？
```

## 参考答案

```text
4 倍
```

**常见误答**

```text
2 倍
```

宽和高分别翻倍，面积倍率为 2 × 2。压缩文件大小还受内容影响，不能直接套用。

## 如何复测

先标出原图尺寸和交付画幅，再判断是等比缩放、裁切还是补边。把参考答案作为导出检查项，检查主体边缘和目标像素数。

[下一题：商品图四周统一留白](case-img-padding.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-img-area&utm_term=case-md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [Nano Banana API · 构图实验室](https://modb-api.github.io/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。
