import Joi from 'joi'

import minorWords from './minors.json'

const END_PUNCTUATION_SYMBOLS = [':', '-', '.', '?', '!', ';', ',']

export function convertToAPATitleCase(inputString: string) {
  const words = inputString.split(' ')
  for (let i = 0; i < words.length; i++) {
    // Capitalize condition
    const firstWord = i === 0
    const firstWordAfterPunctuation = i > 0 && END_PUNCTUATION_SYMBOLS.includes(words[i - 1][-1])
    const FourOrMoreLetters = words[i].length >= 4
    // Lower-case condition
    const isMinorWords = minorWords.includes(words[i].toLowerCase())

    if (firstWord || firstWordAfterPunctuation || FourOrMoreLetters || !isMinorWords) {
      words[i] = words[i].charAt(0).toUpperCase() + words[i].substring(1)
    }
  }
  return words.join(' ')
}

// Validate APA title case with Joi custom method
export function validateAPATitleCase(value: string, helpers: Joi.CustomHelpers) {
  if (value === convertToAPATitleCase(value)) return value
  return helpers.error('custom.invalid.titleCaseAPA')
}
