# Principles — UTILITY.Rename

This repo is a launcher manifest; the code it opens is the `rename` tab of Scanalyzer (`PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/`). Every file below is relative to that `Web_Front/`. Ecosystem rules are cited, not copied: [Soft Apps](../../../../../../../Documentation/%F0%9F%8F%9BPhilosophy/Soft%20Apps/readme.Soft%20Apps.md), [Data handoff](../../../../../../../Documentation/%F0%9F%8F%9BPhilosophy/DATA%20HANDOFF%20PHILOSOPHY.md).

← [Wiki home](../README.md)

| Principle | Kept by | Where it breaks |
|---|---|---|
| **Never touch the files from the browser — hand over a script.** The tab only plans; what leaves it is a bash, PowerShell or Python script the user reads and runs. | `buildScript()` in `src/renameScript.ts` (line 107) | — |
| **Keep going on an error.** Each generated line logs its own failure to `rename_errors.log` and the script moves on; in move-with-resample mode the source is removed only after `ffmpeg` succeeds. | `src/renameScript.ts` lines 31–46 (bash), 57 on (PowerShell), `pythonScript` (line 75) | — |
| **Names come from measurement.** Every token is a field the analyzer already wrote (pitch, BPM, timbre, cluster…); nothing is typed per file. | `tokenValue()` (line 26) and `generateNewName()` (line 83) in `src/renameConfig.ts` | — |
| **Remember the user's recipe.** Subfolder, prepend and append slots persist in `localStorage` (`scanalyzer_rename_*`). | `src/components/RenameTab/RenameTab.tsx` lines 32–34 | — |
| **One app, many windows.** This repo is a manifest, not a copy: every Scanalyzer screen is the same build opened with `?solo=1#/<tab>`. | `src/soloWindow.ts` (line 30); `TAB_IDS` in `src/App.tsx` (line 33) | — |
| **Say only what is true about the bus.** | — | `display.json` declares `APK.audio/Gui/Display/Scanalyzer_Rename` as a data channel; the Scanalyzer front end has no MQTT client and publishes nothing there. Its only ways out are the downloaded script and the parent-frame `postMessage` (`{ apkos: 'scanalyzer', … }`, `soloWindow.ts` line 41). `dataOut` omits the Python script the code also offers. |
