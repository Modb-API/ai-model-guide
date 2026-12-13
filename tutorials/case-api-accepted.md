[自测题库](practice.md) / 流式响应与调用排错

# 异步受理和最终成功

## 题目

```text
创建任务返回 accepted 和任务号，下一次查询为 running。现在应展示下载链接吗？
```

## 参考答案

```text
等待完成并检查产物
```

**常见误答**

```text
立即展示
```

受理只说明任务已创建。按任务号查询到成功终态并确认产物地址存在后，才可提供下载。

## 如何复测

用模拟日志逐行回放，分别记录接收字节、完成的事件和业务结果。先找第一个不符合题设约定的位置，再给出修正建议，不需要调用真实接口。

[下一题：客户端超时会取消任务吗](case-api-timeout.md) · [在 ModbAPI 选择模型](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=case-api-accepted&utm_term=case-md)

## 配套工具

- [SSE 流式响应解析器 · LLM Stream Viewer](https://modb-api.github.io/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [AI API 错误排查手册](https://modb-api.github.io/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
