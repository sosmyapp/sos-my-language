import { describe, expect, it } from 'vitest'
import { nextTick, ref } from 'vue'
import { useReadAloud } from './readAloud'

// A voice that says each text until `finish` is called, as `useSpeech` does.
function fakeSpeech() {
  const speaking = ref(false)
  const said: string[] = []
  return {
    speaking,
    said,
    speak(text: string) {
      said.push(text)
      speaking.value = true
    },
    stop() {
      speaking.value = false
    },
    // Said to the end; a sentence takes longer than one tick to say.
    async finish() {
      await nextTick()
      speaking.value = false
      await nextTick()
    },
  }
}

const SENTENCES = ['One.', 'Two.', 'Three.']

describe('useReadAloud', () => {
  it('reads the sentences one after another, marking the one being read', async () => {
    const speech = fakeSpeech()
    const reader = useReadAloud(speech)
    reader.start(SENTENCES)
    expect(reader.current.value).toBe(0)
    await speech.finish()
    expect(reader.current.value).toBe(1)
    await speech.finish()
    await speech.finish()
    expect(speech.said).toEqual(SENTENCES)
    expect(reader.current.value).toBeNull()
  })

  it('starts from a sentence', async () => {
    const speech = fakeSpeech()
    const reader = useReadAloud(speech)
    reader.start(SENTENCES, 2)
    expect(speech.said).toEqual(['Three.'])
    await speech.finish()
    expect(reader.current.value).toBeNull()
  })

  it('goes no further once stopped', async () => {
    const speech = fakeSpeech()
    const reader = useReadAloud(speech)
    reader.start(SENTENCES)
    reader.stop()
    await nextTick()
    expect(reader.current.value).toBeNull()
    expect(speech.said).toEqual(['One.'])
    expect(speech.speaking.value).toBe(false)
  })
})
