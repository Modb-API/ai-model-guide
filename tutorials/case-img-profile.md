[自测题库](practice.md) / 图片尺寸、裁切与交付

# 圆形头像的安全区域

## 题目

```text
头像圆心 (100,100)，半径 100，关键点 (180,180) 会保留吗？
```

## 参考答案

```text
不会
```

**常见误答**

```text
会
```

点到圆心距离平方为 80² + 80² = 12800，大于半径平方 10000。位于正方形内仍可能被圆形遮罩裁掉。

## 如何复测

先标出原图尺寸和交付画幅，再判断是等比缩放、裁切还是补边。把参考答案作为导出检查项，检查主体边缘和目标像素数。

[下一题：超长画面分片接缝怎么定位](case-img-tile.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-img-profile&utm_term=case-md)

## 配套工具

- [图片尺寸与比例计算器](https://modb-api.github.io/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [Nano Banana API · 构图实验室](https://modb-api.github.io/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。
