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
- **Settings**: a "Version" card above "Open source", laid out as in the other SOS apps: "You have version x.y.z.", a "Check for updates" button, and the result in a coloured notice below it.
  - The result is shown on the page, in the learner's language: that the app is up to date, or which version is out. The desktop app's own dialogs (of its menu's **Check for Updates…**) are in English, so the button does not use them: the page asks the desktop app over the preload bridge (`check-for-updates`), which looks for the release without a dialog, and when there is one shows "Update and restart" where the app can replace itself, or "Download" where it cannot (`install-update` then installs it as the menu does, or opens its download page).
  - Elsewhere (Android, a browser) the page asks GitHub for the latest release of this repository and says either that the app is up to date or which version is out, with a link to its release page. Versions are compared by their numbers (0.10.0 is newer than 0.9.9).
- Texts of the card in every language of the pages; README and README.ko describe the button.

## Verification

- `frontend`: `npm test` (new `version.test.ts`: the version is package.json's, newer versions are told by their numbers, a newer release is found with its page, the latest one gives nothing, a refused request says why) and `npm run build`.
- `desktop`: `npm test` and `npx tsc --noEmit`.
- `backend`: `uv run pytest`.
