import { describe, expect, it } from 'vitest'
import { clock, lengthAsked, lengthOf } from './writing'

describe('the length of a text', () => {
  it('is counted in words', () => {
    expect(lengthOf(' Hi Sam,\n\nI am  sorry. ', 'words')).toBe(5)
    expect(lengthOf('  \n', 'words')).toBe(0)
  })

  it('is counted in characters with the spaces, without the line breaks', () => {
    expect(lengthOf('저는 학생이에요.\n좋아요.', 'characters')).toBe(13)
  })

  it('is asked for as about, at least, or from … to', () => {
    expect([lengthAsked(80, 80), lengthAsked(25, null), lengthAsked(140, 190)]).toEqual(['≈ 80', '≥ 25', '140–190'])
  })
})

describe('the clock', () => {
  it('shows minutes and seconds, and stops at zero', () => {
    expect([clock(725), clock(59.2), clock(-3)]).toEqual(['12:05', '1:00', '0:00'])
  })
})
