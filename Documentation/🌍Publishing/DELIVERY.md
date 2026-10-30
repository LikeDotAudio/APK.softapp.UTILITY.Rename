# Delivery — UTILITY.Rename

← [Wiki home](../README.md)

## This repo

Nothing to build: `display.json` and `README.md` ship as committed. The repo is a submodule
at `PODS/POD.THIN/Softapps/MANAGEMENT_AND_UTILITIES/UTILITY.Rename`, and the whole
`PODS/POD.THIN/Softapps` tree is copied into the **web-static** image
(`PODS/POD.THIN/WEB.Frontend-Assets/Docker/Dockerfile`), where the launcher reads
`display.json`. Storage-Portal (:8080) proxies `/APK:Softapps/` to web-static. After a
manifest edit: `up-stack.sh WEB.Frontend-Assets`.

A push of the APK.audio monorepo runs its `.github/workflows/ci.yml`, which FTPS-uploads the
Softapps tree to https://apk.audio/APK:Softapps/ through
`PODS/POD.THIN/WEB.Frontend-Assets/.apk.scripts/deploy.py` (`.md` and `.py` are left out by
`deploy_excludes.py`, so only `display.json` lands).

## The screen it opens

The tab ships with Scanalyzer. Its route points at `Web_Front/dist/`, which is **not tracked
in git**: it exists only after `npm run build` (`tsc -b && vite build`) in
`PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/Web_Front`. The web-static image copies sources, not builds, so it carries
`dist/` only if it was built on disk before the image was. The monorepo CI builds `dist/`
("Build the Scanalyzer") before its upload, so the public copy always has one. Scanalyzer's own tests
(`npm test`, `node --test test/*.test.mjs`) do not cover the rename tab.

## Not automated

- No CI in this repo; no test checks that `display.json`'s route resolves.
- Building Scanalyzer's `dist/` before baking web-static on the bench.
- Running the generated rename script — by design, the user runs it.
