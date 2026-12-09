import { describe, expect, it } from 'vitest'
import { findWord, findWords, markPart, splitWords } from './words'

const words = (text: string) => splitWords(text).filter((p) => p.word).map((p) => p.text)

describe('splitWords', () => {
  it('keeps every character of the text, in order', () => {
    const text = 'Not heard: “four lobes” (heard “of her roles”).'
    expect(splitWords(text).map((p) => p.text).join('')).toBe(text)
  })

  it('makes a word of each run of letters and leaves out spaces and punctuation', () => {
    expect(splitWords('It involves the cortex.')).toEqual([
      { text: 'It', word: true },
      { text: ' ', word: false },
      { text: 'involves', word: true },
      { text: ' ', word: false },
      { text: 'the', word: true },
      { text: ' ', word: false },
      { text: 'cortex', word: true },
      { text: '.', word: false },
    ])
  })

  it('keeps short forms and words joined by a hyphen whole', () => {
    expect(words("I don't know a well-known café’s name")).toEqual(['I', "don't", 'know', 'a', 'well-known', 'café’s', 'name'])
  })

  it('knows the letters of other alphabets', () => {
    expect(words('Die Häuser sind groß.')).toEqual(['Die', 'Häuser', 'sind', 'groß'])
  })

  it('does not make a word of a number', () => {
    expect(words('At 8 or 10am')).toEqual(['At', 'or', '10am'])
  })
})

describe('markPart', () => {
  it('marks words of a translation as they are written in it', () => {
    expect(markPart('그것은 피질의 네 엽 모두를 포함합니다.', '네 엽')).toEqual([
      { text: '그것은 피질의 ', marked: false },
      { text: '네 엽', marked: true },
      { text: ' 모두를 포함합니다.', marked: false },
    ])
  })

  it('leaves the text unmarked when the part is not in it', () => {
    expect(markPart('영화가 시작합니다.', '')).toEqual([{ text: '영화가 시작합니다.', marked: false }])
  })
})

describe('findWord', () => {
  it('finds the word where it stands as a word, whatever its case, not inside another', () => {
    expect(findWord(splitWords('A cat and a dog.'), 'a')).toBe(0)
    expect(findWord(splitWords('Cats, not the cat.'), 'cat')).toBe(6)
  })

  it('does not find a word that is not in the sentence', () => {
    expect(findWord(splitWords('Der Film fängt an.'), 'fangen')).toBe(-1)
  })
})

describe('findWords', () => {
  // The words of the pieces found, in order.
  const found = (text: string, wanted: string[]) => {
    const pieces = splitWords(text)
    return [...findWords(pieces, wanted)].sort((a, b) => a - b).map((i) => pieces[i].text)
  }

  it('finds each word wherever it stands, whatever its case', () => {
    expect(found('The market is busy. Markets and the market.', ['market'])).toEqual(['market', 'market'])
    expect(found('Fresh bread, fresh cheese.', ['fresh', 'bread'])).toEqual(['Fresh', 'bread', 'fresh'])
  })

  it('finds a phrase only where its words stand together', () => {
    expect(found('She looks after it. Look, after all.', ['looks after'])).toEqual(['looks', 'after'])
  })

  it('finds nothing of what is not there', () => {
    expect(found('A quiet park.', ['volcano', '', 'quiet park lake'])).toEqual([])
  })
})
