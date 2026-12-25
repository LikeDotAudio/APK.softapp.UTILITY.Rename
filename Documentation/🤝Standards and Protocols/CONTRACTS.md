# Contracts: UTILITY.Rename

This repository keeps one contract: the OS display that names it as a launcher.

| Contract | Where kept |
|---|---|
| Exactly one `PODS/POD.THIN/OS/*/display.json` has `"launcher": "APK:Softapps/MANAGEMENT_AND_UTILITIES/UTILITY.Rename"` | `tools/check-launcher.py:53` |
| This folder has no `display.json` of its own | `tools/check-launcher.py:55` |
| The generated snapshot has a tile with the display name, icon and route `#/scanalyzer-rename` | `tools/check-launcher.py:72` and the lines after it |
| Exit code 0 when all checks pass, or when the tool runs outside the monorepo; 1 when a check fails | `tools/check-launcher.py` `main` |

## The window the tile opens
Held by the OS display, not by this repository (`PODS/POD.THIN/OS/Scanalyzer Rename/display.json`):

| Field | Value |
|---|---|
| id | `Scanalyzer_Rename` |
| name / icon | Rename / 🔡 |
| group / subGroup | Data Process / 4 - Produce |
| app | `APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/rename` |
| topic | `APK.audio/Gui/Display/Scanalyzer_Rename` |

The `?solo=1#/<tab>` address form is documented in `Web_Front/src/soloWindow.ts` of SCANALYZER.Like.audio.

## Stored settings
The Rename screen (not this repository) keeps the three field lists in browser local storage:
`scanalyzer_rename_subfolders`, `scanalyzer_rename_prepend`, `scanalyzer_rename_append`
(`RenameTab.tsx:41-43`).

## Output scripts
`rename_samples.sh`, `rename_samples.ps1` or `rename_samples.py` (`Web_Front/src/renameScript.ts:109-111`).

## `tools/check-launcher.py`
| Contract | Value | Kept at |
|---|---|---|
| Arguments and environment | None; run `python3 tools/check-launcher.py` | `tools/check-launcher.py:18` |
| Monorepo detection | The first parent that holds `PODS/POD.THIN/OS`; else it prints `skip:` and exits 0 | `tools/check-launcher.py:31-34` |
| Portal path compared | `APK:Softapps/` plus this folder's path under `PODS/POD.THIN/Softapps` | `tools/check-launcher.py:36-37` |
| Route rule | `#/` plus the display `id` in lower case, other characters changed to `-` | `tools/check-launcher.py:60` |
| Snapshot read | `PODS/POD.THIN/OS/system/project-apps.json`, node whose `path` is this repo path; `name`, `icon`, `route` compared | `tools/check-launcher.py:71-77` |
| Output lines | `ok    …` or `FAIL  …`, one per check | `tools/check-launcher.py:41-44` |

## Audit coverage
Read in full: `README.md`, `tools/check-launcher.py`, and the OS display `Scanalyzer Rename/display.json` (outside this repo).
Not read: `Documentation/` other than this file.
