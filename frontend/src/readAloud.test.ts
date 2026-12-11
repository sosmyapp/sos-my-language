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
  it('reads the sentence it is at, and stops there', async () => {
    const speech = fakeSpeech()
    const reader = useReadAloud(speech)
    reader.load(SENTENCES)
    reader.play()
    expect(reader.playing.value).toBe(true)
    await speech.finish()
    expect(speech.said).toEqual(['One.'])
    expect(reader.playing.value).toBe(false)
    expect(reader.place.value).toBe(0)
  })

  it('reads on to the end when playing on', async () => {
    const speech = fakeSpeech()
    const reader = useReadAloud(speech)
    reader.load(SENTENCES)
    reader.on.value = true
    reader.play()
    await speech.finish()
    expect(reader.place.value).toBe(1)
    await speech.finish()
    await speech.finish()
    expect(speech.said).toEqual(SENTENCES)
    expect(reader.playing.value).toBe(false)
    expect(reader.place.value).toBe(2)
  })

  it('goes on from where it was paused, not from the start', async () => {
    const speech = fakeSpeech()
    const reader = useReadAloud(speech)
    reader.load(SENTENCES)
    reader.on.value = true
    reader.play()
    await speech.finish()
    reader.pause()
    await nextTick()
    expect(reader.playing.value).toBe(false)
    expect(speech.speaking.value).toBe(false)
    expect(reader.place.value).toBe(1)
    reader.play()
    expect(speech.said).toEqual(['One.', 'Two.', 'Two.'])
  })

  it('moves to the sentence before or after, and reads it when reading', async () => {
    const speech = fakeSpeech()
    const reader = useReadAloud(speech)
    reader.load(SENTENCES)
    reader.step(1)
    expect(reader.place.value).toBe(1)
    expect(speech.said).toEqual([])
    reader.play()
    reader.step(1)
    await nextTick()
    expect(speech.said).toEqual(['Two.', 'Three.'])
    expect(reader.place.value).toBe(2)
    reader.step(1)
    expect(reader.place.value).toBe(2)
    reader.pause()
    reader.step(-5)
    expect(reader.place.value).toBe(0)
  })

  it('reads from a sentence chosen', () => {
    const speech = fakeSpeech()
    const reader = useReadAloud(speech)
    reader.load(SENTENCES)
    reader.play(2)
    expect(speech.said).toEqual(['Three.'])
    expect(reader.place.value).toBe(2)
  })

  it('starts again from the first sentence of another text', () => {
    const speech = fakeSpeech()
    const reader = useReadAloud(speech)
    reader.load(SENTENCES)
    reader.step(2)
    reader.load(['Other.'])
    expect(reader.place.value).toBe(0)
  })
})
