[返回模型指南](../README.md)

# Python 浅拷贝为什么会污染下一次请求？

默认请求里有嵌套列表时，外层字典不同仍可能共享消息。用两次调用暴露串话。

## 练习材料

```text
base = {"messages": []}
a = base.copy()
a["messages"].append("早")
b = base.copy()
```

## 准备样本

先检查 b 的消息和 base 的消息，再用 is 比较两个列表。让模型解释为什么字典本身并不相同。

## 执行对照

把创建请求改成每次生成独立列表，若要保留已有内容就复制原列表。重复向 a 追加，再读取 b。

## 判读结果

此例修复后 b 和 base 都应为空。若元素又变成可修改的字典，加一条修改元素内容的测试，决定是否继续复制内层。

[gpt-6.3-astra](../models/gpt-6.3-astra.md) · [glm-5.2](../models/glm-5.2.md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-copy&utm_term=tutorial)
