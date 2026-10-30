# Rename (`UTILITY.Rename`)

> **Type**: `web` Softapp Launcher Manifest Entry  
> **Target App Route**: `APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/rename`

---

## 📌 Architectural Purpose & Role

This directory is a **Softapp Launcher & Manifest Declaration** for the APK.audio WebPortal launcher. It holds two files: this README and `display.json`.

### Why this directory contains no executable source code
- **UI & logic**: the Rename screen is the `rename` tab of the Scanalyzer single-page app in [`SCANALYZER.Like.audio`](../../SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front):
  - `Web_Front/src/components/RenameTab/RenameTab.tsx` — the screen (token slots, virtualized preview, script download).
  - `Web_Front/src/renameConfig.ts` — the naming tokens (Folder Path, Music Production, Group, Subgroup, Timbre, Instrument Family, Root Note, BPM, Length Tier, Envelope Shape, Distortion, Cluster, Pitch, Brightness, Harmonicity, …) and `generateNewName`.
  - `Web_Front/src/renameScript.ts` — `buildScript`, which writes the plan out as a **bash**, **PowerShell** or **Python** script, in `copy` or `move` mode, optionally resampling through `ffmpeg` (`-ar <rate>`, bit depth `keep`/`16`/`24`/`32f`).
- **Input**: the rows the Scanalyzer has already analyzed (its `filteredData`); the tab does not analyze audio itself.
- **Manifest**: this folder registers `Rename` on the WebPortal launch grid via `display.json` (`id: Scanalyzer_Rename`, group `Scanalyzer`, sub-group `4 · Produce`).

### How it opens
`?solo=1` tells the Scanalyzer build to draw only this one screen inside an APK:OS window (see `Web_Front/src/soloWindow.ts`); `#/rename` selects the tab (`TAB_IDS` in `Web_Front/src/App.tsx`). Without `?solo=1` the same URL opens the full Scanalyzer with its tab strip.

---

## ⚙️ Manifest Metadata

- **Description**: EXECUTION: DEVICE UNDER TEST — UCS-shaped batch renaming and folder tree composer with token prepends, appends, and ffmpeg resampling scripts.
- **Arrays In**: `['rename_token_rules', 'target_sample_list']`
- **Data Out**: `['bash_rename_script', 'powershell_rename_script']` — the code also offers a Python script.
- **Data Channels**: `['APK.audio/Gui/Display/Scanalyzer_Rename', 'apkos/scanalyzer/handoff']`
  - `apkos/scanalyzer/handoff` is not an MQTT topic: it names the `{ apkos: 'scanalyzer', … }` `postMessage` contract between the solo window and its APK:OS parent frame (`soloWindow.ts`).
  - `APK.audio/Gui/Display/Scanalyzer_Rename` is the launcher's display topic; the Scanalyzer front end has no MQTT client and publishes nothing to it.

---

## 🏛 Philosophy
The principles the code follows, and where it shows them:

- **Never touch the files from the browser — hand over a script.** The tab only *plans* a rename; what leaves it is a script the user reads and runs. — `Web_Front/src/renameScript.ts` (`buildScript`)
- **Keep going on an error.** Each generated line logs its own failure (`|| echo "Failed: …" >> rename_errors.log`) and the script moves on to the next file; in move-with-resample mode the source is removed only after `ffmpeg` succeeds (`&& rm`). — `Web_Front/src/renameScript.ts`
- **Names come from measurement.** Every token is a field the analyzer already wrote for the sample (pitch, BPM, timbre, cluster…); nothing is typed per file. — `Web_Front/src/renameConfig.ts` (`tokenValue`)
- **Remember the user's recipe.** Subfolder, prepend and append slots are stored in LocalStorage (`scanalyzer_rename_*`) and restored on load. — `RenameTab.tsx`
- **One app, many windows.** This repository is a manifest, not a copy: every Scanalyzer screen is the same build opened with `?solo=1#/<tab>`. — `Web_Front/src/soloWindow.ts`
- **Where it does not hold:** the manifest declares a bus display topic, but the screen speaks no MQTT; its only way out is the downloaded script and the parent-frame `postMessage`.

The wiki — [start here](Documentation/README.md): [PRINCIPLES](Documentation/%F0%9F%8F%9BPhilosophy/PRINCIPLES.md), [ARCHITECTURE](Documentation/%F0%9F%A7%A9Manual%20and%20Artifacts/ARCHITECTURE.md), [DELIVERY](Documentation/%F0%9F%8C%8DPublishing/DELIVERY.md).

<!-- wiki:smoke -->
**Smoke test** — ✅ PASS 1/1 since 2026-10-30 12:51 EDT — [results](Documentation/%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md)
<!-- /wiki:smoke -->
