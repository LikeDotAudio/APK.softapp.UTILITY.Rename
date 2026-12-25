# Architecture — UTILITY.Rename

| Piece | Where |
|---|---|
| The window | `PODS/POD.THIN/OS/Scanalyzer Rename/display.json` — id `Scanalyzer_Rename`, topic `APK.audio/Gui/Display/Scanalyzer_Rename` |
| What it opens | the page `APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/rename` |
| This folder's tile | generated: that display's `"launcher": "APK:Softapps/MANAGEMENT_AND_UTILITIES/UTILITY.Rename"`, read by `launcher_mirrors()` and used by `walk_project()` as the manifest of a folder with no `display.json` of its own (`PODS/POD.THIN/WEB.OsApi/SRC/osapi/apps.py:235`, `walk_project` at line 270) |
| Snapshot | `PODS/POD.THIN/OS/system/project-apps.json`, written by `PODS/POD.THIN/WEB.OsApi/SRC/build_os_manifests.py` |

The match is on the portal path as a suffix of the walked path, so the same `launcher` finds this folder in a checkout (`PODS/POD.THIN/Softapps/MANAGEMENT_AND_UTILITIES/UTILITY.Rename`) and in the image (`Softapps/MANAGEMENT_AND_UTILITIES/UTILITY.Rename`).
