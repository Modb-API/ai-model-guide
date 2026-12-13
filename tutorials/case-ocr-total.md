[自测题库](practice.md) / 表格 OCR 与图表判读

# 小计行如何避免重复相加

## 题目

```text
表格行依次为 A 12、B 18、小计 30、C 4。明细合计？
```

## 参考答案

```text
34
```

**常见误答**

```text
64
```

小计可用于核对 A+B，不作为第三笔收入。只加 A、B、C 三条明细。

## 如何复测

先把题面中的表格或图例排成一张小图，遮住答案后上传给支持图片输入的模型。要求它先转录表头、单位和原值，再计算；文本题面也可单独验证推理。

[下一题：括号金额的符号识别](case-ocr-negative.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ocr-total&utm_term=case-md)

## 配套工具

- [Gemini 多模态示例](https://modb-api.github.io/gemini-api-examples/)：在本地组合文字与图片，生成 generateContent 请求并查看响应文本路径。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
