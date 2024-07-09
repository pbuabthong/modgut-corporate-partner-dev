export function mask(text: string, mask: string) {
  const maskChars = mask?.split('')
  const textChars = text?.split('')
  const maskedChars = maskChars.map((char) => {
    if (['a', '*', '9'].includes(char)) return textChars?.shift()
    return char
  })
  return maskedChars?.join('')
}
