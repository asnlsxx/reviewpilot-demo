const source = document.querySelector('input[type=file]')
const search = document.querySelector('input[type=search]')
const list = document.querySelector('ul')
const message = document.querySelector('[role=status]')
let records = []

function render() {
  const id = search.value.trim().toLowerCase()
  const visible = records.filter(row => row.tracking.toLowerCase().includes(id))
  const items = visible.map(row => {
    const item = document.createElement('li')
    const heading = document.createElement('small')
    heading.textContent = [row.tracking, row.carrier, row.occurred_at].join(' · ')
    item.append(heading, document.createTextNode(row.summary))
    return item
  })
  list.replaceChildren(...items)
  message.textContent = `${items.length} of ${records.length} events`
}

search.addEventListener('input', render)
source.addEventListener('change', async () => {
  const file = source.files[0]
  if (!file) return
  try {
    const lines = (await file.text()).split(/\r?\n/).filter(line => line.trim())
    records = lines.map(line => JSON.parse(line))
    render()
  } catch {
    records = []
    list.replaceChildren()
    message.textContent = 'Invalid feed. Export one JSON object per line.'
  }
})
