# AI 模型指南 · AI Model Guide

按任务查找 GPT、Claude、Gemini、DeepSeek、Kimi、Qwen、Grok 等系列的模型 ID、接口路径和试用方法。**141 个模型与服务标识**，快照日期 2026-12-13。

[在 ModbAPI 查看可用模型与价格 ↗](https://modbapi.com/zh/?utm_source=github) · [JSON 数据](data/models.json) · [维护与发布](CONTRIBUTING.md)

## 从一个任务开始

| 想解决的问题 | 从这里开始 | 怎么判断结果 |
| --- | --- | --- |
| 给已有图片换背景 | [Nano Banana 2](models/nano-banana-2.md) / [GPT Image 2](models/gpt-image-2.md) | 比较背景变化和主体边缘，检查未指定区域是否被修改 |
| 用单图做 1080p 短片 | [Grok Imagine 1.5](models/grok-imagine-video-1.5.md) / [Lite](models/grok-imagine-video-1.5-lite.md) | 区分原生与放大，检查纹理闪烁 |
| 让 AI 检查代码改动 | [Codex Auto Review](models/codex-auto-review.md) / [Kimi Code](models/kimi-k2.7-code.md) | 看能否给出可复现的失败用例 |
| 从文章中查证观点 | [Search](models/deepseek-search.md) → [Fetch](models/deepseek-fetch.md) | 按关键词找出处，再回到原文核对引句 |
| 处理录音或文稿 | [ASR 转写](models/deepseek-asr.md) / [TTS 合成](models/deepseek-tts.md) | 对照原稿检查数字、专名和分句 |

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。

[对话与推理](#chat) · [编程与代码审查](#code) · [图文与视频理解](#vision) · [图像生成与编辑](#image) · [视频生成](#video) · [语音合成与转写](#audio) · [搜索与文档识别](#tools)

<a id="chat"></a>

## 对话与推理（68）

先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

| 模型 ID | 试用方向 | 接入 |
| --- | --- | --- |
| [`claude-fable-5`](models/claude-fable-5.md) | 报告改写 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-fable-5-1`](models/claude-fable-5-1.md) | 研究材料转演示稿 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-haiku-4-5`](models/claude-haiku-4-5.md) | 对话分类别名 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-haiku-4-5-20251001`](models/claude-haiku-4-5-20251001.md) | 短回复基准 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-haiku-4.5`](models/claude-haiku-4.5.md) | 小数点命名兼容 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-haiku-5-5`](models/claude-haiku-5-5.md) | 多轮客服对话 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-opus-4-5-20251101`](models/claude-opus-4-5-20251101.md) | 技术方案评估 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-opus-4-6`](models/claude-opus-4-6.md) | 长文档核对 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-opus-4-7`](models/claude-opus-4-7.md) | 架构决策记录 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-opus-5`](models/claude-opus-5.md) | 跨团队项目规划 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`deepseek-v3.2`](models/deepseek-v3.2.md) | 多语言技术说明 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`deepseek-v4-flash`](models/deepseek-v4-flash.md) | 客服工单分流 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`deepseek-v4-flash-0731`](models/deepseek-v4-flash-0731.md) | 检索结果摘要 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`deepseek-v4-pro`](models/deepseek-v4-pro.md) | 多条件规划 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`deepseek-v4-pro-0813`](models/deepseek-v4-pro-0813.md) | 固定版本回归 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`deepseek-v4.1-flash`](models/deepseek-v4.1-flash.md) | 系列别名对照 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`doubao-seed-2-1-pro-260628`](models/doubao-seed-2-1-pro-260628.md) | 带日期的豆包路由 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`Doubao-Seed-2.0-lite`](models/doubao-seed-2.0-lite.md) | 企业消息整理 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`doubao-seed-2.0-mini`](models/doubao-seed-2.0-mini.md) | 实时意图分类 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`Doubao-Seed-2.0-pro`](models/doubao-seed-2.0-pro.md) | 综合业务分析 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`doubao_seed_2_1_pro_260628`](models/doubao_seed_2_1_pro_260628.md) | 下划线路由核对 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.1-flash-lite`](models/gemini-3.1-flash-lite.md) | 内容粗筛 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.5-flash-lite`](models/gemini-3.5-flash-lite.md) | 大批量短问答 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.6-flash`](models/gemini-3.6-flash.md) | 批量摘要与归档 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.8-flash`](models/gemini-3.8-flash.md) | 多模态通用基线 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.8-flash-high`](models/gemini-3.8-flash-high.md) | 高强度推理对照 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.8-flash-low`](models/gemini-3.8-flash-low.md) | 低强度快速分类 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.8-flash-medium`](models/gemini-3.8-flash-medium.md) | 中档推理基线 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.8-flash-tiered`](models/gemini-3.8-flash-tiered.md) | 混合难度请求 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-argon`](models/gemini-4-argon.md) | 项目文档问答 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-carbon`](models/gemini-4-carbon.md) | 编辑与写作 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-hydrogen`](models/gemini-4-hydrogen.md) | 通用工具编排 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-hydrogen-high`](models/gemini-4-hydrogen-high.md) | 复杂依赖判断 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-hydrogen-low`](models/gemini-4-hydrogen-low.md) | 轻量办公处理 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-hydrogen-medium`](models/gemini-4-hydrogen-medium.md) | 中等难度决策 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-hydrogen-sonar`](models/gemini-4-hydrogen-sonar.md) | 联网资料核对 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-hydrogen-tiered-high`](models/gemini-4-hydrogen-tiered-high.md) | 分级长流程推理 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-hydrogen-tiered-xhigh`](models/gemini-4-hydrogen-tiered-xhigh.md) | 分级数学推理 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-hydrogen-xhigh`](models/gemini-4-hydrogen-xhigh.md) | 高难度反例搜索 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-neon`](models/gemini-4-neon.md) | 通用分析与创作 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-neon-low`](models/gemini-4-neon-low.md) | 高频短文整理 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-neon-medium`](models/gemini-4-neon-medium.md) | 数据解释 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-neon-xhigh`](models/gemini-4-neon-xhigh.md) | 深度方案验证 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-flash-lite-latest`](models/gemini-flash-lite-latest.md) | 滚动别名监测 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`glm-5.3`](models/glm-5.3.md) | 控制推理篇幅 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-5.4`](models/gpt-5.4.md) | 数据分析脚本 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-5.4-mini`](models/gpt-5.4-mini.md) | 短文本抽取 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-5.4-openai-compact`](models/gpt-5.4-openai-compact.md) | 标签规范化 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-5.5`](models/gpt-5.5.md) | 产品需求评审 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-5.5-openai-compact`](models/gpt-5.5-openai-compact.md) | 批量内容改写 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-5.6-sol`](models/gpt-5.6-sol.md) | 推理与校验 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-6-sol`](models/gpt-6-sol.md) | 日常工作助理 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-6.1-sol`](models/gpt-6.1-sol.md) | 工具任务编排 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`grok-4.3`](models/grok-4.3.md) | 双语润色 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`grok-4.5`](models/grok-4.5.md) | 观点梳理 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`grok-4.6`](models/grok-4.6.md) | 逻辑冲突排查 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`grok-4.7`](models/grok-4.7.md) | 代理任务拆解 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`Kimi-K2-Thinking`](models/kimi-k2-thinking.md) | 方案论证 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`kimi-k2.6`](models/kimi-k2.6.md) | 需求拆解 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`kimi-k3`](models/kimi-k3.md) | 跨文档研究 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`kimi-k3.1-pro-highspeed`](models/kimi-k3.1-pro-highspeed.md) | 高速长文档问答 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`mimo-v2.6-pro`](models/mimo-v2.6-pro.md) | 科研任务拆解 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`Qwen3.5`](models/qwen3.5.md) | 通用文本基线 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`qwen3.7-max`](models/qwen3.7-max.md) | 复杂问答 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`qwen3.8-flash`](models/qwen3.8-flash.md) | 思考模式对照 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`qwen3.8-max`](models/qwen3.8-max.md) | 办公自动化 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`qwen3.8_flash`](models/qwen3.8_flash.md) | Flash 命名兼容 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`qwen3.8_max`](models/qwen3.8_max.md) | Max 命名兼容 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |

<a id="code"></a>

## 编程与代码审查（20）

补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。

| 模型 ID | 试用方向 | 接入 |
| --- | --- | --- |
| [`claude-opus-4-8`](models/claude-opus-4-8.md) | 多阶段重构 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-opus-5-5`](models/claude-opus-5-5.md) | 大型工程重构 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-sonnet-4-5-20250929`](models/claude-sonnet-4-5-20250929.md) | 文档与代码同步 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-sonnet-4-6`](models/claude-sonnet-4-6.md) | 前端组件改造 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`claude-sonnet-5`](models/claude-sonnet-5.md) | 业务流程实现 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`codex-auto-review`](models/codex-auto-review.md) | 变更审查 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`doubao-seed-2.0-code`](models/doubao-seed-2.0-code.md) | 企业代码维护 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-4-neon-high`](models/gemini-4-neon-high.md) | 复杂代码分析 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`GLM-5.0`](models/glm-5.0.md) | 跨模块开发 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`glm-5.2`](models/glm-5.2.md) | 大型项目迁移 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-5.3-codex-spark`](models/gpt-5.3-codex-spark.md) | 编辑器短迭代 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-6-astra`](models/gpt-6-astra.md) | 多步骤项目交付 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-6.2-astra`](models/gpt-6.2-astra.md) | 端到端功能修改 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-6.3-astra`](models/gpt-6.3-astra.md) | 代码与视觉验收 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`grok-build`](models/grok-build.md) | 项目开发助手 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`grok-build-0.1`](models/grok-build-0.1.md) | 构建错误定位 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`kimi-k2.7-code`](models/kimi-k2.7-code.md) | 代码库导读 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`kimi-k2.7-code-highspeed`](models/kimi-k2.7-code-highspeed.md) | 编程响应对照 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`minimax-m3`](models/minimax-m3.md) | 大型代码库理解 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`minimax-m4`](models/minimax-m4.md) | 长流程交互开发 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |

<a id="vision"></a>

## 图文与视频理解（16）

输入图片或视频，目标是得到文字答案。用一份人工标注的材料，检查细节、时间点与引用位置；需要输出新图片时请查看图像生成。

| 模型 ID | 试用方向 | 接入 |
| --- | --- | --- |
| [`deepseek-flash`](models/deepseek-flash.md) | 通用对话别名 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`deepseek-v4.1-flash-1017`](models/deepseek-v4.1-flash-1017.md) | 图文版本回归 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-2.5-flash`](models/gemini-2.5-flash.md) | 图片说明生成 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-2.5-pro`](models/gemini-2.5-pro.md) | 图文推导 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3-flash`](models/gemini-3-flash.md) | 多模态对话 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3-flash-preview`](models/gemini-3-flash-preview.md) | 多媒体预览验证 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3-pro-preview`](models/gemini-3-pro-preview.md) | 复杂材料预览 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.1-pro-preview`](models/gemini-3.1-pro-preview.md) | 多模态研究预览 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.5-flash`](models/gemini-3.5-flash.md) | 课程视频摘要 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.7-flash`](models/gemini-3.7-flash.md) | 操作演示转文档 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`glm-5.3-flash`](models/glm-5.3-flash.md) | 多模态文件整理 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`glm-5v-turbo`](models/glm-5v-turbo.md) | 界面截图分析 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`GLM4.6V`](models/glm4.6v.md) | 图表问答 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-6.2-sol`](models/gpt-6.2-sol.md) | 图文办公流程 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`kimi-k3.1-pro`](models/kimi-k3.1-pro.md) | 图文研究与代码 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`qwen3.5-plus`](models/qwen3.5-plus.md) | 视觉表单理解 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |

<a id="image"></a>

## 图像生成与编辑（22）

文生图看构图和文字，参考图编辑还要检查没被要求修改的区域。先确定画幅和参考图数量，再用同一张原图比较。

| 模型 ID | 试用方向 | 接入 |
| --- | --- | --- |
| [`gemini-2.5-flash-image`](models/gemini-2.5-flash-image.md) | 局部改色 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-2.5-flash-image-preview`](models/gemini-2.5-flash-image-preview.md) | 预览版编辑对照 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3-pro-image`](models/gemini-3-pro-image.md) | 视觉版式设计 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3-pro-image-preview`](models/gemini-3-pro-image-preview.md) | 海报打样 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.1-flash-image`](models/gemini-3.1-flash-image.md) | 系列插画 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.1-flash-image-preview`](models/gemini-3.1-flash-image-preview.md) | 连续编辑测试 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-nano-banana-2.1`](models/gemini-nano-banana-2.1.md) | 多轮参考图编辑 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-image-2`](models/gpt-image-2.md) | 商品主图换景 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-image-2.5`](models/gpt-image-2.5.md) | 参考图复用 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-image-2.5-flare`](models/gpt-image-2.5-flare.md) | 广告构图探索 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-image-2.5-sunburst`](models/gpt-image-2.5-sunburst.md) | 精细材质表现 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gpt-image-2.6`](models/gpt-image-2.6.md) | 图像编辑别名 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`grok-imagine-image`](models/grok-imagine-image.md) | 参考图换背景 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`grok-imagine-image-2.0`](models/grok-imagine-image-2.0.md) | 多图合成 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`grok-imagine-image-quality`](models/grok-imagine-image-quality.md) | 旧版图像标识迁移 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`nano-banana-2`](models/nano-banana-2.md) | Nano Banana 2 别名 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`nano-banana-2.1`](models/nano-banana-2.1.md) | Nano Banana 2.1 别名 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`nano-banana-pro`](models/nano-banana-pro.md) | Nano Banana Pro 别名 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`doubao-seedream-4.0`](models/doubao-seedream-4.0.md) | 场景概念图 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`doubao-seedream-4.5`](models/doubao-seedream-4.5.md) | 人物造型延续 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`doubao-seedream-5-0-pro`](models/doubao-seedream-5-0-pro.md) | 商业视觉设计 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`doubao-seedream-5.0-lite`](models/doubao-seedream-5.0-lite.md) | 电商图批量草稿 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |

<a id="video"></a>

## 视频生成（8）

先用短片验证主体与运动轨迹，再决定是否延长。比较时保持时长、分辨率和素材一致，并区分原生输出与放大输出。

| 模型 ID | 试用方向 | 接入 |
| --- | --- | --- |
| [`grok-imagine-video`](models/grok-imagine-video.md) | 视频编辑与续写 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`grok-imagine-video-1.5`](models/grok-imagine-video-1.5.md) | 高清图生视频 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`grok-imagine-video-1.5-lite`](models/grok-imagine-video-1.5-lite.md) | 单图视频预演 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`doubao-seedance-2-5-260628`](models/doubao-seedance-2-5-260628.md) | 长镜头版本测试 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`seedance2.0`](models/seedance2.0.md) | 音画同步短片 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`seedance2.0fast`](models/seedance2.0fast.md) | 动作预演 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`seedance2.0mini`](models/seedance2.0mini.md) | 批量分镜草稿 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`seedance2.5`](models/seedance2.5.md) | 长镜头叙事 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |

<a id="audio"></a>

## 语音合成与转写（4）

需要把文稿读出来选 TTS，需要把录音变成文字选 ASR。用含数字、专有名词和自然停顿的样本，分别检查读音或转写错误。

| 模型 ID | 试用方向 | 接入 |
| --- | --- | --- |
| [`deepseek-asr`](models/deepseek-asr.md) | 录音转文字 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`deepseek-tts`](models/deepseek-tts.md) | 多语种语音合成 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`gemini-3.1-flash-tts-preview`](models/gemini-3.1-flash-tts-preview.md) | 旁白合成 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`qwen3-tts-flash`](models/qwen3-tts-flash.md) | 多语言播报 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |

<a id="tools"></a>

## 搜索与文档识别（3）

只有关键词时用 Search 找候选网页，有确切网址时用 Fetch 读取正文，扫描件或图片则用 OCR。保留原始链接或页码，方便回查。

| 模型 ID | 试用方向 | 接入 |
| --- | --- | --- |
| [`deepseek-fetch`](models/deepseek-fetch.md) | 网页正文提取 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`deepseek-ocr`](models/deepseek-ocr.md) | 版面文字识别 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
| [`deepseek-search`](models/deepseek-search.md) | 网页检索 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github) |
