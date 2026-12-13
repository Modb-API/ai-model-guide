[返回模型指南](../README.md)

# 接入两种响应格式：怎样提取多段正文？

只读第一段会漏掉后续文字。用两个简化对象给适配层写一份共用的输出约定。

## 练习材料

```text
A {"text":"春雨"}
B {"parts":[{"text":"春"},{"note":"草稿"},{"text":"雨"}]}
```

## 准备样本

把期望输出固定为一段纯文本。分别为 A 和 B 写读取规则，B 只保留文本项，顺序不能变。

## 执行对照

交给模型生成转换函数和两个断言。再传入只有 note 的对象，要求区分无文本与解析错误。

## 判读结果

两条正常输入都应返回“春雨”，不能混入草稿。若只得“春”，查找取首项的逻辑，改为收集后按顺序连接。

[claude-sonnet-5](../models/claude-sonnet-5.md) · [gpt-6.3-astra](../models/gpt-6.3-astra.md)

## 配套工具

- [API 请求组装台](https://modb-api.github.io/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=response-shapes&utm_term=tutorial)
