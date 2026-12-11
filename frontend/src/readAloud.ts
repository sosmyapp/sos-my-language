import { ref, watch, type Ref } from 'vue'

/** What reads a text aloud, as `useSpeech` does: `speaking` is true while it is being said. */
export interface Voice {
  speaking: Ref<boolean>
  speak(text: string): unknown
  stop(): void
}

/** Reads sentences aloud as a video's page plays them: one at a time from the sentence it is at
 * (`place`), or on to the end while `on` is true. Pausing keeps the place, so reading goes on
 * from there. */
export function useReadAloud(voice: Voice) {
  const place = ref(0)
  const playing = ref(false)
  const on = ref(false)
  let sentences: string[] = []

  function say(at: number) {
    place.value = at
    playing.value = true
    void voice.speak(sentences[at])
  }

  // A sentence said to the end: the next one follows while playing on.
  watch(voice.speaking, (now, was) => {
    if (!was || now || !playing.value) return
    if (on.value && place.value + 1 < sentences.length) say(place.value + 1)
    else playing.value = false
  })

  /** Takes the sentences of a text, at its first one. */
  function load(texts: string[]) {
    pause()
    sentences = texts
    place.value = 0
  }

  /** Reads the sentence at `at`, or at the place. */
  function play(at = place.value) {
    if (sentences.length) say(Math.min(Math.max(at, 0), sentences.length - 1))
  }

  function pause() {
    playing.value = false
    voice.stop()
  }

  /** Moves to the sentence `by` before or after, and reads it when reading. */
  function step(by: number) {
    const at = Math.min(Math.max(place.value + by, 0), Math.max(sentences.length - 1, 0))
    if (playing.value) say(at)
    else place.value = at
  }

  return { place, playing, on, load, play, pause, step }
}
