# Smoke test — UTILITY.Rename

Is `UTILITY.Rename` deployed? Written by `.apk.scripts/smoke.py` from the module's own shape; what each check means is in that script's header.

← [Wiki home](../README.md)

**✅ PASS** — 3/3 checks, since 2026-10-31 11:46 EDT

| Check | Target | Result | Detail |
|---|---|---|---|
| pushed | [APK.softapp.UTILITY.Rename](https://github.com/LikeDotAudio/APK.softapp.UTILITY.Rename.git) | ✅ | HEAD is on origin |
| launcher | `tools/check-launcher.py` | ✅ | ok    the tile opens the OS window: route '#/scanalyzer-rename' (expected '#/scanalyzer-rename') |
| app | `OS/Scanalyzer Rename` → `PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front/dist/index.html` | ✅ | present |

Re-run: `python3 .apk.scripts/smoke.py PODS/POD.THIN/Softapps/MANAGEMENT_AND_UTILITIES/UTILITY.Rename`

<!-- smoke:sig e075258ebbf3 since 2026-10-31 11:46 EDT -->
