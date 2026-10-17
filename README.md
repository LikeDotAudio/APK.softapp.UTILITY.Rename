# Rename (`UTILITY.Rename`)

> **Type**: `web` Softapp Launcher Manifest Entry  
> **Target App Route**: `APK:Softapps/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/rename`

---

## 📌 Architectural Purpose & Role

This directory serves as a **Softapp Launcher & Manifest Declaration** for the APK.audio WebPortal launcher.

### Why this directory contains no standalone executable source code:
- **UI & Frontend Implementation**: Built directly within the consolidated Single-Page Application (SPA) frontend in [`Scanalyzer.Like.audio`](../SCANALYZER.Like.audio/Web_Front) and loaded via deep-link routes (e.g. `APK:Softapps/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/rename`).
- **Backend / DSP Engine**: Feature extraction and data processing are handled by high-performance Rust WASM engines in `oaRustCore` or centralized Python MQTT storage services.
- **Manifest Definition**: This folder registers `Rename` on the WebPortal launch grid via `display.json`.

---

## ⚙️ Manifest Metadata

- **Description**: EXECUTION: DEVICE UNDER TEST — UCS-shaped batch renaming and folder tree composer with token prepends, appends, and ffmpeg resampling scripts.
- **Arrays In**: `['rename_token_rules', 'target_sample_list']`
- **Data Out**: `['bash_rename_script', 'powershell_rename_script']`
- **Data Channels**: `['APK.audio/Gui/Display/Scanalyzer_Rename', 'apkos/scanalyzer/handoff']`
