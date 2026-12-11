import { escape, together } from './markdown'
import type { Reading } from './types'

/** The parts of a reading that can be written to a file or on paper. */
export interface ReadingParts {
  words: boolean
  text: boolean
  translation: boolean
  pairs: boolean
}

/** A reading as it is written to a file or on paper; a part left out is empty. */
export interface ReadingSheet {
  title: string
  /** The level and the topic. */
  about: string
  /** The words to learn, with what each means in the text when that is known. */
  words: { word: string; meaning: string }[]
  /** The text, a paragraph at a time. */
  text: string[]
  /** The translation, a paragraph at a time. */
  translation: string[]
  /** Each sentence with its translation under it. */
  pairs: { id: number; text: string; translation: string }[]
}

export function readingSheet(
  reading: Pick<Reading, 'title' | 'topic' | 'level' | 'paragraphs' | 'words'>,
  options: { translations: Record<number, string> | null; meanings: Record<string, string> | null; parts: ReadingParts },
): ReadingSheet {
  const { translations, meanings, parts } = options
  const translated = (paragraph: Reading['paragraphs'][number]) =>
    paragraph
      .map((s) => translations?.[s.id] ?? '')
      .filter(Boolean)
      .join(' ')
  return {
    title: reading.title,
    about: [reading.level, reading.topic].filter(Boolean).join(' · '),
    words: parts.words ? reading.words.map((word) => ({ word, meaning: meanings?.[word] ?? '' })) : [],
    text: parts.text ? reading.paragraphs.map((p) => p.map((s) => s.text).join(' ')) : [],
    translation: translations && parts.translation ? reading.paragraphs.map(translated).filter(Boolean) : [],
    pairs:
      translations && parts.pairs
        ? reading.paragraphs.flat().map((s) => ({ id: s.id, text: s.text, translation: translations[s.id] ?? '' }))
        : [],
  }
}

/** The headings of the parts, in the learner's language. */
export type ReadingHeadings = Record<keyof ReadingParts, string>

export function readingMarkdown(sheet: ReadingSheet, headings: ReadingHeadings): string {
  const parts: string[][] = [
    [`# ${escape(sheet.title)}`, escape(sheet.about)],
    sheet.words.length
      ? [
          `## ${escape(headings.words)}`,
          sheet.words.map((w) => `- **${escape(w.word)}**` + (w.meaning && ` — ${escape(w.meaning)}`)).join('\n'),
        ]
      : [],
    sheet.text.length ? [`## ${escape(headings.text)}`, ...sheet.text.map(escape)] : [],
    sheet.translation.length ? [`## ${escape(headings.translation)}`, ...sheet.translation.map(escape)] : [],
    sheet.pairs.length
      ? [
          `## ${escape(headings.pairs)}`,
          sheet.pairs
            .map((p, i) => `${i + 1}. ` + together(escape(p.text), p.translation && `   ${escape(p.translation)}`))
            .join('\n'),
        ]
      : [],
  ]
  return parts.flat().filter(Boolean).join('\n\n') + '\n'
}
