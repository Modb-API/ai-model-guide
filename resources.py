"""Link independently usable tools and export public, versioned guide data."""
import csv
import json
from html import escape
from recipes import ROOT, TUTORIALS, TOPIC, TOPIC_TOOLS, SAMPLES, LIVE, HISTORY, DATE, cost, referral

TOOLS = json.loads((ROOT/'data/tools.json').read_text())
BY_ID = {t['id']: t for t in TOOLS}
TASKS = {
    'chat': ('ai-context-calculator', 'llm-blind-test', 'ai-api-cost-calculator'),
    'vision': ('prompt-matrix', 'llm-json-checker'),
    'code': ('ai-coding-api-guide', 'llm-json-checker'),
    'image': ('ai-image-size-calculator', 'prompt-matrix', 'nano-banana-api'),
    'video': ('seedance-api', 'grok-imagine-api', 'srt-timing-editor'),
    'audio': ('srt-timing-editor', 'ai-api-cost-calculator'),
    'tools': ('llm-json-checker', 'llm-blind-test'),
}


def selection(category, ids=(), tutorial=None):
    if tutorial in SAMPLES:
        return [BY_ID[key] for key in TOPIC_TOOLS[TOPIC[tutorial]]]
    matched = [t['id'] for t in TOOLS if tutorial == t['tutorial'] or set(ids).intersection(t['models'])]
    if tutorial:
        matched.sort(key=lambda key: BY_ID[key]['tutorial'] != tutorial)
    return [BY_ID[key] for key in dict.fromkeys(matched + list(TASKS[category]))][:max(3,len(matched))]


def tool_md(items):
    return '\n\n## 配套工具\n\n' + '\n'.join(f"- [{t['title']}]({t['url']})：{t['description']}" for t in items)


def tool_html(items):
    return '<section class="related-tools"><h2>配套工具</h2>' + ''.join(
        f'<p><a href="{escape(t["url"])}">{escape(t["title"])}</a> · {escape(t["description"])}</p>' for t in items
    ) + '</section>'


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')


def export_resources(models, out, base, workshops):
    ids = {m['id'] for m in models}
    write_json(ROOT/'data/pending.json', sorted(set(LIVE)-ids))
    source = 'https://github.com/Modb-API/ai-model-guide/blob/main/data/history/'+DATE+'.json'
    fields = {'snapshot':DATE, 'source':source, 'editorial':'https://github.com/Modb-API/ai-model-guide/tree/main/data'}
    rates = []
    capabilities = []
    for m in models:
        mid = m['id']
        record = LIVE.get(mid, {})
        values = cost(record)
        if values:
            rates.append(dict(id=mid, input_usd_per_million=values[0], output_usd_per_million=values[1], example_usd_10k=values[2]))
        capabilities.append(dict(id=mid, category=m['category'], listed=mid in LIVE,
                                 protocols=record.get('supported_endpoint_types', []),
                                 resolutions=m.get('resolutions', []), durations_sec=m.get('durations', [])))
    with (out/'models.csv').open('w', newline='') as file:
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(['id','series','category','summary','url'])
        for m in models:
            writer.writerow([m['id'],m['series'],m['category'],m['summary'],base+m['id'].lower()+'.html'])
    tutorials = [dict(id=k, title=t, models=ids, topic=TOPIC[k], sample=SAMPLES.get(k), intro=intro, steps=steps, url=base+'guide-'+k+'.html')
                 for k,t,ids,intro,steps in TUTORIALS]
    comparisons = [dict(models=t['models'], question=t['title'], criteria=t['steps'][-1], url=t['url']) for t in tutorials if len(t['models'])>=2]
    changes = []
    previous = None
    for snapshot in HISTORY:
        current = {row['model_name']:cost(row) for row in json.loads(snapshot.read_text())}
        if previous is not None:
            rates_changed = [dict(id=mid, before=previous[mid], after=current[mid]) for mid in sorted(previous.keys() & current.keys()) if previous[mid]!=current[mid]]
            changes.append(dict(date=snapshot.stem, added=sorted(current.keys()-previous.keys()), removed=sorted(previous.keys()-current.keys()), prices=rates_changed))
        previous = current
    datasets = {'pricing':rates, 'capabilities':capabilities, 'comparisons':comparisons,
                'tutorials':tutorials, 'tools':TOOLS, 'changes':changes}
    for name, rows in datasets.items():
        write_json(out/(name+'.json'), {**fields, 'items':rows})
    links = '\n'.join(f'- [{name}]({base}{name}.json)' for name in datasets)
    links += '\n'+ '\n'.join(f'- [{file}]({base}{file})' for file in ['models.csv','prices.csv','capabilities.csv','llms-full.txt','data-dictionary.txt'])
    with (out/'llms.txt').open('a') as file:
        file.write(tool_md(TOOLS)+'\n\n## Data\n\n'+links+'\n')
    with (out/'llms-full.txt').open('w') as file:
        for path in [ROOT/'README.md', ROOT/'OBSERVATIONS.md', *sorted((ROOT/'tutorials').glob('*.md')), *sorted((ROOT/'models').glob('*.md'))]:
            file.write('\n\nSource: https://github.com/Modb-API/ai-model-guide/blob/main/'+path.relative_to(ROOT).as_posix()+'\n\n'+path.read_text())
    (out/'data-dictionary.txt').write_text(f'''目录最后变化日期：{DATE}。快照：{source}
数据源：https://api.modbapi.com/api/pricing 或 https://modbapi.com/edge-api/pricing 。只保留公开模型、协议、计量方式及参考单价。
models.json / models.csv：编辑整理的 ID、系列、主要任务及简介，含历史 ID；原始编辑日期独立保留。
capabilities：listed 表示当期目录列出；protocols 为目录协议，分辨率和时长（秒）为编辑资料，空值为未知。
pricing：仅列出双向有效的文本参考价（USD / 百万 Token），缺失不代表免费。example_usd_10k 按每次 2000 输入、500 输出计算一万次，非实际账单。prices.csv 记录历史。
changes：与上一份变动快照对比的新增、移除和参考价变化，价格数组为输入、输出、示例总价，null 表示不可计算。首期无变化记录。
comparisons / tutorials：对照问题、步骤和判读标准，不代表已跑分。tutorials 的 topic 为专题，sample 为练习材料，无独立样例时为 null。tools：工具网址、关联教程与模型。
''')
    (ROOT/'README.en.md').write_text(f'''# ModbAPI model and API guide

[中文](README.md) · [Browse models]({base}) · [Check API access and pricing]({referral('index','readme-en')})

Explore {len(models)} editorial entries including historical aliases. {len(ids & LIVE.keys())} were in the public catalog at the last recorded change ({DATE}). Start with a task, compare protocols and try the same sample on two models. The examples are proposed tests, not measured scores. Running API requests may incur charges.

[Hands-on tutorials in Chinese ({len(TUTORIALS)})](README.md#实战教程与选型对比) · [Practice questions and worked answers (Chinese)](tutorials/practice.md)

## English workshops

{workshops}

[Service metrics and cost estimates]({base}observations.html) · [Developer tools](https://kit.modbapi.com/)

## Browser tools

'''+ '\n'.join(f"- [{t['en']}]({t['url']})" for t in TOOLS) + '\n\n## Data and tutorials\n\n'+links+'\n\nOnly positive two-way reference rates are included. Missing prices do not imply free use. The example covers 10,000 requests of 2,000 input and 500 output tokens each.\n')
