---
title: "fix: count the areas of a topic suggestion by their whole line in the tests"
date: 2026-12-11
branch: fix/flaky-reading-areas-test
request-source: CI of the v0.13.0 release PR, 2026-12-11
---

## Request

The backend tests failed on CI for the v0.13.0 release PR, though they passed locally. Find out why and fix it.

## Changes

- The tests of the suggested topics (#42) count how many areas the prompt names. They counted an area as named when its name followed by " —" appeared anywhere in the prompt.
- Two areas end another's name: "sport" ("transport") and "history" ("food and its history"). When the longer one was drawn, the shorter was counted as well, and the count was six instead of five. Over 2000 draws this happened 401 times, so about one run in five failed.
- The helper now matches an area only as a line of its own (`\n- area —`), as the prompt lists them. The app is unchanged.

## Verification

- Over 2000 random draws of `_pairs(ANY_AREAS)`, the new helper always counts five areas; the old one miscounted 401 times.
- `cd backend && uv run pytest`: 600 passed.
