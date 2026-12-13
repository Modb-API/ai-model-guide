[返回模型指南](../README.md)

# 产品文案本地化：保住占位符和术语

翻译可以调整语序，插值变量一旦改名就会直接露给读者。先约定不可改的片段，再做语言审校。

## 练习材料

```text
Save {count} drafts to {space}.
术语：draft → 草稿；space → 空间
```

## 准备样本

把变量和术语分别列出。要求中文使用自然语序，变量照抄，术语表只约束可见词，不翻译括号里的标识。

## 执行对照

先比较源文与译文所有花括号片段及出现次数，再代入 count=3、space=设计组，读一遍最终页面文案。

## 判读结果

可接受“将 {count} 份草稿保存到 {space} 空间。”若变量改成 {空间}，先用编号代替变量，译后按表恢复再验。

[claude-fable-5-1](../models/claude-fable-5-1.md) · [gemini-4-argon](../models/gemini-4-argon.md)

## 配套工具

- [模型 JSON 输出检查器 · JSON Output Checker](https://modb-api.github.io/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [行业提示词样例库](https://modb-api.github.io/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=terms-localization&utm_term=tutorial)
