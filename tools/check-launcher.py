#!/usr/bin/env python3
# Part of the APK.audio project — http://APK.audio — made by Anthony Kuzub
# MIT Licence. Free, for everyone, for ever. Full text in LICENSE at the root.
"""Is this folder still the place an OS display's tile lives?

This folder holds no manifest: its Launch Pad tile is generated from the one OS
display whose "launcher" names this folder's portal path (APK:Softapps/...).
That path is a published contract owned by another repo, so a rename here
silently orphans the tile. This check fails loudly instead:

  1. exactly one PODS/POD.THIN/OS/*/display.json has "launcher" == this folder;
  2. this folder carries no display.json of its own (the copy that drifted);
  3. the Launch Pad snapshot (OS/system/project-apps.json) has this folder's
     tile, named and iconed as that display, with route "#/<display id slug>"
     (WEB.OsApi osapi/apps.py launcher_mirrors).

    python3 tools/check-launcher.py        exit 0 = all hold, 1 = one does not

Finds the monorepo by walking up from this folder; outside it (a standalone
clone) there is nothing to check against and it says so (exit 0).
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def main() -> int:
    root = next((p for p in HERE.parents if (p / 'PODS/POD.THIN/OS').is_dir()), None)
    if root is None:
        print(f'skip: no APK.audio monorepo above {HERE}')
        return 0
    softapps = root / 'PODS/POD.THIN/Softapps'
    portal = 'APK:Softapps/' + HERE.relative_to(softapps).as_posix()
    rel = HERE.relative_to(root).as_posix()
    bad = 0

    def check(ok: bool, what: str) -> None:
        nonlocal bad
        print(('ok    ' if ok else 'FAIL  ') + what)
        bad += not ok

    displays = []
    for f in sorted((root / 'PODS/POD.THIN/OS').glob('*/display.json')):
        try:
            d = json.loads(f.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        if d.get('launcher') == portal:
            displays.append((f, d))
    check(len(displays) == 1, f'exactly one OS display names {portal} as its launcher '
          f'({", ".join(str(f.relative_to(root)) for f, _ in displays) or "none"})')
    check(not (HERE / 'display.json').exists(), 'no display.json of its own (the OS display is the one source)')
    if len(displays) != 1:
        return 1
    _, d = displays[0]
    route = '#/' + re.sub(r'[^a-z0-9]+', '-', str(d.get('id', '')).lower()).strip('-')

    def nodes(x):
        if isinstance(x, dict):
            yield x
            for v in x.values():
                yield from nodes(v)
        elif isinstance(x, list):
            for v in x:
                yield from nodes(v)

    snap = root / 'PODS/POD.THIN/OS/system/project-apps.json'
    tile = next((n for n in nodes(json.loads(snap.read_text(encoding='utf-8'))) if n.get('path') == rel), None)
    check(tile is not None, f'the Launch Pad snapshot has a tile for {rel}')
    if tile is not None:
        check(tile.get('name') == d.get('name') and tile.get('icon') == d.get('icon'),
              f'the tile is the display\'s: {tile.get("icon")} {tile.get("name")!r} (display: {d.get("icon")} {d.get("name")!r})')
        check(tile.get('route') == route, f'the tile opens the OS window: route {tile.get("route")!r} (expected {route!r})')
    if bad:
        print('regenerate the snapshot (python3 PODS/POD.THIN/WEB.OsApi/SRC/build_os_manifests.py) '
              'or, after moving this folder, change that display\'s "launcher"')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
