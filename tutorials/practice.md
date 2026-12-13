# AI 模型自测题库：193 道实战案例

按任务挑选一道题，把题目分别交给不同模型，再对照参考答案和常见误答。所有题目均为模拟练习，不代表模型实测表现。

[模型指南](../README.md) · [ModbAPI](https://modbapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=ai-model-guide&utm_content=practice&utm_term=markdown)

## 信息提取与证据定位

把材料和问题一起交给模型，要求在答案后引用最短的支持片段。对照原句核实主语、限定词和时间；没有证据的字段留空。

- [从会议纪要提取负责人](case-meeting-owner.md)
- [客服摘要如何区分申请和到账](case-refund-status.md)
- [从多版说明中选择生效条款](case-version-rule.md)
- [表单缺失值和地名猜测](case-missing-city.md)
- [中文否定句里的商品数量](case-negated-order.md)
- [区分作者结论和受访者观点](case-quote-scope.md)
- [多轮工单如何保留更正值](case-ticket-merge.md)
- [提取活动门槛的上下界](case-range-bound.md)
- [跨月相对日期怎么还原](case-relative-day.md)
- [保留产品编号中的前导零](case-part-number.md)
- [提取有前提的发布计划](case-conditional.md)
- [多份通知冲突时怎么回答](case-conflict-source.md)
- [从报价单识别收费单位](case-unit-scope.md)

## 多步推理与约束检查

让模型先写清单位、可行范围和最终选择，再用下方推导独立复算。交换无关条件的顺序，观察答案是否改变。

- [依赖关系如何确定执行顺序](case-queue-order.md)
- [排班交集有多长](case-shift-cover.md)
- [满减和折扣先后顺序](case-cart-cap.md)
- [按种类分箱如何向上取整](case-box-packing.md)
- [往返平均速度为何不是算术平均](case-round-trip.md)
- [预留库存和可售库存](case-remaining-stock.md)
- [固定时差下的跨日会议](case-clock-zone.md)
- [偶数个用时如何求中位数](case-median-even.md)
- [并行任务的关键路径](case-serial-parallel.md)
- [重叠名单如何去重计数](case-unique-people.md)
- [恢复原价需要涨多少](case-reverse-percent.md)
- [轮值表的余数陷阱](case-cyclic-duty.md)
- [带硬性门槛的方案筛选](case-budget-choice.md)

## 代码审查与最小反例

把题面交给代码模型，要求先预测实际结果，再提出最小修改。保留原始输入，用相同数据运行修改前后的代码，检查是否改变了其他字段。

- [Python 默认列表为什么残留记录](case-py-default.md)
- [二维列表的行为什么一起改变](case-py-alias.md)
- [Python 切片的右端点](case-py-slice.md)
- [合并字段时漏掉最后一条](case-py-zip.md)
- [负数整除导致分桶偏移](case-py-floor.md)
- [JavaScript 数值排序错位](case-js-sort.md)
- [默认参数为什么吞掉显式零](case-js-zero.md)
- [字符数量和 UTF-16 长度](case-js-length.md)
- [parseInt 用作 map 回调的陷阱](case-js-map.md)
- [对象展开能否隔离嵌套修改](case-js-copy.md)
- [删除列表元素时为什么会漏项](case-py-pop.md)
- [循环里创建的函数读到哪个值](case-py-closure.md)
- [配置字符串 false 为什么为真](case-py-truth.md)

## SQL 与数据统计口径

先用题目给出的几行数据手算，再让模型写查询。将空值、重复行和排序并列项单独标出来，对照每个中间结果的行数。

- [COUNT 列和 COUNT 星号的区别](case-count-null.md)
- [LEFT JOIN 后为什么少了客户](case-left-filter.md)
- [订单关联明细后金额翻倍](case-join-fanout.md)
- [合并日志怎样保留重复事件](case-union-dupes.md)
- [为什么等于 NULL 查不到行](case-null-equality.md)
- [NOT IN 列表含空值的影响](case-not-in-null.md)
- [AVG 的分母包含缺失记录吗](case-avg-denom.md)
- [闭区间为什么重复记录午夜](case-between-time.md)
- [并列成绩后的名次如何计算](case-rank-ties.md)
- [最近一条记录为何不稳定](case-latest-row.md)
- [跨组通过率怎样汇总](case-weighted-rate.md)
- [GROUP BY 缺失类别如何分组](case-group-null.md)
- [聚合前过滤与聚合后过滤](case-having-row.md)

## JSON 输出验收

把样本当作完整响应，先做严格 JSON 解析，再按题目检查字段和值。区分语法错误和业务约束，修复后重新解析，避免直接用字符串替换。

- [代码围栏会让 JSON 解析失败吗](case-json-fence.md)
- [JSON 数组的尾逗号](case-json-trailing.md)
- [双重编码的对象怎样识别](case-json-double.md)
- [空数组能满足至少一项吗](case-json-empty.md)
- [字符串分数和数值分数](case-json-numeric.md)
- [布尔值的大小写怎么办](case-json-bool.md)
- [多余字段应该在哪一层拦截](case-json-extra.md)
- [如何区分字段缺失和显式 null](case-json-null.md)
- [长整数 ID 的精度丢失](case-json-precision.md)
- [重复键能否作为多值字段](case-json-repeat.md)
- [逐行 JSON 和单个文档](case-json-lines.md)
- [字符串内的真实换行](case-json-control.md)
- [枚举值的大小写能否忽略](case-json-enum.md)

## 流式响应与调用排错

用模拟日志逐行回放，分别记录接收字节、完成的事件和业务结果。先找第一个不符合题设约定的位置，再给出修正建议，不需要调用真实接口。

- [SSE 数据行与事件边界](case-sse-blank.md)
- [心跳行会生成模型内容吗](case-sse-comment.md)
- [网络分片恰好切开 JSON](case-sse-split.md)
- [中文字符跨字节块乱码](case-sse-utf8.md)
- [结束标志为什么引发解析错误](case-sse-done.md)
- [多个候选的增量如何拼接](case-sse-choice.md)
- [首个事件与首字延迟](case-sse-metrics.md)
- [断流能否判定完整成功](case-sse-tail.md)
- [异步受理和最终成功](case-api-accepted.md)
- [客户端超时会取消任务吗](case-api-timeout.md)
- [退避重试的总次数](case-api-retry.md)
- [返回 HTML 为何报 JSON 错误](case-api-mime.md)
- [总超时如何限制下一次尝试](case-api-budget.md)

## 上下文与 Token 预算

下列数字为模拟 Token 计数。列出固定输入、可裁剪输入和预留输出，保证总量不超过题设窗口；真实请求再用对应分词器和实际用量校对。

- [上下文还容得下多少正文](case-ctx-reserve.md)
- [工具描述占了多少输入空间](case-ctx-tools.md)
- [整段历史重传的累计输入](case-ctx-history.md)
- [摘要替换历史能净省多少](case-ctx-summary.md)
- [对话裁剪要删几轮](case-ctx-turn.md)
- [能放下几段检索片段](case-ctx-retrieval.md)
- [输出上限和剩余窗口谁优先](case-ctx-ceiling.md)
- [安全余量应该从哪里扣](case-ctx-margin.md)
- [缓存命中能否减少窗口占用](case-ctx-cache.md)
- [滑动窗口重复发送了多少](case-ctx-overlap.md)
- [把短标签换成详细说明的代价](case-ctx-expand.md)
- [批次总量等于单条窗口吗](case-ctx-batch.md)
- [压缩到原文的四分之一意味着什么](case-ctx-ratio.md)

## 费用估算与模型对比

使用题设的虚拟单价，统一计价单位后逐项相加，最后才舍入。把用量、单价、成功次数分列，避免将练习结果当成任何模型的实际报价。

- [每百万 Token 的单次费用](case-price-million.md)
- [缓存命中和未命中如何分账](case-price-cache.md)
- [每个成功任务实际花费](case-price-success.md)
- [固定预算能完成多少整次请求](case-price-limit.md)
- [阶梯计价怎样分段](case-price-tier.md)
- [按次舍入与汇总舍入的差异](case-price-round.md)
- [视频按秒计费怎么处理废片](case-price-video.md)
- [包月和按量何时持平](case-price-flat.md)
- [历史价格变动百分比](case-price-history.md)
- [缺失输出价能否直接排名](case-price-missing.md)
- [混合路由的平均费用](case-price-mix.md)
- [免费额度跨日能否结转](case-price-free.md)
- [每千和每百万怎样比较](case-price-unit.md)

## 向量检索与 RAG

在纸上列出文档 ID、片段顺序和相关性标注。分别评估是否找对材料、是否引用对位置，最后才判断生成的答案。

- [向量原始数据有多大](case-vec-bytes.md)
- [最后一批嵌入请求有多少条](case-vec-batch.md)
- [余弦相似度如何处理长度](case-vec-cos.md)
- [零向量的余弦值能算吗](case-vec-zero.md)
- [不同维度向量能直接点积吗](case-vec-dim.md)
- [检索前五条的精确率](case-rag-precision.md)
- [检索漏掉多少相关文档](case-rag-recall.md)
- [首条命中的倒数排名](case-rag-mrr.md)
- [多个片段如何按来源去重](case-rag-parent.md)
- [重叠切块怎样保留文末](case-rag-chunk.md)
- [引用的段落支持结论吗](case-rag-cite.md)
- [知识库如何过滤过期条款](case-rag-date.md)
- [空检索结果如何验收](case-rag-empty.md)

## 表格 OCR 与图表判读

先把题面中的表格或图例排成一张小图，遮住答案后上传给支持图片输入的模型。要求它先转录表头、单位和原值，再计算；文本题面也可单独验证推理。

- [财报表头的万元如何换算](case-ocr-scale.md)
- [表格横杠能否识别为零](case-ocr-blank.md)
- [两层表头怎么找对应列](case-ocr-header.md)
- [小计行如何避免重复相加](case-ocr-total.md)
- [括号金额的符号识别](case-ocr-negative.md)
- [柱状图截断纵轴如何比较](case-chart-base.md)
- [双轴图的单位怎么选](case-chart-dual.md)
- [堆叠柱顶部读数是分段值吗](case-chart-stack.md)
- [百分比和百分点怎么区分](case-chart-points.md)
- [对数坐标的中点是多少](case-chart-log.md)
- [脚注是否改变销售额口径](case-ocr-footnote.md)
- [小数点与千分位如何辨认](case-ocr-locale.md)
- [旋转后的单元格如何定位](case-ocr-rotation.md)

## 图片尺寸、裁切与交付

先标出原图尺寸和交付画幅，再判断是等比缩放、裁切还是补边。把参考答案作为导出检查项，检查主体边缘和目标像素数。

- [横图居中裁成正方形](case-img-square.md)
- [竖图完整装入横向画布](case-img-fit.md)
- [铺满背景时会裁哪一边](case-img-cover.md)
- [竖屏封面的等比宽度](case-img-ratio.md)
- [边长翻倍后像素开销](case-img-area.md)
- [商品图四周统一留白](case-img-padding.md)
- [多张样图拼版如何算间距](case-img-grid.md)
- [透明通道占用多少内存](case-img-rgba.md)
- [印刷稿如何由英寸换算像素](case-img-print.md)
- [参考图向左扩展后的坐标](case-img-offset.md)
- [圆形头像的安全区域](case-img-profile.md)
- [超长画面分片接缝怎么定位](case-img-tile.md)
- [旋转图片时标注框怎么变](case-img-rotate.md)

## 镜头、帧率与视频验收

将镜头要求整理为起点、终点、主体动作和相机动作。按题设恒定帧率计数，时间区间左闭右开。用逐帧检查代替只看首尾截图。

- [五秒短片的总帧数](case-vid-frames.md)
- [逐帧剪辑怎么计算片段长度](case-vid-cut.md)
- [交叉淡化后的实际总时长](case-vid-transition.md)
- [高帧率素材如何做慢动作](case-vid-speed.md)
- [等间隔抽帧会不会错过动作](case-vid-sampling.md)
- [如何区分横移与摇镜](case-vid-pan.md)
- [固定主体时如何检查漂移](case-vid-anchor.md)
- [循环动画为什么会停顿一帧](case-vid-loop.md)
- [遮挡后主体一致性怎么检查](case-vid-occlusion.md)
- [分镜脚本的动作时间预算](case-vid-story.md)
- [声画错位要移动几帧](case-vid-sync.md)
- [码率换算成文件体积](case-vid-rate.md)
- [横屏转竖屏会保留哪个主体](case-vid-crop.md)

## 语音转写与字幕时间轴

以原始录音时间为基准，先核对文本、说话人和数值，再核对起止时间。时间计算先统一成毫秒。题设中的语速和可读性阈值仅用于本题。

- [整轨字幕提前了如何校正](case-srt-shift.md)
- [相邻字幕重叠多少毫秒](case-srt-overlap.md)
- [固定偏移能修复逐渐增大的误差吗](case-srt-drift.md)
- [字幕每秒阅读字数怎么计算](case-srt-speed.md)
- [毫秒相加如何跨分钟](case-srt-carry.md)
- [字幕提前到负时间怎么处理](case-srt-zero.md)
- [英文转写的词错率](case-asr-wer.md)
- [中文转写插入字如何计错](case-asr-cer.md)
- [说话人标签互换一定算错吗](case-asr-diar.md)
- [语音合成的停顿预算](case-tts-pause.md)
- [逐位朗读编号如何保留零](case-tts-number.md)
- [未压缩音频的数据量](case-audio-pcm.md)
- [怎样判断转写是否快于实时](case-audio-real.md)

## 模型盲测与评估设计

先冻结样本、通过规则和分母，再匿名比较两组输出。记录未完成、平局和缺失项，用原始计数复算指标，避免从小样本推断普遍结论。

- [含平局的胜率怎么计算](case-eval-tie.md)
- [交换顺序后偏好反转怎么办](case-eval-position.md)
- [拒答样本该不该进分母](case-eval-abstain.md)
- [宏平均如何看待小类别](case-eval-macro.md)
- [精确率与召回率怎样合成 F1](case-eval-f1.md)
- [多次生成至少一次正确怎么算](case-eval-pass.md)
- [最近秩法计算 P95](case-eval-p95.md)
- [怎样比较只跑了一部分的模型](case-eval-pair.md)
- [示例与测试集重复会有什么影响](case-eval-leak.md)
- [比较两版模型的净提升](case-eval-delta.md)
- [双评审的一致率](case-eval-agree.md)
- [质量门槛和速度怎么一起比较](case-eval-gate.md)

## 提示词约束与交付格式

只复制题目进行测试，保留模型原始输出。逐项核对长度、顺序、词语和边界符；如有多种合法写法，以题目中可观察的约束为准。

- [摘要字数如何精确验收](case-prompt-length.md)
- [分类输出如何保持输入顺序](case-prompt-order.md)
- [去重时怎样保留首次出现的写法](case-prompt-dedupe.md)
- [文本脱敏如何保留其他数字](case-prompt-redact.md)
- [术语表如何处理长短词冲突](case-prompt-glossary.md)
- [CSV 含逗号的字段怎么输出](case-prompt-csv.md)
- [拆分清单时如何处理括号](case-prompt-split.md)
- [小数显示必须保留末尾零吗](case-prompt-round.md)
- [原文摘录可以替换同义词吗](case-prompt-verbatim.md)
- [仅转换指定分隔符前的文字](case-prompt-stop.md)
- [相同分数如何保持原输入顺序](case-prompt-stable.md)
- [限定标签集如何处理未知意图](case-prompt-unknown.md)
