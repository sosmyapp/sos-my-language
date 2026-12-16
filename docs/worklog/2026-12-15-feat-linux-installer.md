---
title: Build and release the desktop app for Linux (AppImage and deb)
date: 2026-12-15
branch: feat/linux-installer
request-source: Claude Code chat, 2026-12-15
---

## Request

Make a Linux version of the desktop app, following the change that did the same in the sibling
app SOS My Feed: releases had installers for macOS, Windows, and Android, and Linux users had to
run the app from source.

## Changes

- **Packages** (`desktop/package.json`): electron-builder now builds an AppImage and a Debian
  package for 64-bit PCs (x64), named `SOS-My-Language-<version>-x86_64.AppImage` and
  `SOS-My-Language-<version>-amd64.deb` like the other downloads. The deb names a maintainer
  (the project's GitHub page, no personal address), its menu entry is in the `Education`
  category, and `desktopName` ties the window to its menu entry, so the desktop shows the app's
  icon for it.
- **Libraries the deb needs**: electron-builder's default `Depends` leaves out `libasound2` and
  `libgbm1`, without which Electron stops at launch (found in SOS My Feed). The deb lists them,
  with `libasound2t64` as the alternative for Ubuntu 24.04.
- **Install folder without spaces** (`desktop/scripts/dist.mjs`): the deb installs into
  `/opt/<product name>`, and from `/opt/SOS My Language` Chromium's setuid sandbox helper cannot
  start the app. On Linux, `npm run dist` and `npm run package` pass
  `-c.productName=sos-my-language` to electron-builder, so only the files are named
  `sos-my-language`; the window title, the menu entry (`linux.desktop.entry.Name`), and the data
  folder `~/.config/SOS My Language/` keep the product name. Rejected: renaming the product
  everywhere, which would change the macOS bundle name that the updater and the install
  instructions depend on.
- **uv for Linux** (`desktop/scripts/fetch-uv.mjs`): the pinned uv 0.13.9 gains its
  `x86_64-unknown-linux-gnu` build and SHA-256. Python is not shipped: as on macOS, uv downloads
  it on the first launch.
- **Speech and microphone**: no code change. The speech packages (faster-whisper, kokoro-onnx,
  Piper, Supertonic) run on ONNX Runtime and CTranslate2, which have Linux x86-64 wheels; no
  PyTorch (and no CUDA download) is involved. The models go to the data folder as on the other
  systems. Linux has no microphone permission for desktop apps, so `microphoneSettings` already
  returns nothing to open there.
- **Caches kept in the app's folder** (`desktop/src/backend.ts`): on Linux, onnxruntime wrote
  `~/.cache/Microsoft/DeveloperTools/.onnxruntime/`, though the app keeps everything it puts on
  disk in its own folder (found by running the deb in a container; it does not happen on macOS).
  The packaged app now starts the backend with `XDG_CACHE_HOME` set to `<app folder>/cache`,
  which onnxruntime follows (checked in a `python:3.13-slim` container). The speech models are
  unaffected: the backend already downloads them to explicit folders under `data/`. Only the
  caches that the desktop's own libraries keep for every app (fontconfig, Mesa, dconf) remain in
  `~/.cache`, which the README now says.
- **Updates**: unchanged code. On Linux, as on Windows, the app says a new version is out and
  opens the download page.
- **CI** (`.github/workflows/ci.yml`): a `linux` job starts the server the way the installed app
  does on the shipped uv, builds both packages, checks what they hold and the deb's `Depends`,
  and keeps them as an artifact for 7 days.
- **Release** (`.github/workflows/release.yml`, `.github/scripts/release-notes.sh`): a `linux`
  job adds the AppImage and the deb to the release; the release notes say how to install them.
- **Docs**: `README.md`, `README.ko.md`, and `docs/git-workflow/versioning.md` describe the Linux
  packages, the data folder `~/.config/SOS My Language/`, the microphone, and updating on Linux.
  Both READMEs say the AppImage may be stopped by Ubuntu 24.04's sandbox restrictions and
  recommend the deb there; this is a known Electron issue that was not reproduced here.

## Verification

- `cd desktop && npm test` (63 tests, new: the Linux targets, names, maintainer, dependencies,
  menu entry, the build arguments per system, and `XDG_CACHE_HOME`) and `npx tsc --noEmit` pass.
- Built in a `node:22-bookworm` container (linux/amd64): `npm run dist -- --publish never`
  fetched the Linux uv (checksum matched) and produced both packages; the deb is named
  `sos-my-language`, installs into `/opt/sos-my-language/`, and lists the dependencies above.
- Deb, installed with `apt install` in a fresh `node:22-bookworm` container (linux/amd64) and run
  as a normal user under Xvfb with the sandbox on (`--security-opt seccomp=unconfined`, so that
  the container allows user namespaces as a desktop does; with Docker's default profile the
  Chromium zygote cannot start, which says nothing about a desktop): it installed a menu entry
  named "SOS My Language" running `/opt/sos-my-language/sos-my-language`, the first launch
  downloaded Python and the packages, and the backend answered `/api/topics` and the page with
  `200 OK` within about a minute. Data went to `~/.config/SOS My Language/`.
- In the installed app's venv, `faster_whisper`, `ctranslate2`, `kokoro_onnx`, `onnxruntime`,
  `piper`, `supertonic`, and `av` import on Linux.
- Rebuilt and rerun after the cache fix: `~/.cache/Microsoft/` is no longer written; the app's
  folder has `cache/`, and `~/.cache` holds only `fontconfig`, `mesa_shader_cache`, and `dconf`.
- The AppImage was built but not run.
- Not tried on a desktop by hand, and speaking into a microphone was not tried.
