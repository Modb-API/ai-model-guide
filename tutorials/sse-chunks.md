[返回模型指南](../README.md)

# SSE 流式输出怎样跨网络分块还原一句话？

一次读取可能只有半条消息，也可能带回两条。用离线回放拆开网络块和事件的边界。

[English](en-sse-chunks.md)

## 练习材料

```text
data: {"text":"山"}

data: {"text":"海"}


```

## 准备样本

将样本末尾保留两个换行，转成 UTF-8 字节，在“山”的首字节后切开。先用一次性读取作为基准。

## 执行对照

用增量解码器保留未完成字符，按空行取出完整事件，对每个 data 内容解析 JSON，再按先后拼接 text。

## 判读结果

应有两次事件回调，合起来是“山海”。出现替换字符先查解码，出现半段 JSON 则检查是否提前清空了缓冲区。

[gpt-6.2-sol](../models/gpt-6.2-sol.md) · [deepseek-v4-pro](../models/deepseek-v4-pro.md)

## 配套工具

- [API 请求组装台](https://kit.modbapi.com/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://kit.modbapi.com/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://kit.modbapi.com/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=sse-chunks&utm_term=tutorial)
