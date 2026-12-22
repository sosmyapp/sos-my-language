/** A conversation topic: the situation the tutor plays out and the line that opens it. */
export interface Topic {
  id: number
  title: string
  situation: string
  opener: string
  /** Added by the learner, so it can be removed; the built-in topics cannot. */
  custom: boolean
  /** What a built-in topic is shown under; null for the learner's own. */
  category: string | null
  /** For a topic made from a text: the summary of it that the partner knows. Null otherwise. */
  background: string | null
  /** For a task of the speaking part of the language's exam: the levels the exam asks it at. */
  levels: string[]
  /** How it goes at each of those levels; empty for every other topic. */
  tasks: Record<string, ExamTask>
}

/** What the exam shows the learner for a task: what a picture shows (in the learner's own
 * language), figures (a caption, then rows of "label | value"), a text to read, or points under a
 * heading. */
export interface Card {
  kind: 'scene' | 'data' | 'text' | 'points'
  lines: string[]
}

/** A task of the speaking part of the exam at a level. */
export interface ExamTask {
  /** The exam of the level, by its own name. */
  exam: string
  /** The part of the exam, as the exam names it ("Part 2", "Teil 1"). */
  part: string
  /** How long the learner speaks in it; 0 where the exam does not say. */
  seconds: number
  opener: string
  card: Card | null
}

/** How a line was spoken, measured from the audio by the local Whisper model. */
export interface Delivery {
  /** 0-100: how confidently the words were recognized, a proxy for clear pronunciation. */
  clarity: number
  unclearWords: string[]
  wordsPerMinute: number | null
}

export interface Correction {
  original: string
  improved: string
  explanation: string
}

/** One line of the conversation in progress. */
export interface Message {
  role: 'tutor' | 'learner'
  text: string
  /** Learner lines only: the tutor's fix, or null when the line was fine or not reviewed yet. */
  correction?: Correction | null
  /** Learner lines only. */
  delivery?: Delivery | null
}

/** A review of a whole conversation, written when the learner wraps it up. */
export interface Review {
  summary: string
  /** What went well, and what to work on next; a few short sentences each. */
  strengths: string[]
  focus: string[]
  /** Expressions that would have fit the conversation, with what they mean. */
  phrases: { expression: string; note: string }[]
}

/** A line of a saved conversation, as the backend returns it. */
export interface SavedMessage {
  role: 'tutor' | 'learner'
  text: string
  correction: Correction | null
  delivery: { clarity: number; unclear_words: string[]; words_per_minute: number | null } | null
}

/** A saved conversation with all its lines. */
export interface SavedConversation {
  id: number
  /** The code of the language it is held in ("en", "de"). */
  language: string
  /** Null once the topic it was held on has been removed. */
  topic_id: number | null
  title: string
  situation: string
  started_at: string
  /** Whether the learner speaks or writes in it. */
  mode: Mode
  /** The CEFR level it is held at; null for one held slightly above the learner. */
  level: Level | null
  messages: SavedMessage[]
  /** Written when the conversation is wrapped up; null until then. */
  review: Review | null
  /** The background of the topic it was held on, if that was made from a text. */
  background: string | null
}

/** A saved conversation in the history list. */
export interface ConversationSummary {
  id: number
  language: string
  topic_id: number | null
  title: string
  started_at: string
  mode: Mode
  /** How many times the learner said or wrote something, and how many of those lines were corrected. */
  turns: number
  corrections: number
}

/**
 * A sentence to practise again: a correction made in a saved conversation, or a sentence got
 * wrong in pattern practice.
 */
/** A better way of saying something, to be learned (from a conversation or a pattern), or a
 * sentence of a video not said right after it. */
export type CorrectionKind = 'expression' | 'shadowing'

export interface SavedCorrection {
  id: string
  kind: CorrectionKind
  /** Where it comes from: one of the four is set, or none for a video or a text since deleted. `title` is the conversation's, the pattern's, the video's, or that of the text's task. */
  conversation_id: number | null
  pattern_id: string | null
  video: number | null
  writing: number | null
  /** For a sentence of a video not said right after it: where it stands in the video. */
  position: number | null
  title: string
  /** For a pattern mistake: the sentence that was to be said in the language practised. */
  prompt: string | null
  original: string
  improved: string
  explanation: string
  /** How many times the better sentence was said right, and when it last was. */
  practiced: number
  practiced_at: string | null
  /** How many times it was written right. */
  written: number
}

/** How sentences are practised: said aloud, or written. */
export type Mode = 'speaking' | 'writing'

/** How the learner has done on a pattern in one mode: the finished rounds, and the score of the last one. */
export interface Progress {
  sessions: number
  last_correct: number | null
  last_total: number | null
  practiced_at: string | null
}

/** A sentence pattern and how the learner has done on it, by speaking and by writing. */
export interface PatternStatus extends Progress {
  id: string
  /** CEFR level, A1 to C2. */
  level: string
  pattern: string
  use: string
  example: string
  /** The progress of its own is that of speaking; this is that of writing. */
  written: Progress
  /** Made by the learner from a sentence of a video; its level is "Yours". */
  custom: boolean
  /** Where that sentence is, while the video is still saved. */
  video: number | null
  position: number | null
}

/** One sentence of a round: shown in the learner's language, said in the language practised. */
export interface Exercise {
  prompt: string
  answer: string
}

/** One sentence of a video, with the seconds between which it is said. */
export interface VideoLine {
  start: number
  end: number
  text: string
}

/** A sentence of a saved video, and how the learner has done at shadowing it. */
export interface SavedVideoLine extends VideoLine {
  id: number
  /** How often it was shadowed, and the best score so far (0-100); null before the first try. */
  shadowed: number
  best: number | null
  /** The same for writing it down as heard. */
  written: number
  best_written: number | null
}

/** How one try at saying a sentence after the video went. */
export interface Shadowed {
  /** The share of the sentence's words that were heard, 0-100. */
  accuracy: number
  /** The sentence word by word, with whether each was heard. */
  words: { text: string; heard: boolean }[]
  shadowed: number
  best: number
}

/** A sentence found in the saved subtitles. */
export interface VideoHit {
  id: number
  /** The saved video it is in (our id and YouTube's), and where. */
  video: number
  video_id: string
  title: string
  position: number
  start: number
  text: string
}

/** A saved video in the list. */
export interface VideoSummary {
  id: number
  /** YouTube's own id of the video. */
  video_id: string
  title: string
  channel: string
  language: string
  /** The subtitles were made automatically by YouTube. */
  generated: boolean
  added_at: string
  sentences: number
  /** The CEFR level of what is said in it, A1 to C2; null while it has none. */
  level: string | null
}

/** A saved video with its sentences. */
/** A YouTube video like a saved one, found to study with next; not saved until it is added. */
export interface VideoSuggestion {
  video_id: string
  title: string
  channel: string
  /** Its length in seconds, when YouTube gives it. */
  duration: number | null
  /** The CEFR level its subtitles were estimated at. */
  level: string
  /** Whether its subtitles were made automatically by YouTube. */
  generated: boolean
}

export interface Video extends Omit<VideoSummary, 'sentences'> {
  lines: SavedVideoLine[]
}

/** A video's sentences in the learner's language, by the id of each sentence. */
export interface VideoTranslation {
  language: string
  lines: { line: number; text: string }[]
  /** Sentences left without a translation; asking again tries them again. */
  missing: number
}

/** A theme of the pages by its daisyUI name; empty follows the system's light or dark mode. */
export type Theme = '' | 'sos' | 'sos-night'

/** A CEFR level, from beginner to mastery. */
export type Level = 'A1' | 'A2' | 'B1' | 'B2' | 'C1' | 'C2'

export type Phase = 'idle' | 'transcribing' | 'thinking' | 'reviewing'

/** A model the app downloads on first use, and how far its download is. */
export interface ModelStatus {
  id: 'speech-to-text' | 'voice'
  label: string
  state: 'missing' | 'downloading' | 'ready' | 'error'
  /** Bytes on disk so far, and the expected size when it is known. */
  downloaded: number
  total: number | null
  error: string | null
}

/** The AI model in use. The API key never reaches the page, only its last characters. */
export interface LLMSettings {
  model: string | null
  source: 'app' | 'env' | null
  key_hint: string | null
}

/** A voice the partner can speak with. */
export interface VoiceStatus {
  id: string
  label: string
  /** Bytes downloaded the first time it is chosen, and whether that has happened. */
  size: number
  downloaded: boolean
  chosen: boolean
}

/** A language the app teaches. */
export interface LearningLanguage {
  /** What it is kept under ("de"), its name in English ("German"), and its own ("Deutsch"). */
  code: string
  name: string
  native: string
  /** The browser voice that reads its lines when the app's own voice cannot. */
  locale: string
  /** A line to hear a voice with. */
  sample: string
  chosen: boolean
}

// A word the learner tapped, explained in their own language for the sentence it was in.
export interface WordLookup {
  word: string
  // The dictionary form, in the language being learned.
  lemma: string
  // Its plural or irregular forms, written short, or "".
  forms: string
  // How the phrase or the dictionary form is said, in IPA, without slashes around it; or "".
  pronunciation: string
  // The phrase the word belongs to in that sentence, or "".
  phrase: string
  part_of_speech: string
  meaning: string
  // The sentence in the learner's language ("" when that is the language learned), and the
  // words of it that stand for the tapped word.
  translation: string
  in_translation: string
  // The id it is saved as in the learner's list of words, or null.
  saved: number | null
}

// A word in the learner's list, with the sentence it was saved from and what it means there.
export interface SavedWord {
  id: number
  // The phrase it belongs to, or else its dictionary form.
  headword: string
  word: string
  sentence: string
  lemma: string
  forms: string
  pronunciation: string
  phrase: string
  part_of_speech: string
  meaning: string
  translation: string
  in_translation: string
  saved_at: string
  // The sentence of a video it was saved from, and where that is, while the video is still saved.
  line: number | null
  video: number | null
  video_title: string | null
  position: number | null
  start: number | null
  // The sentence of a reading it was saved from, and that reading, while it is still kept.
  reading_line: number | null
  reading: number | null
  reading_title: string | null
}

/** Another app of the SOS series, as the site describes it. */
export interface OtherApp {
  slug: string
  name: string
  tagline: string
  summary: string
  url: string
  /** The image itself (a data address); null when it could not be loaded. */
  icon: string | null
  platforms: string[]
}

declare global {
  interface Window {
    /** What the desktop app does for the page (see desktop/src/preload.ts); missing in a browser. */
    desktop?: {
      savePdf(name: string): Promise<boolean>
      /** The newer release, if any, and whether the app can install it itself. */
      checkForUpdates?(): Promise<{ version: string; installable: boolean } | null>
      /** Installs the newer release and restarts, or opens its download page. */
      installUpdate?(): Promise<void>
    }
  }
  /** The app's version from package.json, put in by Vite. */
  const __APP_VERSION__: string
}

/** A text written for the learner to read, as listed. */
export interface ReadingSummary {
  id: number
  title: string
  // What the learner asked it to be about, in any language.
  topic: string
  level: Level
  created_at: string
}

/** A sentence of a reading; a word saved from it leads back to it by its id. */
export interface ReadingSentence {
  id: number
  text: string
}

/** A reading's sentences in the learner's language, and what its words to learn mean in it. */
export interface ReadingTranslation extends VideoTranslation {
  words: { word: string; meaning: string }[]
}

export interface Reading extends ReadingSummary {
  // The sentences of each paragraph, in order.
  paragraphs: ReadingSentence[][]
  // The words of it worth learning at its level, as they are written in it.
  words: string[]
}

/** What the length of a text the learner writes is counted in. */
export type WritingUnit = 'words' | 'characters'

/** A task there is, with its length and time (0 where there is none). */
export interface WritingTask {
  part: string
  kind: string
  least: number
  most: number | null
  minutes: number
}

/** The tasks of the writing part of the exam of a level, and the kinds of free writing. */
export interface WritingLevel {
  level: Level
  exam: string
  /** False where the exam has no writing part like this: the tasks are then the app's own. */
  in_exam: boolean
  tasks: WritingTask[]
  free: WritingTask[]
}

/** A task to write a text for, and the text, as listed. */
export interface WritingSummary {
  id: number
  /** Empty for a text without a task, until something is written. */
  title: string
  level: Level
  /** What is to be written ("An email"), a built-in text of the backend. */
  kind: string
  /** The exam and the part of it the task is like; the part is empty for a task of the app's own. */
  exam: string
  part: string
  /** Whether it is free writing, not a task like one of the exam. */
  free: boolean
  created_at: string
  /** Whether the text was handed in. */
  done: boolean
}

export type Verdict = 'met' | 'partly' | 'missed'

export interface WritingNote {
  verdict: Verdict
  note: string
}

export interface WritingFeedback {
  summary: string
  /** How each point of the task was covered, by its number (from 1). */
  points: (WritingNote & { number: number })[]
  structure: WritingNote
  style: WritingNote
  vocabulary: WritingNote
  grammar: WritingNote
  corrections: Correction[]
  /** An example answer: the sentences of each paragraph. */
  example: string[][]
}

export interface Writing extends WritingSummary {
  unit: WritingUnit
  /** How long the text is to be: about `least` when `most` is the same, at least that without a `most`. */
  least: number
  most: number | null
  minutes: number
  task: {
    title: string
    instructions: string[]
    points: string[]
    /** What is given to write about: the sentences of each paragraph of a text, or figures, or
     * what pictures show, in the learner's own language. */
    material: string[][]
    table: { label: string; value: string }[]
    pictures: string[]
    /** The task in the learner's own language; empty when that is the one practised. */
    own: string
  }
  text: string
  /** Null until the text is handed in. */
  feedback: WritingFeedback | null
}
