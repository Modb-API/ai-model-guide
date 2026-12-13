[返回模型指南](../README.md)

# 重构默认参数：保留用户显式填写的零

常见的简写会把零当成没有填写。给代码助手一份明确的输入表，限制修改范围。

[English](en-code-zero.md)

## 练习材料

```text
def delay(opts):
    return opts.get("wait") or 5
```

## 准备样本

约定缺键和 None 使用 5，显式 0 表示立即执行。把空字典、None、0、2 四组输入的期望写进测试。

## 执行对照

先执行原函数找出失败行，再让模型只改返回逻辑：取值为 v，使用 5 if v is None else v。

## 判读结果

四项依次返回 5、5、0、2。若模型只改为 get 的默认值，再测 None；这个输入能区分缺键和已存在的空值。

[kimi-k2.7-code](../models/kimi-k2.7-code.md) · [claude-sonnet-5](../models/claude-sonnet-5.md)

## 配套工具

- [AI 编程助手 · 配置指南](https://kit.modbapi.com/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [提示词批量生成器 · Prompt Matrix](https://kit.modbapi.com/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-zero&utm_term=tutorial)
