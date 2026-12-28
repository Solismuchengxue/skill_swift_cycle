// An older runtime can silently skip all CLI work if import.meta.main is absent.
if (typeof import.meta.main !== 'boolean') throw new Error('Use Node.js 24 LTS or newer')

// Validate grammar with the native parser. It otherwise keeps only the last
// value of a repeated name, even when the two spellings use different escapes.
export function parseStrictJson(text) {
  if (typeof text !== 'string') throw new TypeError('JSON_INPUT')
  let value
  try {
    value = JSON.parse(text)
  } catch {
    throw new SyntaxError('INVALID_JSON')
  }

  const stack = []
  for (let i = 0; i < text.length; i++) {
    const c = text[i]
    if (c === '{' || c === '[') {
      if (stack.length >= 128) throw new SyntaxError('JSON_DEPTH')
      stack.push(c === '{' ? new Set() : null)
    } else if (c === '}' || c === ']') {
      stack.pop()
    } else if (c === '"') {
      const start = i
      while (text[++i] !== '"') if (text[i] === '\\') i++
      let next = i + 1
      while (next < text.length && ' \t\r\n'.includes(text[next])) next++
      if (text[next] !== ':') continue
      const key = JSON.parse(text.slice(start, i + 1))
      const fields = stack.at(-1)
      if (fields.has(key)) throw new SyntaxError('DUPLICATE_FIELD')
      fields.add(key)
    }
  }
  return value
}
