// What a page is written into a Markdown file with, and the name of the file.

/** Text that Markdown shows as it is. */
export const escape = (text: string): string =>
  text
    .replace(/[\\`*_[\]<>~|&]/g, '\\$&')
    .replace(/^(\s*)([#+=-])/, '$1\\$2')
    .replace(/^(\s*\d+)([.)])/, '$1\\$2')

// Two spaces at the end of a line keep the next one on a line of its own.
export const together = (...lines: string[]): string => lines.filter(Boolean).join('  \n')

/** A file name made from a title that every system accepts. */
export function fileName(title: string, extension: string): string {
  const name = title
    .replace(/[\\/:*?"<>|\p{Cc}]/gu, ' ')
    .replace(/\s+/g, ' ')
    .replace(/^[. ]+/, '')
  const short = [...name].slice(0, 80).join('').replace(/[. ]+$/, '')
  return `${short || 'transcript'}.${extension}`
}
