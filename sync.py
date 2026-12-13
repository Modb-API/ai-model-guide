"""Refresh the public price catalog only when its safe projection changes."""
from datetime import datetime, timedelta, timezone
import json
import math
import re
import subprocess
from recipes import HISTORY, cost

SOURCES = ['https://api.modbapi.com/api/pricing', 'https://modbapi.com/edge-api/pricing']


def project(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError('Empty or missing catalog')
    result = {}
    for row in rows:
        name = row.get('model_name') if isinstance(row, dict) else None
        if not isinstance(name, str) or not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._/-]{0,149}', name) or name in result:
            raise ValueError('Invalid or duplicate ID')
        protocols = row.get('supported_endpoint_types')
        if not isinstance(protocols, list) or not protocols or not all(isinstance(p, str) and re.fullmatch(r'[a-zA-Z0-9_-]{1,80}',p) for p in protocols):
            raise ValueError('Invalid endpoint list')
        quota = row.get('quota_type')
        if type(quota) is not int or quota not in [0,1]:
            raise ValueError('Unknown billing unit')
        entry = dict(model_name=name, supported_endpoint_types=sorted(set(protocols)), quota_type=quota)
        if row.get('model_type'):
            kind = row['model_type']
            if not isinstance(kind,str) or not re.fullmatch('[a-zA-Z0-9_-]{1,40}',kind):
                raise ValueError('Unexpected model type')
            entry['model_type']=kind
        for key in ('official_input_price_usd','official_output_price_usd'):
            price = row.get(key)
            if price is None:
                continue
            if type(price) not in (float,int) or not math.isfinite(price) or price<0 or price>1e7:
                raise ValueError('Invalid reference rate')
            if price>0:
                entry[key]=price
        result[name]=entry
    return dict(sorted(result.items()))


def validate(payload, previous):
    if not isinstance(payload, dict) or payload.get('success') is not True:
        raise ValueError('Response unsuccessful')
    current = project(payload.get('data'))
    if len(previous.keys() - current.keys()) > len(previous)*0.1 or len(current)>len(previous)*1.5:
        raise ValueError('Large catalog change: review manually')
    previously_priced = {mid for mid,item in previous.items() if cost(item)}
    missing = {mid for mid in previously_priced if not cost(current.get(mid,{}))}
    if len(missing)>len(previously_priced)*0.25:
        raise ValueError('Large price coverage change: review manually')
    return current


def refresh():
    previous = project(json.loads(HISTORY[-1].read_text()))
    today = datetime.now(timezone(timedelta(hours=8))).date().isoformat()
    for url in SOURCES:
        try:
            body = subprocess.check_output(['curl','-fsS','--retry','2','--max-time','25','--max-filesize','5000000','-H','Accept: application/json',url])
            current = validate(json.loads(body),previous)
        except (ValueError,subprocess.CalledProcessError) as error:
            print(url, type(error).__name__)
            continue
        print(url, len(current), 'public records')
        if current==previous:
            print('Catalog unchanged')
            return
        if today <= HISTORY[-1].stem:
            print('Daily snapshot already exists; defer further changes until next day')
            return
        with HISTORY[-1].with_name(today+'.json').open('x') as file:
            json.dump(list(current.values()),file,ensure_ascii=False,indent=2)
            file.write('\n')
        return
    raise SystemExit('No validated public source; keeping the last deployment')


if __name__=='__main__':
    refresh()
