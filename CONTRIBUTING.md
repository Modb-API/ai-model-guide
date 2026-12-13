# 维护与发布

目录以 2026-12-13 的 ModbAPI 模型记录为初始资料。147 行中，去掉 2 行已删除记录、合并 4 行重复标识，得到 141 个可区分的模型与服务 ID。重名时以最后一条未删除记录为准。不同标点或大小写的名称不要自动替换。`category` 是编辑选定的主要试用场景；它不代表能力上限。技术字段缺失时留空，不从模型名称推测路径或价格。参考链接来自原始记录，并不表示已独立核实。

## 更新内容

编辑 `data/models.json`，更新快照日期、模型标识、简要介绍和可验证的试用任务。不要上传 SQL、数据库配置、私有请求或密钥。删除条目时一并移除对应的旧 Markdown 与本地 HTML，检查 README 中的精选链接。

只需 Python 3.9 或更高版本，无需第三方依赖。在仓库根目录执行：

```sh
python3 build.py
python3 check.py
python3 -m http.server 8000 --directory site --bind 127.0.0.1
```

访问 `http://localhost:8000/`，或直接打开 `site/index.html`。提交数据、生成的 `README.md` 和 `models/`，不要提交本地 `site/`。自托管可执行 `python3 build.py --base https://example.org/ai-model-guide/`，然后发布 `site/` 的内容。

## GitHub Pages 首次发布

1. 在目标账号下新建空的公开仓库 `ai-model-guide`。把下列命令中的 `OWNER` 换成账号或组织名，在本地项目根目录执行：

   ```sh
   git remote add origin https://github.com/OWNER/ai-model-guide.git
   git push -u origin main
   ```

2. 在仓库 Settings → Pages → Build and deployment 将 Source 设为 GitHub Actions。初次推送时若未启用 Pages，在 Actions 中重新运行 `Check and publish model guide`。工作流按实际 Pages 地址生成 canonical、分享卡片元信息、站点地图及文本索引。
3. 在 About 填入部署后的站点地址。简介可用「AI 模型选型与 API 指南：按任务对比 GPT、Claude、Gemini、DeepSeek 等模型，附图像、视频、编程和语音试用题」。Topics 可用 `ai-models`、`llm`、`model-comparison`、`multimodal`、`image-generation`、`video-generation`、`chinese`。
4. 打开站点首页和一个模型页，核对分享地址、模型 ID 与来源链接。验证站点所有权后，在 Google Search Console、Bing Webmaster Tools 提交站点下的 `sitemap.xml`。项目子路径的 `robots.txt` 不能代替域名根目录的规则。
5. 后续按搜索词补充真实用例和可复现对比，记录日期、输入、参数、费用与局限。`llms.txt` 是便于读取的文本目录，不是排名保证。站点可发现性与引流分开看：前者看收录和点击，后者在 ModbAPI 侧按 `utm_source=github` 统计。

参考：[GitHub Pages 自定义工作流](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) · [Google 生成式搜索指南](https://developers.google.com/search/docs/appearance/ai-features)
