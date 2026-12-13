const $ = selector => document.querySelector(selector)
const filters = $('#filters')
if (filters) {
  filters.hidden = false
  const cards = [...document.querySelectorAll('article')]
  const normalize = s => s.toLowerCase().replace(/[\s._-]/g, '')
  const entries = cards.map(card => ({card, text: normalize(card.textContent)}))
  const filter = () => {
    const needle = normalize($('input').value)
    const series = $('select').value
    let count = 0
    for (const {card, text} of entries) {
      card.hidden = !(text.includes(needle) && (!series || card.dataset.series === series))
      if (!card.hidden) count++
    }
    $('#count').textContent = count ? `${count} 个条目` : '未找到匹配项，试试其他关键词或清空筛选。'
  }
  filters.oninput = filter
  $('#clear').onclick = () => {
    $('input').value = $('select').value = ''
    filter()
  }
  const chosen = new Set()
  const compare = $('#compare')
  const update = () => {
    compare.hidden = !chosen.size
    for (const card of cards) {
      const btn = card.querySelector('button')
      btn.disabled = !chosen.has(card) && chosen.size >= 3
      btn.setAttribute('aria-pressed', String(chosen.has(card)))
      btn.textContent = chosen.has(card) ? '✓ 已选' : '＋ 对比'
    }
    const rows = [...chosen].map(card => ({'模型 ID':card.querySelector('h3').innerText || card.querySelector('h3').textContent, ...JSON.parse(card.dataset.facts)}))
    const table = document.createElement('table')
    for (const key of new Set(rows.flatMap(Object.keys))) {
      const tr = table.insertRow()
      tr.appendChild(document.createElement('th')).textContent = key
      for (const row of rows) tr.insertCell().textContent = row[key] || '未注明'
    }
    $('.scroll').replaceChildren(table)
    $('#compare h2').textContent = `模型对比（${chosen.size}/3）`
  }
  for (const card of cards) {
    const btn = card.querySelector('button')
    btn.hidden = false
    btn.onclick = () => {
      if (chosen.has(card)) chosen.delete(card)
      else chosen.add(card)
      update()
      if (chosen.size >= 2) compare.scrollIntoView({block:'start'})
    }
  }
  $('#cancel').onclick = () => { chosen.clear(); update() }
  filter()
}
const copy = $('#copy')
if (copy && navigator.clipboard) {
  copy.hidden = false
  copy.onclick = async () => {
    try {
      await navigator.clipboard.writeText($('#model').textContent)
      copy.textContent = '已复制'
    } catch { copy.textContent = '请手动复制' }
  }
}

const caseSearch = $('#case-search')
if (caseSearch) {
  const query = caseSearch.querySelector('input')
  const topic = caseSearch.querySelector('select')
  const groups = [...document.querySelectorAll('.topics section')]
  const filterCases = () => {
    const needle = query.value.trim().toLowerCase()
    let count = 0
    for (const group of groups) {
      const name = group.querySelector('h2').textContent
      const before = count
      for (const row of group.querySelectorAll('li')) {
        const text = [name, row.textContent, row.dataset.question].join(' ').toLowerCase()
        row.hidden = (topic.value && name !== topic.value) || !text.includes(needle)
        if (!row.hidden) count++
      }
      group.hidden = count === before
    }
    caseSearch.querySelector('[role=status]').textContent = count ? `${count} 道题` : '没有匹配的题目，请换个关键词'
  }
  caseSearch.hidden = false
  query.oninput = topic.onchange = filterCases
  caseSearch.querySelector('button').onclick = () => {
    query.value = topic.value = ''
    filterCases()
    query.focus()
  }
  filterCases()
}
const choices = $('#choices')
if (choices) {
  const solution = $('#solution')
  const answers = [...solution.querySelectorAll('code')]
  const correct = answers[0]
  if (Math.random() < 0.5) answers.reverse()
  for (const answer of answers) {
    const option = document.createElement('button')
    option.type = 'button'
    option.textContent = answer.textContent
    option.onclick = () => {
      choices.querySelector('[role=status]').textContent = answer === correct ? '答对了。' : '这项不符合题意，请对照下面的解析。'
      solution.open = true
    }
    choices.querySelector('div').appendChild(option)
  }
  choices.hidden = false
}
