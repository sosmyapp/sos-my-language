import { ref, watch, type Ref } from 'vue'

/** What reads a text aloud, as `useSpeech` does: `speaking` is true while it is being said. */
export interface Voice {
  speaking: Ref<boolean>
  speak(text: string): unknown
  stop(): void
}

/** Reads sentences aloud one after another, with the one being read in `current` (null while
 * none is). Each starts when the one before it has been said. */
export function useReadAloud(voice: Voice) {
  const current = ref<number | null>(null)
  let sentences: string[] = []

  function read(at: number) {
    if (at >= sentences.length) {
      current.value = null
      return
    }
    current.value = at
    void voice.speak(sentences[at])
  }

  watch(voice.speaking, (now, was) => {
    if (was && !now && current.value !== null) read(current.value + 1)
  })

  function start(texts: string[], from = 0) {
    sentences = texts
    read(from)
  }

  function stop() {
    current.value = null
    voice.stop()
  }

  return { current, start, stop }
}
