[返回模型指南](../README.md)

# 分组汇总漏掉最后一组，怎样写最小回归测试？

按键变化才写出累计值，会让文件末尾的一组消失。用单行输入把问题缩到最小。

## 练习材料

```text
已按品类排序：茶 2、茶 3、米 4。
旧逻辑：遇到新键就输出上一组。
```

## 准备样本

先让模型模拟每行结束时的当前组、累计量和已输出组。再只留“米 4”，观察是否有任何键切换。

## 执行对照

循环结束后仅在存在当前组时写出余量。把空文件、单行文件和原始三行都加入测试。

## 判读结果

空文件没有输出，单行得到米 4，完整输入为茶 5、米 4。若茶被拆成两条，检查上游排序约定是否满足。

[gpt-6-astra](../models/gpt-6-astra.md) · [minimax-m3](../models/minimax-m3.md)

## 配套工具

- [AI 编程助手 · 配置指南](https://modb-api.github.io/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [AI 模型回答盲测台 · Blind Pair Review](https://modb-api.github.io/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [提示词批量生成器 · Prompt Matrix](https://modb-api.github.io/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=code-group&utm_term=tutorial)
