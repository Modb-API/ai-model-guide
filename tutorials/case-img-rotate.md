[自测题库](practice.md) / 图片尺寸、裁切与交付

# 旋转图片时标注框怎么变

## 题目

```text
宽 120、高 60 的轴对齐矩形随图旋转 90 度。新包围框的宽高？
```

## 参考答案

```text
60×120
```

**常见误答**

```text
120×60
```

直角旋转交换水平和竖直方向。面积仍为 7200，若保持旧宽高会框到错误区域。

## 如何复测

先标出原图尺寸和交付画幅，再判断是等比缩放、裁切还是补边。把参考答案作为导出检查项，检查主体边缘和目标像素数。

[下一题：横图居中裁成正方形](case-img-square.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-img-rotate&utm_term=case-md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [Nano Banana API · 构图实验室](https://modb-api.github.io/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。
