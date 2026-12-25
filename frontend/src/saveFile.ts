import { isNative, saveNative } from './native'

/** Saves a text as a file: where the learner says in the Android app, as a download elsewhere. */
export function saveFile(name: string, text: string, type: string): void {
  if (isNative()) return saveNative(name, text, type)
  const url = URL.createObjectURL(new Blob([text], { type }))
  const link = document.createElement('a')
  link.href = url
  link.download = name
  link.click()
  // The download reads the file after the click.
  setTimeout(() => URL.revokeObjectURL(url), 60_000)
}
