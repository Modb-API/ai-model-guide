[自测题库](practice.md) / 代码审查与最小反例

# 二维列表的行为什么一起改变

## 题目

```text
Python 中 a=[[0]*2]*2，执行 a[0][0]=1 后 a[1][0] 是多少？
```

## 参考答案

```text
1
```

**常见误答**

```text
0
```

外层乘法重复引用同一行。改成 [[0]*2 for _ in range(2)]，再验证第二行首项仍为零。

## 如何复测

把题面交给代码模型，要求先预测实际结果，再提出最小修改。保留原始输入，用相同数据运行修改前后的代码，检查是否改变了其他字段。

[下一题：Python 切片的右端点](case-py-slice.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-py-alias&utm_term=case-md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [多语言 API 代码生成器](https://modb-api.github.io/ai-api-code-generator/)：生成 Python、Node.js、Go、PHP 调用代码，支持两种接口和自定义模型 ID。
