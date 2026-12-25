# Character: UTILITY.Rename

This is the smallest kind of repository on the bench. It is a signpost that checks itself.

## What it cares about
- One source of truth. The window is described once, by the OS display.
- A broken pointer must show. `tools/check-launcher.py` states each rule as a named check and prints `ok` or a failure.

## Its scars
An earlier version kept its own `display.json` with the same id and topic as the OS display.
The two copies drifted apart in names, stages and descriptions. The copy was removed, and a check
now refuses a new one (`tools/check-launcher.py:55`, message: "no display.json of its own
(the OS display is the one source)").

## Odd choices
The repository has almost no code and keeps a whole submodule anyway. The owner wants the modularity.
The check moved from the repository root into `tools/` on 2026-10-31.

## One honest note
The OS display description says the tool "writes a renamed tree beside the originals". The browser
only writes a script. The script writes the tree when you run it.
