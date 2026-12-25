# UTILITY.Rename user manual

## Purpose
This repository is a tile in the Softapps tree. The tile opens the Rename screen of the Scanalyzer.
The Rename screen builds a script. You run the script to copy or move your sample files into new names.

## Before you start
- You need a browser and a folder of sound files that the Scanalyzer can read.
- You need Bash, PowerShell or Python on your computer to run the script.
- The browser does not change your files.

## Start
1. Open the Launch Pad.
2. Select the **Rename** tile (group **Data Process**).
3. Wait for the window to open.

## Build a rename script
1. Select **Pick Directory...** and select your sound folder.
2. Set **Destination folder**, or keep the name that the screen gives.
3. Select **Copy (keep originals)** or **Move**.

CAUTION: **Move** removes each file from its original location. Use **Copy** for your first run.

4. Tick the fields for **Destination subfolders**.
5. Tick the fields to **Prepend** and to **Append** to each file name.
6. Use the arrows to set the order of the fields.
7. Select **Bash (.sh)**, **PowerShell (.ps1)** or **Python (.py)**.
8. Read the downloaded script.

CAUTION: Test the script on a small folder first. The screen gives the same warning.

9. Run the script on your computer.

## The screen
The picture shows the Rename screen with no files loaded.

![Rename screen of the Scanalyzer](../📸Shots/rename-screen.png)

| Area | Function |
|---|---|
| Top row | Pick the folder, or flatten the files into the picked folder. |
| Destination row | Name the output folder and select copy or move. |
| Three lists | Select the fields for folders, prefixes and suffixes. |
| Bottom row | Generate the script. The count shows how many files the script covers. |

## Troubleshooting
| Problem | Cause | Action |
|---|---|---|
| The count shows 0 files | No folder is loaded, or the folder has no records | Scan the folder in the Scanalyzer first. |
| The window shows a 404 page | The Scanalyzer build is not present on this server | Ask the operator to build the web front. |
| The tile is missing | The OS display does not name this folder | Run `python3 tools/check-launcher.py`. |

## Limits
- This repository holds no screen code. The screen code is in SCANALYZER.Like.audio.
- The browser cannot run the script for you.
