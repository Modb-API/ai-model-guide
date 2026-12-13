"""Publish translated workshops and a dated, public service observation."""
from html import escape as esc
import json
from recipes import ROOT, TUTORIALS, referral

ENGLISH = {}
for line in (ROOT/'data/english.txt').read_text().splitlines():
    key, title, lead, sample, *steps = line.split('|')
    assert key not in ENGLISH and len(steps) == 3
    ENGLISH[key] = title, lead, sample.replace(r'\n','\n'), steps


def publish_editions(page, put, index, base, out):
    ids = {k: models for k, _, models, *_ in TUTORIALS}
    links = []
    index.append('\n## English workshops\n')
    for key, (title, lead, sample, steps) in ENGLISH.items():
        link = referral(key,'tutorial-en')
        file = f'en-{key}.html'
        index.append(f'- [{title}]({base}{file}): {lead}')
        links.append(f'- [{title}](tutorials/en-{key}.md)')
        md = f'# {title}\n\n[All workshops](../README.en.md) · [中文]({key}.md)\n\n{lead}\n\n```text\n{sample}\n```\n'
        body = f'<nav><a href="index.html">Model guide</a><a href="guide-{key}.html" lang="zh-CN">中文</a></nav><h1>{esc(title)}</h1><p>{esc(lead)}</p><pre><code>{esc(sample)}</code></pre>'
        for h, step in zip(['Set up','Run the comparison','Check the result'], steps):
            md += f'\n## {h}\n\n{step}\n'
            body += f'<h2>{h}</h2><p>{esc(step)}</p>'
        md += '\n'+' · '.join(f'[{mid}](../models/{mid}.md)' for mid in ids[key])
        body += '<p>'+' · '.join(f'<a href="{mid}.html">{mid}</a>' for mid in ids[key])+'</p>'
        put(ROOT/'tutorials'/f'en-{key}.md',md+f'\n\n[Check availability and pricing]({link})')
        body += f'<p><a href="{esc(referral(key,"tutorial-en-web"))}">Check availability and pricing ↗</a></p>'
        page(file,title,lead,body,'TechArticle')
    data = json.loads((ROOT/'data/observations.json').read_text())
    put(out/'observations.json',json.dumps(data,ensure_ascii=False,indent=2))
    title = '模型运行观察：24 小时成功率、延迟与参考成本'
    lead = f'采集时间 {data["at"]}。按采集前 24 小时的公开流量汇总，包含 {len(data["models"])} 个模型标识。'
    note = '各模型的负载、任务、路由和输出长度不同。成功率表示请求成功，不衡量答案质量。接口未披露样本量，不据此排名。TPS 为输出 Token 数除以生成秒数；无有效生成时长时可为零。'
    pricing = '每千次参考预算（美元）＝2 × 每百万输入价 ＋ 0.5 × 每百万输出价。每次假设 2000 输入、500 输出，不含缓存与分组折扣。费用为按采集时参考价估算，并非账单。缺少双向参考价时用 — 表示。'
    body = f'<h1>{title}</h1><p>{lead}</p><p>{note}</p><p>{pricing}</p><div style="overflow:auto"><table><thead><tr><th>模型</th><th>成功率</th><th>平均延迟 ms</th><th>TPS</th><th>每千次 USD</th></tr></thead><tbody>'
    md = f'# {title}\n\n{lead}\n\n{note}\n\n{pricing}\n\n| 模型 | 成功率 | 平均延迟 ms | TPS | 每千次 USD |\n|---|---:|---:|---:|---:|\n'
    for row in data['models']:
        amount = '—'
        if 'input_per_million' in row:
            amount = f"{2*row['input_per_million'] + 0.5*row['output_per_million']:.2f}"
        cols = [row['model_name'], str(row['success_rate'])+'%', str(row['avg_latency_ms']), str(row['avg_tps']), amount]
        body += '<tr>'+''.join(f'<td>{esc(x)}</td>' for x in cols)+'</tr>'
        md += '| '+' | '.join(cols)+' |\n'
    body += '</tbody></table></div>'
    for text,url in [('观测快照',base+'observations.json'),('滚动汇总',data['source']),('价格目录',data['prices']),('ModbAPI',referral('observations','report'))]:
        body += f'<p><a href="{esc(url)}">{text}</a></p>'
        md += f'\n[{text}]({url})\n'
    put(ROOT/'OBSERVATIONS.md',md)
    page('observations.html',title,lead,body,'TechArticle')
    index.append(f'\n## [{title}]({base}observations.html)\n\n{lead}')
    return '\n'.join(links)
