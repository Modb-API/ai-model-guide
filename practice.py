"""Build a browsable exercise collection from editorial examples, not model runs."""
from dataclasses import dataclass, field
from html import escape as esc
import re

from recipes import ROOT, referral
from resources import BY_ID, tool_md


@dataclass
class Exercise:
    slug: str
    title: str
    question: str
    answer: str
    distractor: str
    explanation: str


@dataclass
class Topic:
    category: str
    title: str
    tools: list
    method: str
    cases: list = field(default_factory=list)


def read_topics():
    topics = []
    seen = set()
    for line in (ROOT/'data/cases.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('@'):
            category, title, tools, method = line[1:].split('|')
            topics.append(Topic(category, title, [BY_ID[t] for t in tools.split()], method))
        elif line.strip():
            case = Exercise(*line.split('|'))
            if case.slug in seen or not re.fullmatch('[a-z0-9-]+', case.slug):
                raise ValueError(f'Invalid or duplicate case slug: {case.slug}')
            seen.add(case.slug)
            topics[-1].cases.append(case)
    return topics


TOPICS = read_topics()
CASE_TOOLS = {'case-'+c.slug:t.tools for t in TOPICS for c in t.cases}
COUNT = len(CASE_TOOLS)


def browse(category):
    if not category:
        return f'<p><a class="action" href="practice.html">模型自测题库 · {COUNT} 题 →</a></p>'
    cases = [c for t in TOPICS if t.category == category for c in t.cases]
    links = ''.join(f'<li><a href="case-{c.slug}.html">{esc(c.title)}</a></li>' for c in cases)
    return (f'<details><summary>本任务的自测案例 · {len(cases)} 题</summary><ul>{links}</ul></details>'
            '<p><a href="practice.html">按专题搜索全部案例 →</a></p>')


def publish_exercises(page, put, index, base, kinds):
    title = f'AI 模型自测题库：{COUNT} 道实战案例'
    summary = '按任务挑选一道题，把题目分别交给不同模型，再对照参考答案和常见误答。所有题目均为模拟练习，不代表模型实测表现。'
    directory = [f'# {title}', summary, f'[模型指南](../README.md) · [ModbAPI]({referral("practice","markdown")})']
    index.append(f'\n## [{title}]({base}practice.html)\n')
    options = ''.join(f'<option>{esc(t.title)}</option>' for t in TOPICS)
    catalog = [f'''<section class="hero"><small>模型评估　/　{len(TOPICS)} 个专题</small>
<h1>{title}</h1><p>{summary}</p></section>
<div hidden id="case-search"><input type="search" aria-label="搜索标题或题目" placeholder="搜索标题或题目，例如：字幕、缓存、JSON">
<select aria-label="筛选专题"><option value="">全部专题</option>{options}</select>
<button type="button">重置</button><span role="status"></span></div><div class="topics">''']
    for topic in TOPICS:
        label = kinds[topic.category][0]
        name = esc(topic.title)
        directory.append(f'## {topic.title}\n\n{topic.method}')
        rows = []
        catalog.append(f'<section><h2>{name}</h2><p>{esc(topic.method)}</p><ol>')
        for i, c in enumerate(topic.cases):
            stem = 'case-'+c.slug
            next_case = topic.cases[(i+1) % len(topic.cases)]
            heading = esc(c.title)
            catalog.append(f'<li data-question="{esc(c.question)}"><a href="{stem}.html">{heading}</a></li>')
            index.append(f'- [{c.title}]({base}{stem}.html): {c.question}')
            rows.append(f'- [{c.title}]({stem}.md)')
            put(ROOT/'tutorials'/(stem+'.md'), f'''[自测题库](practice.md) / {topic.title}

# {c.title}

## 题目

```text
{c.question}
```

## 参考答案

```text
{c.answer}
```

**常见误答**

```text
{c.distractor}
```

{c.explanation}

## 如何复测

{topic.method}

[下一题：{next_case.title}](case-{next_case.slug}.md) · [在 ModbAPI 选择模型]({referral(stem,'case-md')}){tool_md(topic.tools)}''')
            body = f'''<nav><a href="practice.html">自测题库</a><a href="task-{topic.category}.html">{label}</a></nav>
<section class="exercise"><small>{name}　/　{i+1:02} · {len(topic.cases)}</small><h1>{heading}</h1>
<div class="line"><h2>题目</h2><button id="copy" hidden>复制题目</button></div>
<pre><code id="model">{esc(c.question)}</code></pre>
<div id="choices" hidden><h2>哪个回答更符合题意？</h2><div></div><p role="status"></p></div>
<details id="solution"><summary>查看答案与解析</summary>
<h3>参考答案</h3><code>{esc(c.answer)}</code><h3>常见误答</h3><code>{esc(c.distractor)}</code>
<p>{esc(c.explanation)}</p></details>
<h2>如何复测</h2><p>{esc(topic.method)}</p>
<p><a href="{esc(referral(stem,'case-web'))}">在 ModbAPI 选择模型 ↗</a></p>
<nav><a href="case-{next_case.slug}.html">下一题：{esc(next_case.title)} →</a></nav></section>'''
            page(stem+'.html', c.title, topic.title+'｜'+c.question, body, 'TechArticle')
        directory.append('\n'.join(rows))
        catalog.append('</ol></section>')
    put(ROOT/'tutorials/practice.md', '\n\n'.join(directory))
    page('practice.html', title, summary, ''.join(catalog)+'</div>')
