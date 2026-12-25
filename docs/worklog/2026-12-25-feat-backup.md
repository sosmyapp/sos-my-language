---
title: "feat: move everything the learner keeps to another device"
date: 2026-12-25
branch: feat/backup
request-source: Claude Code chat, 2026-12-25
---

## Request

Use what is kept in the app on another device, as SOS My Feed can since its v0.16.0. So far the only
way was to copy the data folder by hand, which replaces what is on the other computer, carries the
API key along, and is not possible on Android.

## Changes

- **The file** (`backend/app/backup.py`, `GET /api/backup`): JSON with a format name and a version,
  holding what is kept in every language practised: own topics, conversations, videos with their
  subtitles, readings, writings, words and their explanations, own patterns, progress, mistakes, and
  settings. The AI model and its key are left out, since the file may travel by mail or through a
  cloud; so are the voices, which suit one device and not another.
- **Links between the parts**: rows refer to each other by ids that stand for other things on
  another device. The file keeps the ids of the device it was made on, and importing links the parts
  anew, including the `own-<id>` of the learner's own patterns. The mistakes of a removed pattern get an
  id that no pattern has, so that they do not end up with another one.
- **Importing adds** (`POST /api/backup`) and removes nothing, so a file can be imported twice.
  Practice counts as on the device where it went further. A conversation or draft that went on elsewhere
  goes on here; one that went on differently in both stays as it is here. A draft gives way to the
  same text handed in. The cost is that a removal is not carried over: an item removed on one
  device comes back from a file that still holds it.
- **Settings only when asked for**, with a checkbox that is off at first.
- **What a file may hold is checked** by the models the routes already use, and a file with a bad part
  is refused whole. The file is sent as text, so that one of a newer version, or with a language this
  version does not teach, is recognised and refused with a message that says so.
- **Android**: the app can save a file of the pages and let the learner choose one, as SOS My Feed does.
- **Faster on Android**: `plain.py` worked out the fields of a model anew for every object. They are
  now read once, which makes a large backup about four times as fast on a computer.
- **Pages**: a Backup section under Settings, in the 19 languages (AI translations but for English
  and Korean). Saving a file is now in one place (`saveFile.ts`, a structural commit first).
- **README** and **README.ko** say how to move to another device.

Rejected: copying `app.db` whole, which would replace what is on the other device and carry the key.

## Verification

- Backend tests over both HTTP and the bridge, frontend tests and build, desktop tests and type check,
  and the Android unit tests and lint.
- On a phone with Android 13, in a test copy of the app next to the installed one, with made-up data:
  a backup made by the backend on a computer was imported through the phone's file chooser, exported
  there, and imported on a computer again. All but the settings, which were not asked for, was the same
  after the round trip. A file that is not a backup was refused, a cancelled choice did no harm, and the
  settings were taken over when asked for.
- In headless Chrome: importing a file and downloading the export.
- A far larger backup than usual (60 videos with 24,000 sentences, 9,000 messages, 7 MB) took about
  26 seconds to import on that phone, a budget model, and about one second on a computer. The page
  shows that it is busy meanwhile.
- Not tried: the packaged desktop app.
