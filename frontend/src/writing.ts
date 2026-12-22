import type { WritingUnit } from './types'

/** How long a text is, counted as the backend does: its words, or its characters with the spaces
 * but without the line breaks. */
export function lengthOf(text: string, unit: WritingUnit): number {
  if (unit === 'characters') return [...text.replace(/[\r\n]/g, '')].length
  return text.split(/\s+/).filter(Boolean).length
}

/** The length asked for, in a form that is the same in every language: "≈ 80", "≥ 25", "140–190". */
export function lengthAsked(least: number, most: number | null): string {
  if (most === null) return `≥ ${least}`
  return least === most ? `≈ ${least}` : `${least}–${most}`
}

/** Seconds as "12:05"; "0:00" once they are over. */
export function clock(seconds: number): string {
  const left = Math.max(0, Math.ceil(seconds))
  return `${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')}`
}
