import Joi from 'joi'
import { MD5, SHA256 } from 'crypto-js'

import minorWords from './minors.json'

const END_PUNCTUATION_SYMBOLS = [':', '-', '.', '?', '!', ';', ',']

function capitalizeWord(word: string) {
  /**
   * Capitalize the first letter of a word
   */
  return word.charAt(0).toUpperCase() + word.substring(1)
}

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
      words[i] = capitalizeWord(words[i])
    }

    // Capitalize first letter of the word after a hyphen if it's not a minor word
    if (words[i].includes('-')) {
      const hyphenatedWords = words[i].split('-')
      for (let j = 0; j < hyphenatedWords.length; j++) {
        if (j === 0 || !minorWords.includes(hyphenatedWords[j].toLowerCase())) {
          hyphenatedWords[j] = capitalizeWord(hyphenatedWords[j])
        }
      }
      words[i] = hyphenatedWords.join('-')
    }
  }
  return words.join(' ')
}

// Validate APA title case with Joi custom method
export function validateAPATitleCase(value: string, helpers: Joi.CustomHelpers) {
  if (value === convertToAPATitleCase(value)) return value
  return helpers.error('custom.invalid.titleCaseAPA')
}

export function createHash(message: string) {
  return SHA256(message).toString()
}