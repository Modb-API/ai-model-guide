[返回模型指南](../README.md)

# 一条评论里有褒有贬，怎样按方面打标签？

用同一句话检查分类器能否把情绪绑定到具体对象，避免整条好评掩盖包装问题。

## 练习材料

```text
“杯子不漏，纸盒却压扁了。客服说会补寄，还没收到。”
```

## 准备样本

设四列：方面、极性、原文、处理进度。先把包装和杯身分开标，约定未完成的承诺不能计为解决。

## 执行对照

让模型逐段摘录后再归类。把“还没收到”替换为“昨天收到新盒”，要求只更新受影响的字段。

## 判读结果

首轮杯身正向、包装负向、补寄待收；次轮进度变为已收。若包装也变好评，要求把首次体验和售后结果分列。

[gemini-3.6-flash](../models/gemini-3.6-flash.md) · [glm-5.4](../models/glm-5.4.md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=review-aspects&utm_term=tutorial)
