# 🔍 Architecture audit — UTILITY.Rename (2026-10-30)

Audited against the APK.audio multi-repo architecture standard: coupling, boundaries, duplication, contracts.
← [Audits](INDEX.md) · Improvements: [🛣Roadmap/IMPROVEMENTS.md](../%F0%9F%9B%A3Roadmap/IMPROVEMENTS.md)

## Bounded context
This folder is a place in the Launch Pad tree and nothing more. It holds the **Rename** tile's position and its wiki, and has no code and no manifest (12 tracked files: `README.md` and the `Documentation/` wiki). The feature itself, UCS-style batch renaming, belongs to SCANALYZER.Like.audio (`#/rename`). I read the whole repository, plus the OS display that points at it.

## Context map
| Talks to | How (topic / endpoint / file / import) | Relationship |
|---|---|---|
| OS display `Scanalyzer_Rename` (`PODS/POD.THIN/OS/Scanalyzer Rename/display.json`) | that display's `"launcher": "APK:Softapps/MANAGEMENT_AND_UTILITIES/UTILITY.Rename"` names this folder | Conformist (the OS owns the tile; this repo is its slot) |
| WEB.OsApi `launcher_mirrors()` / `walk_project()` (`WEB.OsApi/SRC/server.py:3919`, `:3954`) | suffix match of the portal path against the walked path; the display becomes this folder's manifest | Customer–Supplier |
| SCANALYZER.Like.audio | the tile opens `.../SCANALYZER.Like.audio/Web_Front/dist/index.html?solo=1#/rename` through the OS Window Manager | none directly (owned by the display) |
| MQTT | display topic `APK.audio/Gui/Display/Scanalyzer_Rename` is declared by the OS display, not here | — |

## Scorecard
| Category | Score (0–3) | Finding |
|---|---|---|
| Coupling & Cohesion | 3 | The repo references nothing; its folder path, the contract another repo holds, is checked from this side by `tools/check-launcher.py`. |
| Boundary Integrity | 3 | Nothing to wrap: no code, no libraries, no payloads. |
| Duplication Control | 3 | The drifting copy of the display was removed today (`739c574`); the OS display is now the only source. |
| Testing & Contracts | 3 | `tools/check-launcher.py` tests the path contract from here (display ↔ folder ↔ project-apps.json). |
| Change management | 3 | The README records why the old `display.json` went and at which commit (`a267335`). Moving the folder needs a coordinated edit of the display's `launcher`. |
Score key: 3 meets the standard · 2 minor gaps · 1 significant gaps · 0 absent / violated.

## Findings
1. **Good: one source of truth.** Before 2026-10-30 this folder carried its own `display.json`, a copy of the OS display with the same id and topic, and the two drifted. Commit `739c574` deleted it, so the tile is now generated from `PODS/POD.THIN/OS/Scanalyzer Rename/display.json` ([README](../../README.md)). This is DRY done right.
2. **No code, so no boundary or duplication risk.** The repository has one check script and no topics or dependencies.
3. **Good: the one contract is checked here.** `tools/check-launcher.py` fails when the OS display's `launcher` and this folder disagree or `project-apps.json` stops declaring it.

Every other finding was delivered or kept by design — see [🌍Publishing/DELIVERY.md](../%F0%9F%8C%8DPublishing/DELIVERY.md#delivered-from-the-2026-10-30-audit).

**Verdict:** meets the standard.
