"""Editorial content shared by Markdown, HTML and downloadable tables."""
import csv
import json
import re
import shlex
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).parent
HISTORY = sorted((ROOT / 'data/history').glob('????-??-??.json'))
DATE = HISTORY[-1].stem
LIVE = {m['model_name']: m for m in json.loads(HISTORY[-1].read_text())}
TUTORIALS = []
TOPIC = {}
SAMPLES = {}
TOPIC_TOOLS = {}
for row in (ROOT / 'data/tutorials.txt').read_text().splitlines():
    key, title, ids, intro, *steps = row.split('|')
    TOPIC[key] = '模型选型与版本对比'
    TUTORIALS.append((key, title, ids.split(), intro, steps))

for row in (ROOT / 'data/workshops.txt').read_text(encoding='utf-8').splitlines():
    if row.startswith('@'):
        topic, tools = row[1:].split('|')
        TOPIC_TOOLS[topic] = tools.split()
        continue
    key, title, ids, intro, sample, prepare, run, check = row.split('|')
    TOPIC[key] = topic
    SAMPLES[key] = sample.replace(r'\n', '\n')
    TUTORIALS.append((key, title, ids.split(), intro, [prepare, run, check]))


def referral(mid, source, detail=False):
    route = 'https://modbapi.com/zh/'
    if detail and mid in LIVE:
        route += 'pricing/' + re.sub(r'[.\s/]+', '-', mid.lower())
    return route + '?' + urlencode(dict(utm_source='github', utm_medium='referral',
        utm_campaign='ai-model-guide', utm_content=mid, utm_term=source))


def cost(record):
    a, b = (record.get('official_' + key + '_price_usd') for key in ('input', 'output'))
    if record.get('quota_type') == 0 and a and b and min(a, b) > 0:
        return a, b, round(20*a+5*b, 6)
    return None


def recipe(model):
    mid, cat = model['id'], model['category']
    record = LIVE.get(mid, {})
    protocols = record.get('supported_endpoint_types', [])
    status = DATE + (' 公开目录列出：' + '、'.join(protocols) if record else ' 公开目录未列出该 ID。仅作历史参考，请先选择可用替代项。')
    pricing = cost(record)
    rate = ('参考价：输入 $%s、输出 $%s / 百万 Token。按每次 2000 输入、500 输出计算，一万次约 $%s。' % pricing if pricing else '没有可核算的双向 Token 参考价。先核对分组和计量单位，再估算预算；缺失值不表示免费。')
    path = None
    body = {'model':mid}
    if cat == 'image' and 'image-generation' in protocols:
        path = 'images/generations'
        body.update(prompt='生成一幅关于「'+model['topic']+'」的极简插画，主体居中，背景纯白，无文字。', n=1)
        inspect = '此例只验证文生图。检查 data 中的图片地址或编码内容。参考图编辑需另行确认上传方式。'
    elif cat == 'video' and 'openai-video' in protocols:
        path = 'videos'
        body.update(prompt='固定机位，一只蓝色纸船缓慢向右漂过桥洞，水面泛起涟漪。', duration=5, metadata={'ratio':'16:9','resolution':'720p'})
        inspect = '保存任务 id，使用 GET /v1/videos/{id} 查询进度。提交成功不代表渲染完成。'
    elif cat in ('chat','vision','code') and 'openai' in protocols and mid!='codex-auto-review':
        path = 'chat/completions'
        body.update(messages=[dict(role='user', content='为下面的任务列出三条可核验的验收标准，不要假设已获得附件：'+model['trial'])])
        inspect = '此例只发送文本。检查 choices[0].message.content 是否包含三项可核验标准，再另行提供试用题需要的素材。'
    else:
        inspect = '只检查当前令牌能看到的模型列表。查找完整 ID：'+mid+'。列表查询不能验证具体任务，确认专用接口后再提交。'
    cmd = 'curl -fsS https://api.modbapi.com/v1/' + (path or 'models') + ' \\\n  -H "Authorization: Bearer ${MODB_API_KEY:?Set MODB_API_KEY}"'
    if path:
        cmd += ' \\\n  -H "Content-Type: application/json" \\\n  --data-raw ' + shlex.quote(json.dumps(body, ensure_ascii=False, indent=2))
    return status, rate, cmd, inspect


def export_tables(models, out):
    with (out/'capabilities.csv').open('w', newline='') as file:
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(['id','category','listed','protocols','resolution','durations_sec'])
        for m in models:
            mid=m['id']
            writer.writerow([mid,m['category'],int(mid in LIVE),'|'.join(LIVE.get(mid,{}).get('supported_endpoint_types',[])),
                             '|'.join(m.get('resolutions',[])), '|'.join(map(str,m.get('durations',[])))])
    with (out/'prices.csv').open('w', newline='') as file:
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(['date','id','input_usd_per_million','output_usd_per_million','example_usd_10k','change_since_previous_snapshot_usd'])
        previous = {}
        for snapshot in HISTORY:
            current = {}
            for entry in json.loads(snapshot.read_text()):
                values=cost(entry)
                if not values: continue
                mid=entry['model_name']
                current[mid]=values[2]
                change=round(values[2]-previous[mid],6) if mid in previous else ''
                writer.writerow([snapshot.stem,mid,*values,change])
            previous=current
