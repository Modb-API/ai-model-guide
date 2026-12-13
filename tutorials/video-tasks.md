[返回模型指南](../README.md)

# 视频任务提交后怎样避免重复计费？

生成任务可能在客户端断线后继续执行。网络超时不能用来判断服务端没有接收请求。

## 准备样本

提交前保存本地镜头编号、请求时间和参数摘要。收到任务 id 后立即关联到镜头编号。

## 执行对照

对兼容视频接口用 GET /v1/videos/{id} 查状态。等待时逐步拉长查询间隔，成功后再取内容。

## 判读结果

遇到断线先查任务记录；没有 id 时先对账。不要把查询失败视为创建失败，只有确认需要新任务时才重新提交。

[seedance2.5](../models/seedance2.5.md) · [grok-imagine-video](../models/grok-imagine-video.md)

[在 ModbAPI 核对可用性与价格](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=video-tasks&utm_term=tutorial)
