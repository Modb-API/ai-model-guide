# 维护与发布

目录以 2026-12-13 的 ModbAPI 模型记录为初始资料。147 行中，去掉 2 行已删除记录、合并 4 行重复标识，得到 141 个可区分的模型与服务 ID。重名时以最后一条未删除记录为准。不同标点或大小写的名称不要自动替换。`category` 是编辑选定的主要试用场景；它不代表能力上限。技术字段缺失时留空，不从模型名称推测路径或价格。参考链接来自原始记录，并不表示已独立核实。

## 直接公开仓库

`README.md` 按任务列出全部模型和简介，`models/` 里的 Markdown 详情可从 GitHub 直接阅读。两者都不依赖网站或脚本。公开后可以在仓库 About 填写简介「AI 模型选型与 API 指南，按任务比较大语言模型、图像、视频与语音服务，附模型 ID、接口路径和试用题」。

## 可选：发布静态网页

双击 `docs/index.html` 即可离线浏览、筛选和对比。所有网页、样式、脚本与公开数据都在 `docs/`，可将这个目录直接交给静态托管服务。正文和链接无需执行 JavaScript 即可读取。

在 Settings → Pages 选择 GitHub Actions。`.github/workflows/catalog.yml` 在 main 推送时重新构建和发布；每天上海时间 09:23 计划核对公开目录，也可手工执行。仅变动时新增每日快照；同一天保留首份，定时执行无变化不提交也不重复发布。数据源与字段见 [说明](docs/data-dictionary.txt)。

超过 10% 的 ID 消失、超过 25% 的有效价格丢失、规模增长超过 50% 或格式异常时保留上次发布并报告失败。检查数据源后再人工处理。`data/pending.json` 由构建生成，按待审 ID 在 `data/models.json` 编写试用题、核实路径并重新构建。历史价格缺失不补零。`data/tools.json` 是配套工具清单。

确定正式网址后，把下面示例地址替换为实际站点根地址（包含项目路径），在仓库根目录运行：

```sh
python3 build.py --base https://example.org/ai-model-guide/
python3 check.py
```

提交 `site-url.txt`、`README.md` 和 `docs/` 的更新。此后生成器沿用保存的网址，生成规范网址、分享链接、`sitemap.xml` 和绝对地址版 `llms.txt`。没有正式网址时使用相对链接，不发布占位站点地图。

## 更新模型

维护脚本仅供编辑使用，要求 Python 3.9 或更高版本。修改 `data/models.json` 中的快照日期、标识、简介和试用任务，再运行：

```sh
python3 build.py
python3 check.py
```

删除模型时一并移除旧 Markdown 和 HTML，检查首页精选链接。将更新后的数据、`README.md`、`models/` 和 `docs/` 一起提交。请只提交公开资料。

## 增量维护

首次与公开目录对照时补入 12 个额外 ID，得到 153 个模型与服务记录，其中 100 个在本次公开目录，53 个只保留历史信息。公开列表来自 https://modbapi.com/edge-api/pricing ，不含任何用户或分组私有数据。

下一次更新时，将公开数据数组按日期保存到 `data/history/YYYY-MM-DD.json`，只保留 `model_name`、`model_type`、`quota_type`、`supported_endpoint_types`、`official_input_price_usd`、`official_output_price_usd`。不要覆盖旧日期。为新增项写独立试用题，更新 `data/models.json`，修改 `data/tutorials.txt`（每行：标识、标题、模型标识列表、导语、准备、执行、判读，以竖线分隔），运行构建和检查。价格变化只对比相邻快照都有有效报价的同一 ID。详情见 [评估方法](BENCHMARK.md)。

## 实战教程

在 `data/workshops.txt` 按专题维护，专题行写 `@名称|工具ID列表`，内容行写 `短名|标题|模型ID列表|导语|练习材料|准备样本|执行对照|判读结果`。列表用空格分隔，模型链接使用小写文件名，练习材料内用 `\n` 表示换行。保留 `data/tutorials.txt` 中已有对比教程的短名和网址。

每篇需提供可复现输入、可观察的判断条件和异常排查方法。模拟数据不代表线上实测。执行 `python3 -B build.py` 和 `python3 -B check.py`，连同生成的索引、Markdown 和静态页一起提交。
