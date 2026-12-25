import fs from 'node:fs'
import JSON5 from 'json5'
const inputs = JSON.parse(fs.readFileSync(0, 'utf8'))
function quoteNumericKeys(text) {
  let output = ''
  let quote = ''
  let escaped = false
  let lineComment = false
  let blockComment = false
  for (let i = 0; i < text.length; i++) {
    const ch = text[i]
    const next = text[i + 1]
    if (lineComment) {
      output += ch
      if (ch === '\n') lineComment = false
      continue
    }
    if (blockComment) {
      output += ch
      if (ch === '*' && next === '/') { output += next; i++; blockComment = false }
      continue
    }
    if (quote) {
      output += ch
      if (escaped) escaped = false
      else if (ch === '\\') escaped = true
      else if (ch === quote) quote = ''
      continue
    }
    if (ch === '/' && next === '/') { output += ch + next; i++; lineComment = true; continue }
    if (ch === '/' && next === '*') { output += ch + next; i++; blockComment = true; continue }
    if (ch === '"' || ch === "'") { quote = ch; output += ch; continue }
    if (/\d/.test(ch) && (i === 0 || !/[\w.$]/.test(text[i - 1]))) {
      let end = i + 1
      while (/\d/.test(text[end] || '')) end++
      let after = end
      while (/\s/.test(text[after] || '')) after++
      if (text[after] === ':') {
        output += '"' + text.slice(i, end) + '"'
        i = end - 1
        continue
      }
    }
    output += ch
  }
  return output
}
process.stdout.write(JSON.stringify(inputs.map(text => {
  try { return { value: JSON5.parse(quoteNumericKeys(text.replace(/^\uFEFF/, ''))) } }
  catch (error) { return { error: error.message } }
})))
