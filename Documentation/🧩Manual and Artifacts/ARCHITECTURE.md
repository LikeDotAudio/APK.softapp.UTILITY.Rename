# Architecture — UTILITY.Rename

← [Wiki home](../README.md)

## What is in this repo

Two files: `display.json` (launcher id `Scanalyzer_Rename`, group `Scanalyzer`, sub-group
`4 · Produce`, class `execution`) and `README.md`. No code. The launcher opens

    APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/rename

## How it works (in Scanalyzer's `Web_Front/`)

1. **Open.** `?solo=1` sets `SOLO` in `src/soloWindow.ts` (line 28), so the build draws one
   screen inside an APK:OS window; `#/rename` picks the tab from `TAB_IDS` in `src/App.tsx`.
   Without `?solo=1` the same URL opens full Scanalyzer with its tab strip.
2. **Input.** The rows Scanalyzer has already analyzed (`filteredData`). The tab analyzes no
   audio itself.
3. **Compose.** `src/components/RenameTab/RenameTab.tsx` lays out token slots (subfolders,
   prepend, append) over a virtualized preview. `src/renameConfig.ts` defines the tokens
   (`TOKEN_LABELS`, line 6), reads each from a row (`tokenValue`) and builds the new name
   (`generateNewName`). Slots persist in `localStorage`.
4. **Hand over.** `buildScript(plan, kind, mode, resample)` in `src/renameScript.ts` writes
   `bash`, `powershell` or `python` text in `copy` or `move` mode, optionally resampling
   with `ffmpeg -ar <rate>` and a bit depth (`keep`/`16`/`24`/`32f`). The user downloads and
   runs it; failures go to `rename_errors.log`.

## Data contract (from `display.json`)

| Field | Value | True in code? |
|---|---|---|
| `arraysIn` | `rename_token_rules`, `target_sample_list` | Yes — the slots and `filteredData`. |
| `dataOut` | `bash_rename_script`, `powershell_rename_script` | Partly — a Python script is offered too. |
| `dataChannels` | `APK.audio/Gui/Display/Scanalyzer_Rename`, `apkos/scanalyzer/handoff` | The first is a launcher topic nothing publishes; the second is the `postMessage` contract, not MQTT. |
