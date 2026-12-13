[返回模型指南](../README.md)

# DeepSeek OCR 和视觉问答：表格抽取怎么验收？

识别所有字符和回答单个问题是两类任务。表格抽取先看行列关系，再看文本。

## 准备样本

制作一张三行四列的样表，包含前导零编号、空单元格、千分位和小数。保留原 CSV。

## 执行对照

分别要求逐行转录和回答指定行金额。比对列数、空格位置、编号和金额，特别检查是否发生跨行合并。

## 判读结果

批量导入按完全正确的行数评分。只做问答则按目标字段评分，不能用一次答对替代整表校验。

[deepseek-ocr](../models/deepseek-ocr.md) · [gemini-3.5-flash](../models/gemini-3.5-flash.md)

## 配套工具

- [Gemini 多模态示例](https://modb-api.github.io/gemini-api-examples/)：在本地组合文字与图片，生成 generateContent 请求并查看响应文本路径。
- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=ocr-table&utm_term=tutorial)
