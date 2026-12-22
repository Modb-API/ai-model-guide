# AI 模型选型与 API 指南 · AI Model Guide

按任务对比 GPT、Claude、Gemini、DeepSeek、Kimi、通义千问 Qwen、Grok、智谱 GLM、豆包、MiniMax 和小米 MiMo。收录 **155 个模型与服务标识**，更新于 2026-12-23。

用 `Ctrl + F` 或 `⌘ + F` 搜索模型名或任务，例如「代码审查」「图生视频」「语音合成」。点击模型 ID 可查看接口路径、试用题和验收方法。

[在 ModbAPI 查看可用模型与价格 ↗](https://modbapi.com/zh/?utm_source=github) · [在线筛选与对比](https://guide.modbapi.com/) · [JSON 数据](data/models.json) · [维护与发布](CONTRIBUTING.md)

[在线指南](https://guide.modbapi.com/) · [工具箱](https://kit.modbapi.com/) · [模型运行观察](OBSERVATIONS.md) · [English workshops](README.en.md)

[模型自测题库：193 道案例与解析](tutorials/practice.md)

## 从一个任务开始

| 想解决的问题 | 从这里开始 | 怎么判断结果 |
| --- | --- | --- |
| 给已有图片换背景 | [Nano Banana 2](models/nano-banana-2.md) / [GPT Image 2](models/gpt-image-2.md) | 比较背景变化和主体边缘，检查未指定区域是否被修改 |
| 用单图做 1080p 短片 | [Grok Imagine 1.5](models/grok-imagine-video-1.5.md) / [Lite](models/grok-imagine-video-1.5-lite.md) | 区分原生与放大，检查纹理闪烁 |
| 让 AI 检查代码改动 | [Codex Auto Review](models/codex-auto-review.md) / [Kimi Code](models/kimi-k2.7-code.md) | 看能否给出可复现的失败用例 |
| 从文章中查证观点 | [Search](models/deepseek-search.md) → [Fetch](models/deepseek-fetch.md) | 按关键词找出处，再回到原文核对引句 |
| 处理录音或文稿 | [ASR 转写](models/deepseek-asr.md) / [TTS 合成](models/deepseek-tts.md) | 对照原稿检查数字、专名和分句 |

资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。


[English](README.en.md) · [数据说明](docs/data-dictionary.txt) · [目录变化](docs/changes.json) · [全文](docs/llms-full.txt)


## 配套工具

- [Nano Banana API · 构图实验室](https://kit.modbapi.com/nano-banana-api/)：为三种 Nano Banana 路由生成商品图提示词、单图请求和对照实验，导出可在本地执行的 cURL。
- [Grok Imagine · 图片与视频 API](https://kit.modbapi.com/grok-imagine-api/)：比较 Grok Imagine 图片、视频及 Lite 的输出规格，生成请求并用任务 ID 查询进度和下载结果。
- [Seedance API · 分镜工作台](https://kit.modbapi.com/seedance-api/)：编排 Seedance 短片镜头，逐段检查时长与分辨率，导出任务清单和提交命令。
- [AI 编程助手 · 配置指南](https://kit.modbapi.com/ai-coding-api-guide/)：为 Claude Code、Codex 和 OpenCode 生成模型接入配置，检查协议与路径，附最小验证流程。
- [AI API · 成本计算器](https://kit.modbapi.com/ai-api-cost-calculator/)：对比两组输入输出 Token 单价，估算图片和视频的月度成本，支持自定义单价和预算反推。
- [提示词批量生成器 · Prompt Matrix](https://kit.modbapi.com/prompt-matrix/)：把一条提示词模板与多组变量组合，批量生成测试样本，导出 JSONL 或纯文本。
- [模型 JSON 输出检查器 · JSON Output Checker](https://kit.modbapi.com/llm-json-checker/)：用参考样本检查模型返回的 JSON，定位缺失字段、额外字段和类型不匹配，支持嵌套数组。
- [SSE 流式响应解析器 · LLM Stream Viewer](https://kit.modbapi.com/llm-sse-viewer/)：从已保存的 SSE 文本还原增量回答，按候选序号拆分输出，标注结束事件和异常数据。
- [SRT 字幕校时器 · Subtitle Timing Editor](https://kit.modbapi.com/srt-timing-editor/)：批量提前或延后字幕，按比例校正时间漂移，检查重叠并导出 SRT 或 WebVTT。
- [AI 模型回答盲测台 · Blind Pair Review](https://kit.modbapi.com/llm-blind-test/)：导入成对回答，随机隐藏两组模型的左右顺序，逐题投票并导出胜负、平局和逐题结果。
- [上下文余量计算器](https://kit.modbapi.com/ai-context-calculator/)：规划多轮对话的 Token 预算，扣除系统提示、历史消息、工具结果和预留输出，计算剩余空间或需要删减的数量。
- [图片尺寸与比例计算器](https://kit.modbapi.com/ai-image-size-calculator/)：按目标宽高比计算居中裁切范围、损失面积和对齐后的输出尺寸，提前检查是否需要放大。
- [Token 分词与费用计算器](https://kit.modbapi.com/ai-token-counter/)：切换两种 BPE 编码，查看文本的 Token ID、字节数与预估输入费用。
- [API 请求组装台](https://kit.modbapi.com/ai-api-playground/)：将多轮对话转为 Chat Completions 或 Responses 请求，检查角色、顺序和流式设置。
- [OpenAI 兼容接口示例](https://kit.modbapi.com/openai-compatible-examples/)：对照 cURL、Python、Node.js 的请求与响应，识别普通文本、流式片段和结束事件。
- [Claude 工具调用示例](https://kit.modbapi.com/claude-api-examples/)：逐步查看 Messages 请求、工具选择和结果回传，检查工具调用 ID 如何对应。
- [Gemini 多模态示例](https://kit.modbapi.com/gemini-api-examples/)：在本地组合文字与图片，生成 generateContent 请求并查看响应文本路径。
- [DeepSeek 任务验收台](https://kit.modbapi.com/deepseek-api-examples/)：用订单、分类和抽取样本构建请求，对照预期 JSON 逐字段验收回答。
- [AI 模型能力对照表](https://kit.modbapi.com/ai-model-compare/)：按模型 ID 对照公开状态、协议、任务、分辨率和时长，区分目录事实与编辑建议。
- [模型参考价历史](https://kit.modbapi.com/ai-model-price-tracker/)：按模型查询双向 Token 参考价、历史变化与指定工作量的估算费用。
- [AI API 错误排查手册](https://kit.modbapi.com/ai-api-error-guide/)：根据 HTTP 状态、响应特征和任务类型，判断检查顺序、重试条件及重复计费风险。
- [视频分镜提示词生成器](https://kit.modbapi.com/ai-video-prompt-generator/)：按镜头权重分配时长，生成含景别、运镜、动作和连续性约束的镜头表。
- [向量存储与费用计算器](https://kit.modbapi.com/ai-embedding-calculator/)：估算重叠分块、向量原始空间、批次数以及首次和增量嵌入成本。
- [行业提示词样例库](https://kit.modbapi.com/ai-prompt-library/)：按行业任务生成可复用的提示词，配有输入样本、交付格式和验收清单。
- [多语言 API 代码生成器](https://kit.modbapi.com/ai-api-code-generator/)：生成 Python、Node.js、Go、PHP 调用代码，支持两种接口和自定义模型 ID。

已编写条目中，公开目录列出 93 项，另有 62 条历史记录。

[能力与协议表](docs/capabilities.csv) · [价格记录](docs/prices.csv) · [如何记录延迟、质量与费用](BENCHMARK.md)

## 实战教程与选型对比

共 100 篇。练习所用数据和预期结果仅供复现，模型链接用于选择试验对象。

### 模型选型与版本对比

- [Nano Banana 2 和 Pro：商品图怎样比光线？](tutorials/banana-light.md)
- [Nano Banana 2 与 Gemini Flash Image：别名怎么迁移？](tutorials/banana-alias.md)
- [GPT Image 2.6 Flare 与 Sunburst：海报小字测试](tutorials/image-typography.md)
- [Grok Imagine 两种图片路由如何测试主体一致性？](tutorials/grok-still.md)
- [Grok Imagine Video 1.5 与 Lite：1080p 怎么看？](tutorials/grok-hd.md)
- [Seedance 2.0 与 2.5：20 秒短片怎么拆？](tutorials/seedance-length.md)
- [Seedance Fast 和 Mini：如何打样？](tutorials/seedance-draft.md)
- [视频任务提交后怎样避免重复计费？](tutorials/video-tasks.md)
- [Claude Opus 4.5：短 ID 和日期版怎样对照？](tutorials/claude-version.md)
- [Claude Sonnet 和 Opus：发布说明怎么验收？](tutorials/claude-reviews.md)
- [Codex Auto Review 和 Kimi Code：如何验收审查意见？](tutorials/code-review.md)
- [Kimi Code 与 Highspeed：速度差异怎么量？](tutorials/kimi-speed.md)
- [GPT 兼容接口：Chat Completions 与 Responses 怎么迁移？](tutorials/gpt-protocols.md)
- [Gemini Carbon Low、Medium、High 怎么选？](tutorials/carbon-levels.md)
- [DeepSeek Search 与 Fetch：从搜索结果到原文核验](tutorials/deepseek-search.md)
- [DeepSeek OCR 和视觉问答：表格抽取怎么验收？](tutorials/ocr-table.md)
- [DeepSeek ASR 与 TTS：怎样验证数字读音？](tutorials/asr-tts.md)
- [MiniMax M3 和 M4：一万次请求的参考预算](tutorials/minimax-budget.md)
- [GLM 5.2 和 5.3：结构化输出如何评分？](tutorials/glm-json.md)
- [Gemini Flash 与 Kimi：图表问答如何识别误读？](tutorials/vision-chart.md)

### 结构化提取与业务写作

- [会议纪要怎样提取负责人和截止时间？](tutorials/meeting-actions.md)
- [订单变更抽取：空值、清除和零怎样区分？](tutorials/order-patch.md)
- [一条评论里有褒有贬，怎样按方面打标签？](tutorials/review-aspects.md)
- [把带逗号和引号的地址导出为 CSV](tutorials/csv-address.md)
- [产品文案本地化：保住占位符和术语](tutorials/terms-localization.md)
- [把客服对话整理成可复现的缺陷报告](tutorials/issue-form.md)
- [库存汇总前怎样统一箱、包和件？](tutorials/stock-units.md)
- [逐条比较两版活动规则，找出真正的改动](tutorials/policy-diff.md)
- [把一份周报改成两种长度，保留统计口径](tutorials/brief-limits.md)
- [门店名单去重：怎样避免把同名分店合并？](tutorials/entity-dedup.md)

### 知识库检索与引用核验

- [RAG 分块把条件切断了，怎样找回例外条款？](tutorials/rag-boundary.md)
- [知识库新旧手册冲突，按哪天的规则回答？](tutorials/rag-version.md)
- [怎样把段尾引用拆到每个事实后面？](tutorials/claim-citations.md)
- [用户说“小票”，知识库写“购物凭证”，怎么召回？](tutorials/query-alias.md)
- [给知识库设计一道必须说“不知道”的问题](tutorials/rag-no-answer.md)
- [多文档问答：怎样把班次和站台准确关联？](tutorials/rag-merge.md)
- [三篇报道其实同源，如何计算独立证据数？](tutorials/source-lineage.md)
- [知识库索引表格时怎样保留列头和单位？](tutorials/rag-tables.md)
- [长资料超过输入预算，如何保留关键证据？](tutorials/context-trim.md)
- [怎样用三条查询判断重排是否有用？](tutorials/retrieval-rank.md)

### 接口接入与流式响应

- [SSE 流式输出怎样跨网络分块还原一句话？](tutorials/sse-chunks.md)
- [SSE 的多行 data 和心跳应该怎样显示？](tutorials/sse-multiline.md)
- [流结束后才有用量，怎样避免空白气泡？](tutorials/usage-tail.md)
- [用户切换会话后，怎样隔离迟到的文本片段？](tutorials/stream-cancel.md)
- [输出被截断时怎样保留草稿并恢复列表？](tutorials/api-stop.md)
- [接入两种响应格式：怎样提取多段正文？](tutorials/response-shapes.md)
- [接口繁忙时如何让重试服从总时限？](tutorials/retry-budget.md)
- [并发批处理乱序返回，怎样对齐原始行？](tutorials/batch-order.md)
- [模型返回代码围栏时，怎样安全提取 JSON 正文？](tutorials/json-envelope.md)
- [首字慢还是生成慢？用四个时间点拆开测](tutorials/latency-clock.md)

### 代码重构与回归测试

- [重构默认参数：保留用户显式填写的零](tutorials/code-zero.md)
- [Python 浅拷贝为什么会污染下一次请求？](tutorials/code-copy.md)
- [滑动窗口最后一组数据为什么丢了？](tutorials/code-window.md)
- [排行榜同分时怎样保证翻页顺序稳定？](tutorials/code-sort.md)
- [排班冲突检测：首尾相接算不算重叠？](tutorials/code-interval.md)
- [分组汇总漏掉最后一组，怎样写最小回归测试？](tutorials/code-group.md)
- [分页读取为什么漏掉不足一页的结果？](tutorials/code-page.md)
- [百分比分摊后总和为 99，怎样补齐最后一格？](tutorials/code-round.md)
- [搜索框旧结果覆盖新结果，怎样稳定复现？](tutorials/code-async.md)
- [一对多关联把订单数放大，怎样修正聚合？](tutorials/code-join.md)

### 图像理解与文档识别

- [双栏扫描件如何恢复正确阅读顺序？](tutorials/ocr-columns.md)
- [复选框识别：勾选、未选和看不清怎样分开？](tutorials/ocr-checkbox.md)
- [柱状图纵轴从 90 开始，怎样避免夸大差距？](tutorials/vision-axis.md)
- [示意图方向题：旋转页面后怎样辨认东门？](tutorials/vision-map.md)
- [密集物体计数：跨网格的目标怎样只算一次？](tutorials/vision-count.md)
- [标签 OCR 怎样保住前导零和字母 O？](tutorials/ocr-zeros.md)
- [规格表脚注怎样绑定到正确的型号？](tutorials/ocr-footnote.md)
- [从月历截图读取日期，如何排除相邻月份？](tutorials/vision-calendar.md)
- [两版界面找差异，如何过滤整页位移？](tutorials/vision-overlay.md)
- [折线图颜色相近时怎样核对图例归属？](tutorials/vision-legend.md)

### 商品图与平面设计

- [一张横幅兼容方形封面，主体应该放在哪？](tutorials/image-crop.md)
- [给海报留出真正能排字的空白区](tutorials/image-negative.md)
- [合成商品图如何检查接触阴影和悬浮感？](tutorials/image-shadow.md)
- [同系列三张插画如何控制配色漂移？](tutorials/image-palette.md)
- [局部换色后如何检查未编辑区域？](tutorials/image-mask.md)
- [同一商品做三张场景图，怎样保住外观特征？](tutorials/image-series.md)
- [无缝纹样怎样用四宫格检查接缝？](tutorials/image-tiles.md)
- [小尺寸图标怎样检查缩小后的辨识度？](tutorials/image-icon.md)
- [白底抠图后怎样找出白边和假透明？](tutorials/image-transparency.md)
- [商品九宫格怎样统一视角与视觉尺寸？](tutorials/image-grid.md)

### 语音、字幕与视频制作

- [语音转写怎样手算词错误率？](tutorials/audio-wer.md)
- [双人访谈转写怎样检查说话人归属？](tutorials/audio-speakers.md)
- [中文旁白怎样用停顿区分标题和正文？](tutorials/audio-pauses.md)
- [多音字旁白怎样建立发音验收表？](tutorials/audio-name.md)
- [字幕开头同步、结尾慢了两秒，怎样校正？](tutorials/subtitle-drift.md)
- [一条长字幕怎样拆成两句且不抢拍？](tutorials/subtitle-split.md)
- [循环短片怎样找出首尾接缝的跳动？](tutorials/video-loop.md)
- [固定机位拍移动物体，怎样识别镜头偷移？](tutorials/video-motion.md)
- [两个镜头怎样用动作接点保持连续？](tutorials/video-cut.md)
- [视频里两个相似物体交错，怎样检查身份互换？](tutorials/video-subject.md)

### 模型评测与成本核算

- [盲评怎样发现评审偏爱第一个答案？](tutorials/blind-position.md)
- [评分表怎样设置不可被文风抵消的硬条件？](tutorials/eval-gate.md)
- [一次合格输出到底花了多少？](tutorials/cost-success.md)
- [缓存命中折扣怎样避免重复计算输入量？](tutorials/cost-cache.md)
- [十次请求如何手算 P50 和 P95？](tutorials/latency-percentile.md)
- [工单分类准确率很高，为什么仍漏掉大半急件？](tutorials/eval-confusion.md)
- [小样本任务和大样本任务怎样合并评分？](tutorials/eval-weight.md)
- [模型升级前怎样定位被平均分掩盖的退步？](tutorials/eval-drift.md)
- [调用量有高峰时，怎样估算月度用量？](tutorials/budget-volume.md)
- [同一问题连续运行三次，怎样统计稳定性？](tutorials/eval-repeat.md)

## 按任务查找模型

[对话与推理](#chat) · [编程与代码审查](#code) · [图文与视频理解](#vision) · [图像生成与编辑](#image) · [视频生成](#video) · [语音合成与转写](#audio) · [搜索与文档识别](#tools)

<a name="chat"></a>

## 对话与推理（75）

先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。

| 模型 ID | 模型简介与适用场景 | 接入 |
| --- | --- | --- |
| [`claude-fable-5`](models/claude-fable-5.md) | **报告改写**：Claude Fable 5 可将长材料重组为面向不同读者的叙述，适合从同一份材料衍生多个版本。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-fable-5&utm_term=readme) |
| [`claude-fable-5-1`](models/claude-fable-5-1.md) | **研究材料转演示稿**：Claude Fable 5.1 面向跨文档任务，可将表格和研究结论组织成演示大纲。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-fable-5-1&utm_term=readme) |
| [`claude-haiku-4-5`](models/claude-haiku-4-5.md) | **对话分类别名**：Claude Haiku 4.5 的短横线写法可用作日常对话标识，需与带日期的版本区分记录。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-haiku-4-5&utm_term=readme) |
| [`claude-haiku-4-5-20251001`](models/claude-haiku-4-5-20251001.md) | **短回复基准**：Claude Haiku 4.5 的日期标识可用于复测客服短回复，把模型版本和提示词改动分开记录。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-haiku-4-5-20251001&utm_term=readme) |
| [`claude-haiku-4.5`](models/claude-haiku-4.5.md) | **小数点命名兼容**：Claude Haiku 4.5 的小数点写法是单独的接入标识，调用时应按可用列表原样填写。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-haiku-4.5&utm_term=readme) |
| [`claude-haiku-5-5`](models/claude-haiku-5-5.md) | **多轮客服对话**：Claude Haiku 5.5 在目录中用于对话与文本处理，可先测试多轮上下文中的偏好保留。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-haiku-5-5&utm_term=readme) |
| [`claude-opus-4-5-20251101`](models/claude-opus-4-5-20251101.md) | **技术方案评估**：Claude Opus 4.5 的日期版本适合给复杂方案评审建立可复查的对照样本。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-4-5-20251101&utm_term=readme) |
| [`claude-opus-4-6`](models/claude-opus-4-6.md) | **长文档核对**：Claude Opus 4.6 可用于对照跨章节的定义、例外条款和执行细则。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-4-6&utm_term=readme) |
| [`claude-opus-4-7`](models/claude-opus-4-7.md) | **架构决策记录**：Claude Opus 4.7 侧重复杂推理，可把设计讨论整理成有依据的技术决策记录。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-4-7&utm_term=readme) |
| [`claude-opus-5`](models/claude-opus-5.md) | **跨团队项目规划**：Claude Opus 5 面向长任务，可交叉分析设计、实现与交付过程中的依赖。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-5&utm_term=readme) |
| [`deepseek-v3.2`](models/deepseek-v3.2.md) | **多语言技术说明**：DeepSeek V3.2 适合将代码逻辑转成多语言说明，也可用来交叉检查示例与文档。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-v3.2&utm_term=readme) |
| [`deepseek-v4-flash`](models/deepseek-v4-flash.md) | **客服工单分流**：DeepSeek V4 Flash 面向大量短请求。对于固定标签的工单分类，先验证边界样本，再考虑批量使用。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-v4-flash&utm_term=readme) |
| [`deepseek-v4-flash-0731`](models/deepseek-v4-flash-0731.md) | **检索结果摘要**：DeepSeek V4 Flash 0731 可用于批量处理检索片段。保留版本后缀便于追踪线上摘要差异。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-v4-flash-0731&utm_term=readme) |
| [`deepseek-v4-pro`](models/deepseek-v4-pro.md) | **多条件规划**：DeepSeek V4 Pro 偏向复杂推理和长文档分析，可将分散的限制整理成可验证的方案。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-v4-pro&utm_term=readme) |
| [`deepseek-v4-pro-0813`](models/deepseek-v4-pro-0813.md) | **固定版本回归**：DeepSeek V4 Pro 0813 是带版本后缀的推理标识，适合与不带后缀的路由对照测试结构化输出。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-v4-pro-0813&utm_term=readme) |
| [`deepseek-v4.1-flash`](models/deepseek-v4.1-flash.md) | **系列别名对照**：DeepSeek V4.1 Flash 是系列标识，目录还列出 deepseek-flash 和带 1017 后缀的版本。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-v4.1-flash&utm_term=readme) |
| [`doubao-seed-2-1-pro-260628`](models/doubao-seed-2-1-pro-260628.md) | **带日期的豆包路由**：豆包 Seed 2.1 Pro 的短横线标识包含版本后缀 260628，适合在配置中明确记录所用名称。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seed-2-1-pro-260628&utm_term=readme) |
| [`Doubao-Seed-2.0-lite`](models/doubao-seed-2.0-lite.md) | **企业消息整理**：豆包 Seed 2.0 Lite 面向反复出现的办公任务，可用于会议记录和待办提取。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=Doubao-Seed-2.0-lite&utm_term=readme) |
| [`doubao-seed-2.0-mini`](models/doubao-seed-2.0-mini.md) | **实时意图分类**：豆包 Seed 2.0 Mini 适合先做短句分类，再将不确定的请求交给人工或更复杂的流程。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seed-2.0-mini&utm_term=readme) |
| [`Doubao-Seed-2.0-pro`](models/doubao-seed-2.0-pro.md) | **综合业务分析**：豆包 Seed 2.0 Pro 可用于把客户反馈整合成有优先级的产品建议。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=Doubao-Seed-2.0-pro&utm_term=readme) |
| [`doubao_seed_2_1_pro_260628`](models/doubao_seed_2_1_pro_260628.md) | **下划线路由核对**：豆包 Seed 2.1 Pro 另有全下划线写法。不要在配置导入时自动把它转成短横线。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao_seed_2_1_pro_260628&utm_term=readme) |
| [`gemini-3.1-flash-lite`](models/gemini-3.1-flash-lite.md) | **内容粗筛**：Gemini 3.1 Flash Lite 适合先从大量简短输入中筛出值得进一步分析的材料。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.1-flash-lite&utm_term=readme) |
| [`gemini-3.5-flash-lite`](models/gemini-3.5-flash-lite.md) | **大批量短问答**：Gemini 3.5 Flash Lite 偏向轻量任务，可作为高频 FAQ 路由的候选。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.5-flash-lite&utm_term=readme) |
| [`gemini-3.6-flash`](models/gemini-3.6-flash.md) | **批量摘要与归档**：Gemini 3.6 Flash 适合将不同长度的材料归为统一格式，便于后续检索。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.6-flash&utm_term=readme) |
| [`gemini-3.8-flash`](models/gemini-3.8-flash.md) | **多模态通用基线**：Gemini 3.8 Flash 是同系列多个推理档位的对照入口，适合先测日常任务再比较不同后缀。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.8-flash&utm_term=readme) |
| [`gemini-3.8-flash-high`](models/gemini-3.8-flash-high.md) | **高强度推理对照**：Gemini 3.8 Flash High 面向多约束推理，可和 Medium 档比较额外耗时换来的准确率变化。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.8-flash-high&utm_term=readme) |
| [`gemini-3.8-flash-low`](models/gemini-3.8-flash-low.md) | **低强度快速分类**：Gemini 3.8 Flash Low 适合先测短输入的响应速度，尤其是标签范围明确的请求。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.8-flash-low&utm_term=readme) |
| [`gemini-3.8-flash-medium`](models/gemini-3.8-flash-medium.md) | **中档推理基线**：Gemini 3.8 Flash Medium 可用于需要少量推导的日常分析，作为 Low 和 High 的中间对照。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.8-flash-medium&utm_term=readme) |
| [`gemini-3.8-flash-tiered`](models/gemini-3.8-flash-tiered.md) | **混合难度请求**：Gemini 3.8 Flash Tiered 是分级推理标识，适合在简单问答和复杂问题混合的队列中测试。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.8-flash-tiered&utm_term=readme) |
| [`gemini-4-argon`](models/gemini-4-argon.md) | **项目文档问答**：Gemini 4 Argon 可用于跨文档问答与编程辅助，适合从变更记录追溯功能演进。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-argon&utm_term=readme) |
| [`gemini-4-carbon`](models/gemini-4-carbon.md) | **编辑与写作**：Gemini 4 Carbon 适用于文档处理和内容创作，可用来统一多位作者的写作风格。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-carbon&utm_term=readme) |
| [`gemini-4-hydrogen`](models/gemini-4-hydrogen.md) | **通用工具编排**：Gemini 4 Hydrogen 是系列基础标识，可用来建立对话、编程和任务规划的对照结果。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-hydrogen&utm_term=readme) |
| [`gemini-4-hydrogen-high`](models/gemini-4-hydrogen-high.md) | **复杂依赖判断**：Gemini 4 Hydrogen High 适合需要多步推理的工程决策，可用于梳理复杂依赖图。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-hydrogen-high&utm_term=readme) |
| [`gemini-4-hydrogen-low`](models/gemini-4-hydrogen-low.md) | **轻量办公处理**：Gemini 4 Hydrogen Low 适合短文本的快速处理，例如在固定模板内改写日程提醒。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-hydrogen-low&utm_term=readme) |
| [`gemini-4-hydrogen-medium`](models/gemini-4-hydrogen-medium.md) | **中等难度决策**：Gemini 4 Hydrogen Medium 可用于在多个候选方案间按明确权重打分。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-hydrogen-medium&utm_term=readme) |
| [`gemini-4-hydrogen-sonar`](models/gemini-4-hydrogen-sonar.md) | **联网资料核对**：Gemini 4 Hydrogen Sonar 是目录标注的联网检索版本，适合需要从公开网页核查来源的任务。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-hydrogen-sonar&utm_term=readme) |
| [`gemini-4-hydrogen-tiered-high`](models/gemini-4-hydrogen-tiered-high.md) | **分级长流程推理**：Gemini 4 Hydrogen Tiered High 可用于难度随阶段变化的代理任务，适合观察工作量如何分布。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-hydrogen-tiered-high&utm_term=readme) |
| [`gemini-4-hydrogen-tiered-xhigh`](models/gemini-4-hydrogen-tiered-xhigh.md) | **分级数学推理**：Gemini 4 Hydrogen Tiered XHigh 面向高难度推理，可用于测试简单子题与复杂证明混合的题组。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-hydrogen-tiered-xhigh&utm_term=readme) |
| [`gemini-4-hydrogen-xhigh`](models/gemini-4-hydrogen-xhigh.md) | **高难度反例搜索**：Gemini 4 Hydrogen XHigh 是高推理强度标识，适合需要完整论证或寻找反例的任务。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-hydrogen-xhigh&utm_term=readme) |
| [`gemini-4-neon`](models/gemini-4-neon.md) | **通用分析与创作**：Gemini 4 Neon 可以作为同系列基准，用一份材料同时测试事实提取与文字表达。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-neon&utm_term=readme) |
| [`gemini-4-neon-low`](models/gemini-4-neon-low.md) | **高频短文整理**：Gemini 4 Neon Low 偏向响应速度，可用于把短文本整理成便于检索的统一格式。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-neon-low&utm_term=readme) |
| [`gemini-4-neon-medium`](models/gemini-4-neon-medium.md) | **数据解释**：Gemini 4 Neon Medium 可用来解释需要简单计算的业务指标，适合把计算过程与结论分别验收。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-neon-medium&utm_term=readme) |
| [`gemini-4-neon-xhigh`](models/gemini-4-neon-xhigh.md) | **深度方案验证**：Gemini 4 Neon XHigh 可用于高复杂度系统设计中的极端情况分析。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-neon-xhigh&utm_term=readme) |
| [`gemini-flash-lite-latest`](models/gemini-flash-lite-latest.md) | **滚动别名监测**：Gemini Flash Lite Latest 是可变别名。对输出格式敏感的业务应保留一组固定样本，便于发现映射变化。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-flash-lite-latest&utm_term=readme) |
| [`glm-5.3`](models/glm-5.3.md) | **控制推理篇幅**：GLM 5.3 的目录说明提到思考长度控制。可用约束较多、答案明确的问题比较不同设置。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.3&utm_term=readme) |
| [`gpt-5.4`](models/gpt-5.4.md) | **数据分析脚本**：GPT 5.4 可将自然语言规则转换成分析代码，适合同时需要解释和实现的任务。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-5.4&utm_term=readme) |
| [`gpt-5.4-mini`](models/gpt-5.4-mini.md) | **短文本抽取**：GPT 5.4 Mini 面向日常高频任务，可将非结构化消息转换成紧凑的字段集合。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-5.4-mini&utm_term=readme) |
| [`gpt-5.4-openai-compact`](models/gpt-5.4-openai-compact.md) | **标签规范化**：GPT 5.4 OpenAI Compact 是适合做短输入批处理的目录标识，适用于将同义标签映射到统一词表。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-5.4-openai-compact&utm_term=readme) |
| [`gpt-5.5`](models/gpt-5.5.md) | **产品需求评审**：GPT 5.5 适合把产品约束、代码影响和测试建议放在一次评审中分析。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-5.5&utm_term=readme) |
| [`gpt-5.5-openai-compact`](models/gpt-5.5-openai-compact.md) | **批量内容改写**：GPT 5.5 OpenAI Compact 面向重复调用，可用于在限定字数内压缩通知并保留关键信息。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-5.5-openai-compact&utm_term=readme) |
| [`gpt-5.6-sol`](models/gpt-5.6-sol.md) | **推理与校验**：GPT 5.6 Sol 可用于需要交叉验证的专业分析，尤其适合比较多个候选解的约束条件。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-5.6-sol&utm_term=readme) |
| [`gpt-6-sol`](models/gpt-6-sol.md) | **日常工作助理**：GPT 6 Sol 可处理对话、代码与文档，适合在一次交互中把会议记录转成工作安排。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6-sol&utm_term=readme) |
| [`gpt-6.1-sol`](models/gpt-6.1-sol.md) | **工具任务编排**：GPT 6.1 Sol 可用来拆分文档处理、编程和智能代理任务，适合给每一步定义输入输出。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6.1-sol&utm_term=readme) |
| [`grok-4.3`](models/grok-4.3.md) | **双语润色**：Grok 4.3 是通用语言模型标识，可用于语义保留要求明确的短文改写。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-4.3&utm_term=readme) |
| [`grok-4.5`](models/grok-4.5.md) | **观点梳理**：Grok 4.5 可用于对话和分析，适合从讨论中区分事实、观点与待验证假设。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-4.5&utm_term=readme) |
| [`grok-4.6`](models/grok-4.6.md) | **逻辑冲突排查**：Grok 4.6 可用于多条件推理和编程，适合检查业务规则是否覆盖所有情况。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-4.6&utm_term=readme) |
| [`grok-4.7`](models/grok-4.7.md) | **代理任务拆解**：Grok 4.7 可用于将复杂目标拆成有依赖关系的工具调用计划。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-4.7&utm_term=readme) |
| [`Kimi-K2-Thinking`](models/kimi-k2-thinking.md) | **方案论证**：Kimi K2 Thinking 侧重多步推理，可用于寻找方案中的隐含假设和反例。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=Kimi-K2-Thinking&utm_term=readme) |
| [`kimi-k2.6`](models/kimi-k2.6.md) | **需求拆解**：Kimi K2.6 可用于编程和长任务规划，适合将混合了背景与需求的文档拆成验收清单。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k2.6&utm_term=readme) |
| [`kimi-k3`](models/kimi-k3.md) | **跨文档研究**：Kimi K3 适合将多份长材料合并成一份带来源的研究提纲。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k3&utm_term=readme) |
| [`kimi-k3.1-pro-highspeed`](models/kimi-k3.1-pro-highspeed.md) | **高速长文档问答**：Kimi K3.1 Pro Highspeed 可用于需要多次追问的长材料分析，可与同系列 Pro 做同题对照。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k3.1-pro-highspeed&utm_term=readme) |
| [`mimo-v2.6-pro`](models/mimo-v2.6-pro.md) | **科研任务拆解**：小米 MiMo V2.6 Pro 面向长流程推理，可用于从研究假设推导实验设计与验证步骤。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=mimo-v2.6-pro&utm_term=readme) |
| [`Qwen3.5`](models/qwen3.5.md) | **通用文本基线**：Qwen3.5 是简写标识。目录说明提及 122B-A10B，复现实验时还需确认实际路由版本。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=Qwen3.5&utm_term=readme) |
| [`qwen3.7-max`](models/qwen3.7-max.md) | **复杂问答**：Qwen 3.7 Max 可用于需要联合多条规则才能回答的知识库问题。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=qwen3.7-max&utm_term=readme) |
| [`qwen3.8-flash`](models/qwen3.8-flash.md) | **思考模式对照**：通义千问 Qwen 3.8 Flash 的资料列出思考与非思考模式，可按任务复杂度分别评估。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=qwen3.8-flash&utm_term=readme) |
| [`qwen3.8-max`](models/qwen3.8-max.md) | **办公自动化**：Qwen 3.8 Max 面向编程与办公任务，适合把表格处理规则转成可复用脚本。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=qwen3.8-max&utm_term=readme) |
| [`qwen3.8_flash`](models/qwen3.8_flash.md) | **Flash 命名兼容**：Qwen 3.8 Flash 的下划线标识适合验证原有配置迁移。能否使用不同思考模式取决于映射。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=qwen3.8_flash&utm_term=readme) |
| [`qwen3.8_max`](models/qwen3.8_max.md) | **Max 命名兼容**：Qwen 3.8 Max 的下划线标识与短横线标识分别收录，适合检查客户端是否保留完整名称。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=qwen3.8_max&utm_term=readme) |
| [`claude-fable-5-2`](models/claude-fable-5-2.md) | **多版本条款比对**：可用 Messages 或 Chat Completions 接入。迁移 Fable 路由时，可先用同一份带修订记录的文本对照两版结果。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-fable-5-2&utm_term=readme) |
| [`claude-opus-4-5`](models/claude-opus-4-5.md) | **固定版本与别名核对**：目录同时列出短 ID 和带日期的 Opus 4.5 标识。需要复现历史结果时，分别记录请求名和响应返回的模型名。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-4-5&utm_term=readme) |
| [`gemini-4-carbon-high`](models/gemini-4-carbon-high.md) | **高档位路由对照**：目录将 High 列为独立调用名。适合与 Medium 对照多步约束的遗漏率，档位名本身不能证明推理质量。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-carbon-high&utm_term=readme) |
| [`gemini-4-carbon-low`](models/gemini-4-carbon-low.md) | **短文本提取基线**：用 Carbon Low 做字段提取的基线时，先固定输出格式，再检查短请求的实际耗时，避免与长回复混测。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-carbon-low&utm_term=readme) |
| [`gemini-4-carbon-medium`](models/gemini-4-carbon-medium.md) | **跨行数据核对**：Carbon Medium 在目录中使用独立标识。可在批量对账任务中与 Low、High 共享同一份输入和评分表。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-carbon-medium&utm_term=readme) |
| [`glm-5.4`](models/glm-5.4.md) | **中文工单分流**：目录提供兼容对话路由。中文工单可先检查多意图与否定表达，再决定是否接入自动分派。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.4&utm_term=readme) |
| [`gpt-5.6-terra`](models/gpt-5.6-terra.md) | **长列表去重**：目录列出 Terra 对话标识。用保序去重和空值处理验证迁移脚本，比只观察回答长短更容易定位差异。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-5.6-terra&utm_term=readme) |

<a name="code"></a>

## 编程与代码审查（25）

补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。

| 模型 ID | 模型简介与适用场景 | 接入 |
| --- | --- | --- |
| [`claude-opus-4-8`](models/claude-opus-4-8.md) | **多阶段重构**：Claude Opus 4.8 适合将复杂代码变更拆成可独立验收的小步骤。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-4-8&utm_term=readme) |
| [`claude-opus-5-5`](models/claude-opus-5-5.md) | **大型工程重构**：Claude Opus 5.5 可用于长流程编程和系统级修改，适合分析跨包依赖与迁移风险。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-5-5&utm_term=readme) |
| [`claude-opus-5-6`](models/claude-opus-5-6.md) | **跨服务分页迁移**：Claude Opus 5.6 适合需要同时阅读接口定义、服务端查询和客户端代码的改造任务。可以让它追踪一个排序字段如何影响分页游标和旧版客户端，再逐项检查迁移方案。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-opus-5-6&utm_term=readme) |
| [`claude-sonnet-4-5-20250929`](models/claude-sonnet-4-5-20250929.md) | **文档与代码同步**：Claude Sonnet 4.5 的日期标识适合对照代码修改更新文档示例。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-sonnet-4-5-20250929&utm_term=readme) |
| [`claude-sonnet-4-6`](models/claude-sonnet-4-6.md) | **前端组件改造**：Claude Sonnet 4.6 适合日常编程和技术写作，可同时处理组件改动与使用说明。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-sonnet-4-6&utm_term=readme) |
| [`claude-sonnet-5`](models/claude-sonnet-5.md) | **业务流程实现**：Claude Sonnet 5 可用于把产品流程转成接口设计与可执行测试。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-sonnet-5&utm_term=readme) |
| [`codex-auto-review`](models/codex-auto-review.md) | **变更审查**：Codex Auto Review 是代码审查用途的标识。适合围绕已有变更检查行为回归，输出可复现的问题。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=codex-auto-review&utm_term=readme) |
| [`doubao-seed-2.0-code`](models/doubao-seed-2.0-code.md) | **企业代码维护**：豆包 Seed 2.0 Code 偏向软件开发，可辅助定位老项目中需要同步修改的调用方。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seed-2.0-code&utm_term=readme) |
| [`gemini-4-neon-high`](models/gemini-4-neon-high.md) | **复杂代码分析**：Gemini 4 Neon High 面向推理密集的编程问题，可用于分析异步任务中的执行顺序。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-4-neon-high&utm_term=readme) |
| [`GLM-5.0`](models/glm-5.0.md) | **跨模块开发**：GLM 5.0 侧重多步骤工程任务，可以先梳理模块依赖，再根据依赖安排修改顺序。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=GLM-5.0&utm_term=readme) |
| [`glm-5.2`](models/glm-5.2.md) | **大型项目迁移**：GLM 5.2 面向长上下文开发，适合对照多份接口规范拆解迁移任务。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.2&utm_term=readme) |
| [`gpt-5.3-codex-spark`](models/gpt-5.3-codex-spark.md) | **编辑器短迭代**：GPT 5.3 Codex Spark 面向频繁的小步编程交互，适合补全短函数或局部修改。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-5.3-codex-spark&utm_term=readme) |
| [`gpt-6-astra`](models/gpt-6-astra.md) | **多步骤项目交付**：GPT 6 Astra 可围绕同一需求展开设计、实现和验证，适合需要持续维护上下文的工程任务。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6-astra&utm_term=readme) |
| [`gpt-6.2-astra`](models/gpt-6.2-astra.md) | **端到端功能修改**：GPT 6.2 Astra 适合结合设计稿和现有代码完成多阶段修改，可先要求列出可检查的验收点。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6.2-astra&utm_term=readme) |
| [`gpt-6.3-astra`](models/gpt-6.3-astra.md) | **代码与视觉验收**：GPT 6.3 Astra 面向复杂编程和视觉设计，可结合界面截图与代码逐步检查实施结果。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6.3-astra&utm_term=readme) |
| [`grok-build`](models/grok-build.md) | **项目开发助手**：Grok Build 是无版本后缀的编程标识，可用于解释既有项目的目录和运行步骤。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-build&utm_term=readme) |
| [`grok-build-0.1`](models/grok-build-0.1.md) | **构建错误定位**：Grok Build 0.1 是带版本的开发辅助标识，可从构建日志中找出最早出现的有效错误。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-build-0.1&utm_term=readme) |
| [`kimi-k2.7-code`](models/kimi-k2.7-code.md) | **代码库导读**：Kimi K2.7 Code 面向项目级代码理解和修改，可先定位入口，再沿调用链解释业务规则。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k2.7-code&utm_term=readme) |
| [`kimi-k2.7-code-highspeed`](models/kimi-k2.7-code-highspeed.md) | **编程响应对照**：Kimi K2.7 Code Highspeed 是高速版本标识，适合与普通版对照评估开发交互延迟。接入前先核对供应状态。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k2.7-code-highspeed&utm_term=readme) |
| [`minimax-m3`](models/minimax-m3.md) | **大型代码库理解**：MiniMax M3 面向软件开发与多步骤工具任务，可结合图片和视频定位项目中的交互逻辑。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=minimax-m3&utm_term=readme) |
| [`minimax-m4`](models/minimax-m4.md) | **长流程交互开发**：MiniMax M4 适合将视觉材料、开发步骤和验证结果串成完整工程任务，可用于交互页面实现。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=minimax-m4&utm_term=readme) |
| [`claude-sonnet-5-5`](models/claude-sonnet-5-5.md) | **变更说明审校**：在接入 Sonnet 的项目中，可以用同一份变更清单测试不同版本对兼容性影响的归纳，避免把文本流畅度当作正确性。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-sonnet-5-5&utm_term=readme) |
| [`claude-sonnet-5-6`](models/claude-sonnet-5-6.md) | **修复异步搜索结果错位**：Claude Sonnet 5.6 适合定位范围明确的界面缺陷。可以把搜索框截图和请求时序一起交给模型，让它区分界面现象与代码原因，给出最小修改和能稳定复现问题的测试。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=claude-sonnet-5-6&utm_term=readme) |
| [`gpt-6.1-terra`](models/gpt-6.1-terra.md) | **兼容接口迁移**：该目录项列出 Chat Completions。在从其他客户端迁移时应先验证对话路径，不直接沿用 Responses 请求体。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6.1-terra&utm_term=readme) |
| [`grok-4.7-build-fast`](models/grok-4.7-build-fast.md) | **小步代码修改**：目录列出对话和 Responses 两种协议。可用一条带边界条件的修复请求检查输出是否便于直接评审。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-4.7-build-fast&utm_term=readme) |

<a name="vision"></a>

## 图文与视频理解（16）

输入图片或视频，目标是得到文字答案。用一份人工标注的材料，检查细节、时间点与引用位置；需要输出新图片时请查看图像生成。

| 模型 ID | 模型简介与适用场景 | 接入 |
| --- | --- | --- |
| [`deepseek-flash`](models/deepseek-flash.md) | **通用对话别名**：DeepSeek Flash 在本次快照中指向 V4.1 Flash 1017。可用简短标识接入，在回归测试时另记实际版本。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-flash&utm_term=readme) |
| [`deepseek-v4.1-flash-1017`](models/deepseek-v4.1-flash-1017.md) | **图文版本回归**：DeepSeek V4.1 Flash 1017 是目录记录的具体版本，可作为图文抽取与工具选择的回归基准。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-v4.1-flash-1017&utm_term=readme) |
| [`gemini-2.5-flash`](models/gemini-2.5-flash.md) | **图片说明生成**：Gemini 2.5 Flash 可用于将图片中的主要信息转换成简洁文本。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-2.5-flash&utm_term=readme) |
| [`gemini-2.5-pro`](models/gemini-2.5-pro.md) | **图文推导**：Gemini 2.5 Pro 适合联合分析复杂图示与文字约束，并给出可核查的解释。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-2.5-pro&utm_term=readme) |
| [`gemini-3-flash`](models/gemini-3-flash.md) | **多模态对话**：Gemini 3 Flash 是无预览后缀的接入标识，可用于围绕图片进行多轮追问。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3-flash&utm_term=readme) |
| [`gemini-3-flash-preview`](models/gemini-3-flash-preview.md) | **多媒体预览验证**：Gemini 3 Flash Preview 可用于尝试图像、音频和视频理解任务，适合提前检查输入兼容性。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3-flash-preview&utm_term=readme) |
| [`gemini-3-pro-preview`](models/gemini-3-pro-preview.md) | **复杂材料预览**：Gemini 3 Pro Preview 适合试验跨材料推理，需与名称中包含 Image 的图像生成路由区分。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3-pro-preview&utm_term=readme) |
| [`gemini-3.1-pro-preview`](models/gemini-3.1-pro-preview.md) | **多模态研究预览**：Gemini 3.1 Pro Preview 适合试验复杂材料中的图文互证。预览标识应单独记录验证时间。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.1-pro-preview&utm_term=readme) |
| [`gemini-3.5-flash`](models/gemini-3.5-flash.md) | **课程视频摘要**：Gemini 3.5 Flash 可用于多模态内容理解，适合把长课件拆成便于回看的小节。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.5-flash&utm_term=readme) |
| [`gemini-3.7-flash`](models/gemini-3.7-flash.md) | **操作演示转文档**：Gemini 3.7 Flash 可将演示内容整理成操作指南，适合测试画面与文字的对应关系。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.7-flash&utm_term=readme) |
| [`glm-5.3-flash`](models/glm-5.3-flash.md) | **多模态文件整理**：GLM 5.3 Flash 面向图文、视频和文件理解，适合整理跨格式资料中的共同信息。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5.3-flash&utm_term=readme) |
| [`glm-5v-turbo`](models/glm-5v-turbo.md) | **界面截图分析**：GLM 5V Turbo 面向图文理解，可把界面截图中的异常整理成可沟通的缺陷描述。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=glm-5v-turbo&utm_term=readme) |
| [`GLM4.6V`](models/glm4.6v.md) | **图表问答**：GLM4.6V 面向视觉理解，可把截图中的布局和数据放在同一次问答里分析。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=GLM4.6V&utm_term=readme) |
| [`gpt-6.2-sol`](models/gpt-6.2-sol.md) | **图文办公流程**：GPT 6.2 Sol 可处理文本和图片，目录同时列出 Chat Completions 与 Responses 两种接口。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-6.2-sol&utm_term=readme) |
| [`kimi-k3.1-pro`](models/kimi-k3.1-pro.md) | **图文研究与代码**：Kimi K3.1 Pro 可联合分析长文档与图片或视频，适合从研究材料提炼可验证的实现步骤。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=kimi-k3.1-pro&utm_term=readme) |
| [`qwen3.5-plus`](models/qwen3.5-plus.md) | **视觉表单理解**：Qwen 3.5 Plus 是视觉语言方向的条目，可将表单图像中的标签与填写内容配对。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=qwen3.5-plus&utm_term=readme) |

<a name="image"></a>

## 图像生成与编辑（24）

文生图看构图和文字，参考图编辑还要检查没被要求修改的区域。先确定画幅和参考图数量，再用同一张原图比较。

| 模型 ID | 模型简介与适用场景 | 接入 |
| --- | --- | --- |
| [`gemini-2.5-flash-image`](models/gemini-2.5-flash-image.md) | **局部改色**：Gemini 2.5 Flash Image 适合围绕一张参考图做局部编辑，如调整材质或颜色。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-2.5-flash-image&utm_term=readme) |
| [`gemini-2.5-flash-image-preview`](models/gemini-2.5-flash-image-preview.md) | **预览版编辑对照**：Gemini 2.5 Flash Image Preview 可用来与同系列无后缀标识比较局部修改效果。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-2.5-flash-image-preview&utm_term=readme) |
| [`gemini-3-pro-image`](models/gemini-3-pro-image.md) | **视觉版式设计**：Gemini 3 Pro Image 是图像生成与编辑标识，也是本目录 Nano Banana Pro 的目标路径。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3-pro-image&utm_term=readme) |
| [`gemini-3-pro-image-preview`](models/gemini-3-pro-image-preview.md) | **海报打样**：Gemini 3 Pro Image Preview 可用于测试包含文字、产品和背景的复杂排版。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3-pro-image-preview&utm_term=readme) |
| [`gemini-3.1-flash-image`](models/gemini-3.1-flash-image.md) | **系列插画**：Gemini 3.1 Flash Image 支持图像生成与编辑，适合同一主题的多轮迭代。目录中的 Nano Banana 2 也指向这一路径。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.1-flash-image&utm_term=readme) |
| [`gemini-3.1-flash-image-preview`](models/gemini-3.1-flash-image-preview.md) | **连续编辑测试**：Gemini 3.1 Flash Image Preview 是预览标识。连续编辑时可重点测试第二次修改是否覆盖第一次的结果。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.1-flash-image-preview&utm_term=readme) |
| [`gemini-nano-banana-2.1`](models/gemini-nano-banana-2.1.md) | **多轮参考图编辑**：Gemini Nano Banana 2.1 是图像编辑路由，目录中的 nano-banana-2.1 指向同一接口路径。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-nano-banana-2.1&utm_term=readme) |
| [`gpt-image-2`](models/gpt-image-2.md) | **商品主图换景**：GPT Image 2 可从文案起稿，也可沿用参考图编辑。目录列出五种构图比例，适合为同一件商品准备横竖两套画面。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-image-2&utm_term=readme) |
| [`gpt-image-2.5`](models/gpt-image-2.5.md) | **参考图复用**：GPT Image 2.5 的配置列出单张参考图及五种画幅，适合从一张主图延伸多个尺寸。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-image-2.5&utm_term=readme) |
| [`gpt-image-2.5-flare`](models/gpt-image-2.5-flare.md) | **广告构图探索**：GPT Image 2.5 Flare 是图像生成与编辑标识，可围绕同一产品快速试验多个视觉方向。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-image-2.5-flare&utm_term=readme) |
| [`gpt-image-2.5-sunburst`](models/gpt-image-2.5-sunburst.md) | **精细材质表现**：GPT Image 2.5 Sunburst 可用于强调细节的视觉创作，适合先在小范围试验不同表面材质。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-image-2.5-sunburst&utm_term=readme) |
| [`gpt-image-2.6`](models/gpt-image-2.6.md) | **图像编辑别名**：GPT Image 2.6 是渠道别名，适合文生图和参考图修改。需要复现实验时还应记录实际映射版本。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-image-2.6&utm_term=readme) |
| [`grok-imagine-image`](models/grok-imagine-image.md) | **参考图换背景**：Grok Imagine Image 可用文字生成图片，也可在已有图片上编辑，配置列出多种长宽比。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-imagine-image&utm_term=readme) |
| [`grok-imagine-image-2.0`](models/grok-imagine-image-2.0.md) | **多图合成**：Grok Imagine Image 2.0 面向文生图与多参考图编辑，可将主体和场景分别作为参考。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-imagine-image-2.0&utm_term=readme) |
| [`grok-imagine-image-quality`](models/grok-imagine-image-quality.md) | **旧版图像标识迁移**：Grok Imagine Image Quality 是历史兼容标识。迁移前可先与常规图像入口对照实际映射与参数支持。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-imagine-image-quality&utm_term=readme) |
| [`nano-banana-2`](models/nano-banana-2.md) | **Nano Banana 2 别名**：Nano Banana 2 在快照中映射到 Gemini 3.1 Flash Image。使用原生路径时，模型名已经写在 URL 中。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=nano-banana-2&utm_term=readme) |
| [`nano-banana-2.1`](models/nano-banana-2.1.md) | **Nano Banana 2.1 别名**：Nano Banana 2.1 对应 Gemini Nano Banana 2.1 图像路径，适合围绕参考素材连续修改角色细节。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=nano-banana-2.1&utm_term=readme) |
| [`nano-banana-pro`](models/nano-banana-pro.md) | **Nano Banana Pro 别名**：Nano Banana Pro 在此目录指向 Gemini 3 Pro Image，可用来设计具有明确版式限制的营销图。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=nano-banana-pro&utm_term=readme) |
| [`doubao-seedream-4.0`](models/doubao-seedream-4.0.md) | **场景概念图**：豆包 Seedream 4.0 面向图像创作，可用来探索构图、色调与空间层次。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seedream-4.0&utm_term=readme) |
| [`doubao-seedream-4.5`](models/doubao-seedream-4.5.md) | **人物造型延续**：豆包 Seedream 4.5 可用于围绕参考形象进行多场景图像创作。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seedream-4.5&utm_term=readme) |
| [`doubao-seedream-5-0-pro`](models/doubao-seedream-5-0-pro.md) | **商业视觉设计**：豆包 Seedream 5.0 Pro 面向图像创作，适合需要精细控制材质和光线的产品效果图。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seedream-5-0-pro&utm_term=readme) |
| [`doubao-seedream-5.0-lite`](models/doubao-seedream-5.0-lite.md) | **电商图批量草稿**：豆包 Seedream 5.0 Lite 适合在选定正式构图前测试多套商品图方向。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seedream-5.0-lite&utm_term=readme) |
| [`gpt-image-2.6-flare`](models/gpt-image-2.6-flare.md) | **细小文字与留白**：Flare 是独立图片路由。对照 Sunburst 生成海报时，应固定文字内容与留白比例，分别记录拼写和布局偏差。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-image-2.6-flare&utm_term=readme) |
| [`gpt-image-2.6-sunburst`](models/gpt-image-2.6-sunburst.md) | **产品材质对照**：Sunburst 可通过图片生成协议试用。把相同需求交给不同路线，检查高光过曝、材质混淆和主体数量。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gpt-image-2.6-sunburst&utm_term=readme) |

<a name="video"></a>

## 视频生成（8）

先用短片验证主体与运动轨迹，再决定是否延长。比较时保持时长、分辨率和素材一致，并区分原生输出与放大输出。

| 模型 ID | 模型简介与适用场景 | 接入 |
| --- | --- | --- |
| [`grok-imagine-video`](models/grok-imagine-video.md) | **视频编辑与续写**：Grok Imagine Video 的目录配置上限为 720p，并列出参考图、编辑与视频续写用途。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-imagine-video&utm_term=readme) |
| [`grok-imagine-video-1.5`](models/grok-imagine-video-1.5.md) | **高清图生视频**：Grok Imagine Video 1.5 的目录说明标注原生 1080p，可结合参考素材测试运动细节。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-imagine-video-1.5&utm_term=readme) |
| [`grok-imagine-video-1.5-lite`](models/grok-imagine-video-1.5-lite.md) | **单图视频预演**：Grok Imagine Video 1.5 Lite 支持单图起稿。目录说明其 1080p 来自 720p 放大，适合与原生输出对照。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=grok-imagine-video-1.5-lite&utm_term=readme) |
| [`doubao-seedance-2-5-260628`](models/doubao-seedance-2-5-260628.md) | **长镜头版本测试**：豆包 Seedance 2.5 的日期标识列出最长 30 秒的时长选项。它与短名称的接口记录不同，接入前要确认路由。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=doubao-seedance-2-5-260628&utm_term=readme) |
| [`seedance2.0`](models/seedance2.0.md) | **音画同步短片**：Seedance 2.0 可结合多种参考素材进行短片创作。目录给出的可选时长为 4 至 15 秒。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=seedance2.0&utm_term=readme) |
| [`seedance2.0fast`](models/seedance2.0fast.md) | **动作预演**：Seedance 2.0 Fast 适合快速试拍，目录列出 480p 和 720p，可先用短镜头确认运动路线。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=seedance2.0fast&utm_term=readme) |
| [`seedance2.0mini`](models/seedance2.0mini.md) | **批量分镜草稿**：Seedance 2.0 Mini 面向轻量视频创作，适合用一组短片筛选最终分镜。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=seedance2.0mini&utm_term=readme) |
| [`seedance2.5`](models/seedance2.5.md) | **长镜头叙事**：Seedance 2.5 的目录时长上限为 30 秒，适合尝试较长的连续运动或多段动作。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=seedance2.5&utm_term=readme) |

<a name="audio"></a>

## 语音合成与转写（4）

需要把文稿读出来选 TTS，需要把录音变成文字选 ASR。用含数字、专有名词和自然停顿的样本，分别检查读音或转写错误。

| 模型 ID | 模型简介与适用场景 | 接入 |
| --- | --- | --- |
| [`deepseek-asr`](models/deepseek-asr.md) | **录音转文字**：DeepSeek ASR 用于将录音转成文字。目录提及 PCM WAV 与 Ogg Opus，接入时应核对音频编码。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-asr&utm_term=readme) |
| [`deepseek-tts`](models/deepseek-tts.md) | **多语种语音合成**：DeepSeek TTS 把文字转换为音频，适合普通话、粤语与英语播报。与 ASR 的输入输出方向相反。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-tts&utm_term=readme) |
| [`gemini-3.1-flash-tts-preview`](models/gemini-3.1-flash-tts-preview.md) | **旁白合成**：Gemini 3.1 Flash TTS Preview 是语音生成预览标识。它与普通 Flash 的文本输出用途不同。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=gemini-3.1-flash-tts-preview&utm_term=readme) |
| [`qwen3-tts-flash`](models/qwen3-tts-flash.md) | **多语言播报**：Qwen3 TTS Flash 用于文本转语音。短通知中的地名、数字和中英文切换适合作为试听样本。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=qwen3-tts-flash&utm_term=readme) |

<a name="tools"></a>

## 搜索与文档识别（3）

只有关键词时用 Search 找候选网页，有确切网址时用 Fetch 读取正文，扫描件或图片则用 OCR。保留原始链接或页码，方便回查。

| 模型 ID | 模型简介与适用场景 | 接入 |
| --- | --- | --- |
| [`deepseek-fetch`](models/deepseek-fetch.md) | **网页正文提取**：DeepSeek Fetch 接受已知网页地址，返回标题和 Markdown 正文。它适合获取指定页面，并不负责发现链接。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-fetch&utm_term=readme) |
| [`deepseek-ocr`](models/deepseek-ocr.md) | **版面文字识别**：DeepSeek OCR 可从文档或图片中提取文字与布局信息，适合扫描资料入库前的内容还原。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-ocr&utm_term=readme) |
| [`deepseek-search`](models/deepseek-search.md) | **网页检索**：DeepSeek Search 根据检索词返回候选网页及摘要，适合先找出处，再按链接提取原文。 | [ModbAPI ↗](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=deepseek-search&utm_term=readme) |
