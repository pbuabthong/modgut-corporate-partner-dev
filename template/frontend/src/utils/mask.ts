export function mask(text: string, mask: string) {
  const maskChars = mask.split('')
  const textChars = text.split('')
  const maskedChars = maskChars.map((char) => {
    if (char === 'a') return textChars.shift()
    return char
  })
  return maskedChars.join('')
}
