import { describe, expect, it } from 'vitest'
import { readingMarkdown, readingSheet } from './readingSheet'

const READING = {
  id: 2,
  title: 'A Walk in the Park',
  topic: 'A walk',
  level: 'B1' as const,
  created_at: '2026-12-09T11:00:00Z',
  paragraphs: [
    [
      { id: 21, text: 'The park is quiet.' },
      { id: 22, text: 'Birds sing.' },
    ],
    [{ id: 23, text: 'We go home.' }],
  ],
  words: ['quiet', 'sing'],
}
const TRANSLATIONS = { 21: '공원은 조용하다.', 22: '새가 노래한다.', 23: '우리는 집에 간다.' }
const MEANINGS = { quiet: '조용한' }
const ALL = { words: true, text: true, translation: true, pairs: true }
const HEADINGS = { words: 'Words', text: 'Text', translation: 'Translation', pairs: 'Sentence by sentence' }

describe('readingSheet', () => {
  it('has the text by paragraph, its translation by paragraph, and each sentence with its own', () => {
    const sheet = readingSheet(READING, { translations: TRANSLATIONS, meanings: MEANINGS, parts: ALL })
    expect(sheet.about).toBe('B1 · A walk')
    expect(sheet.text).toEqual(['The park is quiet. Birds sing.', 'We go home.'])
    expect(sheet.translation).toEqual(['공원은 조용하다. 새가 노래한다.', '우리는 집에 간다.'])
    expect(sheet.pairs[1]).toEqual({ id: 22, text: 'Birds sing.', translation: '새가 노래한다.' })
    expect(sheet.words).toEqual([
      { word: 'quiet', meaning: '조용한' },
      { word: 'sing', meaning: '' },
    ])
  })

  it('has no translation when none is included', () => {
    const sheet = readingSheet(READING, { translations: null, meanings: null, parts: ALL })
    expect(sheet.translation).toEqual([])
    expect(sheet.pairs).toEqual([])
    expect(sheet.words[0]).toEqual({ word: 'quiet', meaning: '' })
  })

  it('leaves out the parts that are not wanted', () => {
    const parts = { words: false, text: true, translation: false, pairs: true }
    const sheet = readingSheet(READING, { translations: TRANSLATIONS, meanings: MEANINGS, parts })
    expect(sheet.words).toEqual([])
    expect(sheet.translation).toEqual([])
    expect(sheet.pairs).toHaveLength(3)
  })
})

describe('readingMarkdown', () => {
  it('writes each part under its heading', () => {
    const sheet = readingSheet(READING, { translations: TRANSLATIONS, meanings: MEANINGS, parts: ALL })
    expect(readingMarkdown(sheet, HEADINGS)).toBe(
      [
        '# A Walk in the Park',
        'B1 · A walk',
        '## Words',
        '- **quiet** — 조용한\n- **sing**',
        '## Text',
        'The park is quiet. Birds sing.',
        'We go home.',
        '## Translation',
        '공원은 조용하다. 새가 노래한다.',
        '우리는 집에 간다.',
        '## Sentence by sentence',
        '1. The park is quiet.  \n   공원은 조용하다.\n2. Birds sing.  \n   새가 노래한다.\n3. We go home.  \n   우리는 집에 간다.',
      ].join('\n\n') + '\n',
    )
  })

  it('writes no heading for a part left out', () => {
    const sheet = readingSheet(READING, { translations: null, meanings: null, parts: { ...ALL, words: false } })
    expect(readingMarkdown(sheet, HEADINGS)).toBe(
      '# A Walk in the Park\n\nB1 · A walk\n\n## Text\n\nThe park is quiet. Birds sing.\n\nWe go home.\n',
    )
  })
})
