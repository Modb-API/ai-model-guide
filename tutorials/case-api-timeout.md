[自测题库](practice.md) / 流式响应与调用排错

# 客户端超时会取消任务吗

## 题目

```text
客户端等了 10 秒后超时，服务端没有返回终态。能断定任务失败且未产生费用吗？
```

## 参考答案

```text
结果未知
```

**常见误答**

```text
一定未执行
```

本地停止等待不能证明远端停止执行。用已有请求编号核对任务记录，避免重复提交产生第二份工作。

## 如何复测

用模拟日志逐行回放，分别记录接收字节、完成的事件和业务结果。先找第一个不符合题设约定的位置，再给出修正建议，不需要调用真实接口。

[下一题：退避重试的总次数](case-api-retry.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-api-timeout&utm_term=case-md)

## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
