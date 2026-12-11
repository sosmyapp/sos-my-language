---
title: "feat: show the app's version in Settings, with a button to check for updates"
date: 2026-12-11
branch: feat/version-in-settings
request-source: Claude Code chat, 2026-12-11
---

## Request

Show the app's own version in Settings, and let the learner check for updates there, like the version card of the other SOS apps ("버전 0.13.0" with a "Check for updates" button).

## Changes

- **Version**: Vite puts the version of `frontend/package.json` into the page at build time (`__APP_VERSION__`); the three version files always match, so it is the version of every part of the app. `frontend/src/version.ts` holds it.
- **Settings**: a card above "Open source" with "Version x.y.z" as its title and a "Check for updates" button.
  - In the desktop app the button runs the app's own check, as **Check for Updates…** in the menu does (`check-for-updates` over the preload bridge), so a newer release is offered and installed the same way, and "up to date" is said in the same dialog.
  - Elsewhere (Android, a browser) the page asks GitHub for the latest release of this repository and says either that the app is up to date or which version is out, with a link to its release page. Versions are compared by their numbers (0.10.0 is newer than 0.9.9).
- Texts of the card in every language of the pages; README and README.ko describe the button.

## Verification

- `frontend`: `npm test` (new `version.test.ts`: the version is package.json's, newer versions are told by their numbers, a newer release is found with its page, the latest one gives nothing, a refused request says why) and `npm run build`.
- `desktop`: `npm test` and `npx tsc --noEmit`.
- `backend`: `uv run pytest`.
