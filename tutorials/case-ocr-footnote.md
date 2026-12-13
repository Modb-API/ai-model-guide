[自测题库](practice.md) / 表格 OCR 与图表判读

# 脚注是否改变销售额口径

## 题目

```text
表中“销售额 80*”，脚注“* 不含退款 5，净额需另扣”。净额是多少？
```

## 参考答案

```text
75
```

**常见误答**

```text
80
```

星号将该单元格连接到脚注。先记录原口径，再按脚注只扣除一次退款。

## 如何复测

先把题面中的表格或图例排成一张小图，遮住答案后上传给支持图片输入的模型。要求它先转录表头、单位和原值，再计算；文本题面也可单独验证推理。

[下一题：小数点与千分位如何辨认](case-ocr-locale.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-ocr-footnote&utm_term=case-md)

## 配套工具

- [Gemini 多模态示例](https://modb-api.github.io/gemini-api-examples/)：在本地组合文字与图片，生成 generateContent 请求并查看响应文本路径。
- [AI 模型能力对照表](https://modb-api.github.io/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
