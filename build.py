"""Generate the GitHub handbook and a self-contained Pages site. Python 3.9+."""
import argparse
from editions import ENGLISH, publish_editions
from practice import CASE_TOOLS, COUNT, browse, publish_exercises
from recipes import TUTORIALS, TOPIC, SAMPLES, LIVE, recipe, referral, export_tables, DATE
from resources import TOOLS, tool_md, tool_html, selection, export_resources
import json
import re
import shutil
from html import escape as esc
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'docs'
SITE_URL = ROOT / 'site-url.txt'
CTA = 'https://modbapi.com/zh/?utm_source=github'
DATA = json.loads((ROOT / 'data/models.json').read_text(encoding='utf-8'))
MODELS = DATA['models']
LISTED = len(set(LIVE) & {m['id'] for m in MODELS})
BY_SLUG = {m['id'].lower():m['category'] for m in MODELS}
KIND = {
    'chat': ('对话与推理', '先用有标准答案的短问题做基线，再加入冲突信息或跨文档约束。分别记录正确率、响应时间和每次成功任务的费用。'),
    'code': ('编程与代码审查', '补全、审查与跨文件重构需要不同的验证方式。用同一份代码和测试集，比较通过的用例、意外改动和需要人工返工的地方。'),
    'vision': ('图文与视频理解', '输入图片或视频，目标是得到文字答案。用一份人工标注的材料，检查细节、时间点与引用位置；需要输出新图片时请查看图像生成。'),
    'image': ('图像生成与编辑', '文生图看构图和文字，参考图编辑还要检查没被要求修改的区域。先确定画幅和参考图数量，再用同一张原图比较。'),
    'video': ('视频生成', '先用短片验证主体与运动轨迹，再决定是否延长。比较时保持时长、分辨率和素材一致，并区分原生输出与放大输出。'),
    'audio': ('语音合成与转写', '需要把文稿读出来选 TTS，需要把录音变成文字选 ASR。用含数字、专有名词和自然停顿的样本，分别检查读音或转写错误。'),
    'tools': ('搜索与文档识别', '只有关键词时用 Search 找候选网页，有确切网址时用 Fetch 读取正文，扫描件或图片则用 OCR。保留原始链接或页码，方便回查。'),
}
LABEL = {'text':'文本', 'image':'图片', 'video':'视频', 'audio':'音频', 'file':'文件'}
NOTICE = ('资料来自 ModbAPI 模型目录快照，包含渠道别名和工具。分类按示例任务划分，试用题未实测。'
          '接口为目录记录，可能是上游路径；可用性、参数和费用请在接入前核对。')


def slug(m):
    return m['id'].lower()


def specs(m):
    info = {'任务': KIND[m['category']][0]}
    for key, label in [('input','输入'), ('output','输出'), ('resolutions','分辨率'), ('ratios','画幅')]:
        if m.get(key):
            info[label] = '、'.join(LABEL.get(x,x) for x in m[key])
    if m.get('durations'):
        d = m['durations']
        span = f'{min(d)}–{max(d)}' if d == list(range(min(d),max(d)+1)) else '、'.join(map(str,d))
        info['时长'] = span + ' 秒'
    if m.get('max_attachments'):
        info['附件上限'] = str(m['max_attachments']) + ' 个'
    return info


def related(m):
    tokens = set(re.split('[-_.]', slug(m)))
    def rank(x):
        shared = len(tokens.intersection(re.split('[-_.]', slug(x))))
        return (bool(m['paths'] and m['paths']==x['paths'] and ':generateContent' in m['paths'][0]),
                x['category']==m['category'], x['series']==m['series'], shared)
    return sorted((x for x in MODELS if x!=m and x['id'] in LIVE), key=rank, reverse=True)[:3]


def put(file, text):
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(text.rstrip()+'\n',encoding='utf-8')


def markdown(base):
    intro = f'''# AI 模型选型与 API 指南 · AI Model Guide

按任务对比 GPT、Claude、Gemini、DeepSeek、Kimi、通义千问 Qwen、Grok、智谱 GLM、豆包、MiniMax 和小米 MiMo。收录 **{len(MODELS)} 个模型与服务标识**，更新于 {DATE}。

用 `Ctrl + F` 或 `⌘ + F` 搜索模型名或任务，例如「代码审查」「图生视频」「语音合成」。点击模型 ID 可查看接口路径、试用题和验收方法。

[在 ModbAPI 查看可用模型与价格 ↗]({CTA}) · [JSON 数据](data/models.json) · [维护与发布](CONTRIBUTING.md)

[在线指南]({base}) · [工具箱](https://kit.modbapi.com/) · [模型运行观察](OBSERVATIONS.md) · [English workshops](README.en.md)

[模型自测题库：{COUNT} 道案例与解析](tutorials/practice.md)

## 从一个任务开始

| 想解决的问题 | 从这里开始 | 怎么判断结果 |
| --- | --- | --- |
| 给已有图片换背景 | [Nano Banana 2](models/nano-banana-2.md) / [GPT Image 2](models/gpt-image-2.md) | 比较背景变化和主体边缘，检查未指定区域是否被修改 |
| 用单图做 1080p 短片 | [Grok Imagine 1.5](models/grok-imagine-video-1.5.md) / [Lite](models/grok-imagine-video-1.5-lite.md) | 区分原生与放大，检查纹理闪烁 |
| 让 AI 检查代码改动 | [Codex Auto Review](models/codex-auto-review.md) / [Kimi Code](models/kimi-k2.7-code.md) | 看能否给出可复现的失败用例 |
| 从文章中查证观点 | [Search](models/deepseek-search.md) → [Fetch](models/deepseek-fetch.md) | 按关键词找出处，再回到原文核对引句 |
| 处理录音或文稿 | [ASR 转写](models/deepseek-asr.md) / [TTS 合成](models/deepseek-tts.md) | 对照原稿检查数字、专名和分句 |

{NOTICE}

'''
    intro += '\n[English](README.en.md) · [数据说明](docs/data-dictionary.txt) · [目录变化](docs/changes.json) · [全文](docs/llms-full.txt)\n' + tool_md(TOOLS) + '\n\n'
    if base:
        intro = intro.replace('[JSON 数据]', f'[在线筛选与对比]({base}) · [JSON 数据]')
    intro += f"已编写条目中，公开目录列出 {LISTED} 项，另有 {len(MODELS)-LISTED} 条历史记录。\n\n[能力与协议表](docs/capabilities.csv) · [价格记录](docs/prices.csv) · [如何记录延迟、质量与费用](BENCHMARK.md)\n\n## 实战教程与选型对比\n\n"
    intro += f'共 {len(TUTORIALS)} 篇。练习所用数据和预期结果仅供复现，模型链接用于选择试验对象。\n'
    current_topic = None
    for key, title, ids, lead, steps in TUTORIALS:
        if TOPIC[key] != current_topic:
            current_topic = TOPIC[key]
            intro += f'\n### {current_topic}\n\n'
        intro += f'- [{title}](tutorials/{key}.md)\n'
        guide = f'[返回模型指南](../README.md)\n\n# {title}\n\n{lead}\n\n'
        if key in ENGLISH:
            guide += f'[English](en-{key}.md)\n\n'
        if key in SAMPLES:
            guide += f'## 练习材料\n\n```text\n{SAMPLES[key]}\n```\n\n'
        guide += '\n\n'.join(f'## {heading}\n\n{step}' for heading,step in zip(['准备样本','执行对照','判读结果'], steps))
        guide += '\n\n'+' · '.join(f'[{mid}](../models/{mid}.md)' for mid in ids)
        put(ROOT/'tutorials'/(key+'.md'), guide+tool_md(selection(BY_SLUG[ids[0]], ids, key))+f'\n\n[在 ModbAPI 核对可用性与价格]({referral(key,"tutorial")})')
    intro += '\n## 按任务查找模型\n\n'
    intro += ' · '.join(f'[{t}](#{k})' for k,(t,_) in KIND.items())+'\n'
    for key,(label,tip) in KIND.items():
        entries = [m for m in MODELS if m['category']==key]
        intro += f'\n<a name="{key}"></a>\n\n## {label}（{len(entries)}）\n\n{tip}\n\n| 模型 ID | 模型简介与适用场景 | 接入 |\n| --- | --- | --- |\n'
        for m in entries:
            name = m['id']
            intro += f'| [`{name}`](models/{slug(m)}.md) | **{m["topic"]}**：{m["summary"]} | [ModbAPI ↗]({referral(name,"readme")}) |\n'
            rows = '\n'.join(f'| {k} | {v} |' for k,v in specs(m).items())
            paths = '\n'.join(f'- `{p}`' for p in m['paths']) or '快照未注明路径，请先确认接入协议。'
            links = ' · '.join(f'[{x["id"]}]({slug(x)}.md)' for x in related(m))
            ref = f' · [快照附带的参考资料]({m["reference"]})' if m.get('reference') else ''
            status, rate, cmd, inspect = recipe(m)
            guides = ' · '.join(f'[{title}](../tutorials/{gid}.md)' for gid,title,ids,_,_ in TUTORIALS if slug(m) in ids)
            detail = f'[查看当前模型详情]({referral(name,"markdown",True)})' if name in LIVE else '历史记录'
            put(ROOT/'models'/f'{slug(m)}.md',f'''[模型指南](../README.md) / [{label}](../README.md#{key})

# {name}：{m['topic']}

{m['summary']}

[在 ModbAPI 核对 {name} 的可用性与价格 ↗]({referral(name,"markdown")}) · {detail}

## 怎么试用？

{m['trial']}

## API 接入信息

模型 ID：`{name}`

| 目录字段 | 记录值 |
| --- | --- |
{rows}

接口路径：

{paths}

## 如何接入和核算费用？

{status}

在本机设置 `MODB_API_KEY`。执行生成请求可能计费。以下是兼容接口示例，目录中的原生路径不能直接套用这份请求体。

```sh
{cmd}
```

{inspect}

{rate} [预算与实测方法](../BENCHMARK.md)

**验收建议**：{tip}

{guides}

**相关条目**：{links}
{tool_md(selection(key, [slug(m)]))}

[目录数据](../data/models.json) · {DATE}{ref}

{NOTICE}''')
    put(ROOT/'README.md', intro)


def cards(items):
    blocks=[]
    for m in items:
        mid, cat = slug(m), m['category']
        facts = {**specs(m), '试用方向':m['topic'], '选型说明':m['summary'], '接口':' / '.join(m['paths']) or '未注明'}
        attr = esc(json.dumps(facts, ensure_ascii=False))
        blocks.append(f'''<article data-facts="{attr}" data-id="{mid}" data-cat="{cat}" data-series="{esc(m['series'])}">
<small>{esc(m['series'])}　/　{KIND[cat][0]}</small>
<h3><a href="{mid}.html">{esc(m['id'])}</a></h3><b>{esc(m['topic'])}</b>
<p>{esc(m['summary'])}</p><div class="line"><a href="{mid}.html">查看试用题与接口 →</a>
<button hidden type="button" data-pick="{mid}" aria-pressed="false" aria-label="对比 {esc(m['id'])}">＋ 对比</button></div></article>''')
    return '<div class="grid">'+''.join(blocks)+'</div>'


def website(base):
    pages=[]
    export_tables(MODELS, OUT)
    groups = {}
    for k, title, *_ in TUTORIALS:
        groups.setdefault(TOPIC[k], []).append(f'<li><a href="guide-{k}.html">{esc(title)}</a></li>')
    guides = ''.join(f'<details><summary>{esc(topic)} · {len(rows)} 篇</summary><ul>{"".join(rows)}</ul></details>'
                     for topic, rows in groups.items())
    def page(file,title,desc,body,kind='CollectionPage'):
        url=base+file if base else (file or 'index.html')
        pages.append(url)
        stem = file.removesuffix('.html')
        items_for_page = TOOLS
        if stem in CASE_TOOLS:
            items_for_page = CASE_TOOLS[stem]
        elif stem in BY_SLUG:
            items_for_page = selection(BY_SLUG[stem], [stem])
        elif stem.startswith('task-'):
            items_for_page = selection(stem[5:])
        elif stem.startswith('guide-'):
            ids = next(ids for gid,_,ids,*_ in TUTORIALS if gid==stem[6:])
            items_for_page = selection(BY_SLUG[ids[0]], ids, stem[6:])
        en = stem.startswith('en-')
        if en:
            items_for_page = selection('chat', tutorial=stem[3:])
            body += '<h2>Related tools</h2>' + ''.join(f'<p><a href="{t["url"]}">{esc(t["en"])}</a></p>' for t in items_for_page)
        else:
            body += tool_html(items_for_page)
        schema={'@context':'https://schema.org','@type':kind,'name':title,'description':desc,
                'inLanguage':'en' if en else 'zh-CN'}
        address = ''
        if base:
            schema['url'] = url
            address = f'<link rel="canonical" href="{esc(url)}"><meta property="og:url" content="{esc(url)}">'
        if base and (en or (stem.startswith('guide-') and stem[6:] in ENGLISH)):
            pair = stem[3:] if en else stem[6:]
            address += f'<link rel="alternate" hreflang="zh-CN" href="{base}guide-{pair}.html"><link rel="alternate" hreflang="en" href="{base}en-{pair}.html">'
        if not file and base == 'https://guide.modbapi.com/':
            address += '\n<meta name="baidu-site-verification" content="codeva-mxOrP2vIYC" />'
        structured=json.dumps(schema,ensure_ascii=False).replace('<','\\u003c')
        put(OUT/(file or 'index.html'), f'''<!doctype html>
<html lang="{'en' if en else 'zh-CN'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | ModbAPI {'Model Guide' if en else '模型指南'}</title><meta name="description" content="{esc(desc)}">
{address}
<meta name="twitter:card" content="summary"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}">
<meta property="og:locale" content="{'en_US' if en else 'zh_CN'}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="{'article' if kind=='TechArticle' else 'website'}">
<link rel="stylesheet" href="guide.css"><script defer src="guide.js"></script>
<script type="application/ld+json">{structured}</script></head>
<body><header><a class="logo" href="index.html"><i aria-hidden="true">M</i> {'Model guide' if en else '模型指南'}</a>
<a class="action" href="{esc(referral(next((m['id'] for m in MODELS if slug(m)+'.html'==file),file or 'index'),'header'))}">{'Visit' if en else '访问'} ModbAPI ↗</a></header>
<main>{body}</main>{'<footer><a href="https://kit.modbapi.com/">Developer tools</a> · Examples are illustrative. API calls may incur charges.</footer>' if en else f"""<footer>ModbAPI　/　目录快照 {DATE}　 · 　<a href="models.json">JSON 数据</a>　 · 　<a href="llms.txt">文本索引</a> · <a href="data-dictionary.txt">字段说明</a> · <a href="changes.json">目录变化</a><p>{NOTICE}</p></footer>"""}</body></html>''')

    tabs = ''.join(f'<a href="task-{k}.html">{t}</a>' for k,(t,_) in KIND.items())
    english_links = ''.join(f'<li><a href="en-{k}.html">{esc(v[0])}</a></li>' for k,v in ENGLISH.items())
    for key in ['',*KIND]:
        items=[m for m in MODELS if not key or m['category']==key]
        series = ''.join(f'<option>{esc(s)}</option>' for s in sorted({m['series'] for m in items}))
        label,tip=KIND.get(key, ('AI 模型选型指南',f'按任务查找 {len(MODELS)} 个模型和服务，比较接口、输入输出与试用方法。'))
        heading = label+'模型怎么选' if key else label
        nav=tabs.replace(f'<a href="task-{key}.html"','<a aria-current="page" href="task-'+key+'.html"')
        current='' if key else 'aria-current="page"'
        page('task-'+key+'.html' if key else '', heading+' · API 与试用示例',tip,f'''
<section class="hero"><small>AI MODEL GUIDE　 /　 {DATE}</small><h1>{heading}</h1><p>{tip}</p></section>
<nav aria-label="按任务查看"><a {current} href="index.html">全部</a>{nav}</nav>
<nav><a href="observations.html">模型运行与成本观察</a><a href="https://kit.modbapi.com/">开发工具箱 ↗</a></nav>
<details lang="en" id="english"><summary>English workshops · {len(ENGLISH)}</summary><ul>{english_links}</ul></details>
{browse(key)}
<section id="tutorials"><h2>实战教程与选型对比 · {len(TUTORIALS)} 篇</h2><p>按专题展开。示例和预期结果用于练习，不代表实测成绩。</p>{guides}</section>
<p><a href="capabilities.csv">能力与协议表</a> · <a href="prices.csv">参考价历史</a> · <a href="https://github.com/Modb-API/ai-model-guide/blob/main/BENCHMARK.md">如何记录延迟、质量与费用</a></p>
<div id="filters" hidden><input type="search" placeholder="搜索模型 ID、系列或任务" aria-label="搜索模型"><select aria-label="按系列筛选"><option value="">全部系列</option>{series}</select><button id="clear">重置</button></div>
<section id="compare" hidden><div class="line"><h2>模型对比</h2><button id="cancel">清空对比</button></div><div class="scroll"></div></section>
<h2 id="count" aria-live="polite">{len(items)} 个条目</h2>{cards(items)}''')
    index=['# ModbAPI AI 模型指南',f'\n> {DATE} · {NOTICE}\n',f'[ModbAPI 接入入口]({CTA})',f'[模型数据]({base}models.json)']
    index.append('\n## 实战教程\n')
    for gid,title,ids,lead,steps in TUTORIALS:
        file='guide-'+gid+'.html'
        index.append(f'- [{title}]({base}{file}): {lead}')
        body=f'<nav><a href="index.html">全部模型</a></nav><h1>{esc(title)}</h1><p>{esc(lead)}</p>'
        if gid in ENGLISH:
            body += f'<p><a href="en-{gid}.html" lang="en">Read in English</a></p>'
        if gid in SAMPLES:
            body+=f'<h2>练习材料</h2><pre><code>{esc(SAMPLES[gid])}</code></pre>'
        for heading,step in zip(['准备样本','执行对照','判读结果'], steps):
            body+=f'<h2>{heading}</h2><p>{esc(step)}</p>'
        body+=f'<p><a href="{esc(referral(gid,"tutorial-web"))}">在 ModbAPI 核对可用性与价格 ↗</a></p>'
        page(file,title,lead,body+cards([m for m in MODELS if slug(m) in ids]),'TechArticle')
    for cat,(label,_) in KIND.items():
        index.append(f'\n## [{label}]({base}task-{cat}.html)\n')
        for m in MODELS:
            if m['category']!=cat: continue
            name=esc(m['id'])
            file=slug(m)+'.html'
            index.append(f'- [{name}]({base}{file}): {m["summary"]}')
            fields=''.join(f'<dt>{k}</dt><dd>{esc(v)}</dd>' for k,v in specs(m).items())
            paths=''.join(f'<code>{esc(p)}</code>' for p in m['paths']) or '快照未注明路径，请先确认接入协议。'
            ref=f'<a href="{esc(m["reference"])}">快照附带的参考资料 ↗</a>' if m.get('reference') else ''
            status, rate, cmd, inspect = recipe(m)
            detail = f'<a href="{esc(referral(m["id"],"web",True))}">查看当前模型详情 ↗</a>' if m['id'] in LIVE else '历史记录'
            further = ''.join(f'<p><a href="guide-{gid}.html">{esc(title)}</a></p>' for gid,title,ids,_,_ in TUTORIALS if slug(m) in ids)
            page(file, f'{m["id"]} API：{m["topic"]}',m['summary'],f'''
<nav><a href="index.html">全部模型</a> / <a href="task-{cat}.html">{label}</a> / {esc(m['series'])}</nav>
<section class="detail"><div><small>{esc(m['topic'])}</small><h1>{name}</h1><p>{esc(m['summary'])}</p>
<a class="action" href="{esc(referral(m['id'],'web'))}">在 ModbAPI 查看可用性与价格 ↗</a><p>{detail}</p>
<h2>怎么试用 {name}？</h2><blockquote>{esc(m['trial'])}</blockquote>{ref}</div>
<aside><h2>API 接入信息</h2><div class="line"><code id="model">{name}</code><button id="copy" hidden>复制 ID</button></div>
<dl>{fields}</dl><h3>目录接口路径</h3>{paths}<p>调用前请核对实际路由和参数。</p></aside></section>
<h2>如何接入 {name}？</h2><p>{esc(status)}</p>
<p>在本机设置 MODB_API_KEY。执行生成请求可能计费。示例使用兼容接口，不要直接替换为上游路径。</p>
<pre><code>{esc(cmd)}</code></pre><p>{esc(inspect)}</p><h2>如何估算费用和验收？</h2><p>{esc(rate)}</p><p>{esc(KIND[cat][1])}</p>{further}
<h2>相关条目</h2>{cards(related(m))}''','TechArticle')
    publish_exercises(page, put, index, base, KIND)
    workshops = publish_editions(page, put, index, base, OUT)
    put(OUT/'llms.txt','\n'.join(index))
    (OUT/'.nojekyll').touch()
    robots = 'User-agent: *\nAllow: /'
    if base:
        robots += f'\nSitemap: {base}sitemap.xml'
        sitemap='\n'.join(f'<url><loc>{esc(p)}</loc></url>' for p in pages)
        put(OUT/'sitemap.xml',f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sitemap}\n</urlset>')
    else:
        (OUT/'sitemap.xml').unlink(missing_ok=True)
    put(OUT/'robots.txt', robots)
    shutil.copyfile(ROOT/'data/models.json', OUT/'models.json')
    for asset in ['guide.css','guide.js']:
        shutil.copyfile(ROOT/'assets'/asset,OUT/asset)
    export_resources(MODELS, OUT, base, workshops)
    print(f'{len(MODELS)} entries, {len(pages)} static HTML pages', base)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--base', help='Save a public HTTPS site root for future builds')
    args=parser.parse_args()
    base = args.base if args.base is not None else (SITE_URL.read_text().strip() if SITE_URL.exists() else '')
    if base:
        base = base.rstrip('/')+'/'
        url=urlsplit(base)
        if url.scheme!='https' or not url.hostname or url.username or url.query or url.fragment:
            parser.error('Expected a public HTTPS URL including optional project path')
    ids=[slug(m) for m in MODELS]
    if len(set(ids))!=len(ids) or not all(re.fullmatch(r'[a-z0-9][a-z0-9._-]*',s) for s in ids):
        parser.error('Invalid or conflicting model ID')
    if args.base is not None:
        put(SITE_URL, base)
    markdown(base)
    website(base)
