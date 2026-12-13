[返回模型指南](../README.md)

# 滑动窗口最后一组数据为什么丢了？

用很短的输入检查循环上界，尤其是输入长度与窗口宽度完全相等的情况。

## 练习材料

```text
def windows(xs, k):
    return [xs[i:i+k] for i in range(len(xs)-k)]
```

## 准备样本

规定宽度为正整数，不足一窗返回空。手写长度为 2、3、4 且宽度为 3 的三个期望结果。

## 执行对照

让模型在纸上列出最后一个合法起点，再把循环上界改成 len(xs)-k+1。加一组 k 为 0 的参数校验。

## 判读结果

输入 abcd 时得到 abc 和 bcd；abc 仍有一窗，ab 无窗。零宽度应明确报错，不能产出空片段序列。

[grok-4.7-build-fast](../models/grok-4.7-build-fast.md) · [kimi-k2.7-code](../models/kimi-k2.7-code.md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-window&utm_term=tutorial)
