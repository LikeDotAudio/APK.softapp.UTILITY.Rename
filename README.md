# 🔡 Rename (`UTILITY.Rename`)

> **Type**: Softapp launcher place — this README, its wiki and one check script (`tools/check-launcher.py`); no manifest.
> **The window**: OS display `Scanalyzer_Rename` — [`PODS/POD.THIN/OS/Scanalyzer Rename/display.json`](../../../OS/Scanalyzer%20Rename/display.json)

The Launch Pad shows a **Rename** tile in this folder. The tile is **generated from the OS display**, not described here: `PODS/POD.THIN/OS/Scanalyzer Rename/display.json` says `"launcher": "APK:Softapps/MANAGEMENT_AND_UTILITIES/UTILITY.Rename"`, and the walker (`launcher_mirrors()` / `walk_project()` in `PODS/POD.THIN/WEB.OsApi/SRC/server.py`) takes that display's name, icon, description, group and stage as this folder's manifest, with `"route": "#/scanalyzer-rename"`. Opening the tile opens the OS window (`OS/Window Manager/launch-app`), which frames the page `APK:Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/rename`.

Until 2026-10-30 this folder carried its own `display.json`, a copy of the OS display with the same id and topic; the two drifted, so the copy went (LOOSE-softapps-12-softapp-folders). It and the README that described it are at commit `a267335`.

## Change it

Edit `PODS/POD.THIN/OS/Scanalyzer Rename/display.json` — the one source — then regenerate the Launch Pad snapshot (`python3 PODS/POD.THIN/WEB.OsApi/SRC/build_os_manifests.py`). Moving this folder means changing that display's `launcher`. `python3 tools/check-launcher.py` (from a monorepo checkout) fails when the display and this folder disagree, or when `project-apps.json` no longer declares it.

**Remote repository**: `https://github.com/LikeDotAudio/APK.softapp.UTILITY.Rename.git` — a submodule of the monorepo.

<!-- wiki:smoke -->
**Smoke test** — ✅ PASS 3/3 since 2026-10-31 11:46 EDT — [results](Documentation/%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md)
<!-- /wiki:smoke -->

## 📚 Wiki
Principles, architecture and delivery: [Documentation/README.md](Documentation/README.md).

## Documentation

- [Manual](Documentation/🧩Manual%20and%20Artifacts/MANUAL.md)
- [Contracts](Documentation/🤝Standards%20and%20Protocols/CONTRACTS.md)
- [Character](Documentation/🏛Philosophy/CHARACTER.md)
- [Development ideas](Documentation/💡Notes%20and%20Ideas/DEVELOPMENT-IDEAS.md)
