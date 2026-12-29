# Plan: the next Vibecode3D-Setup

28 Dec 2026. Setup 0.9.2 was a trial: it installs and plays on a second PC with Windows 11, and it is not public. It holds less than our zip on itch.io, Vibecode3D 0.9.1. Nothing public is made or changed until the two are compared and the owner has decided.

## What the two hold

| | Zip 0.9.1 | Setup 0.9.2 (trial) |
|---|---|---|
| Installing | unzip it anywhere | installer, uninstaller, Start menu |
| `Vibecode3D.exe` is | the Game Browser | the Vibecode3D Library: **another program under the same name** |
| **The AI port** (LIB_MCP) | yes, off until turned on | **missing**; only the face pictures are there |
| **Tools:** Menu Screen Maker, BitEditor, Energy Editor, Face Studio | yes | **missing** |
| **Comfy Games** (the app and "Make a new one") | yes | **missing** |
| Comfy games in the list | 36 | 1 |
| Other games and tests | 66 | 66 |
| of these, only here | GameList, VectorGrid, VectorMap | Genetic Anomaly, Simple Test 1, uDead Hiding Test |
| **Games kept with "Save game as..."** in the list | yes | **missing** |
| **How to write a game** (the kit's guides) | yes | **missing** |
| Editing examples E01 and on, with their maps | yes | **missing** |
| Entity and sound editors inside a game | yes | yes |
| xtsfx, the sound maker | **missing** | yes |

Counted by file name, from the two downloads themselves. A file that is there may still not work: that is what the tests are for.

## Decided

1. **One program: the Library** (owner, 28 Dec). It gets a Tools list and the AI port, so there is one `Vibecode3D.exe`, and it looks like an update.
2. **Comfy Games is out** (owner, 28 Dec, after trying Setup 0.9.3 on a Windows 11 laptop: "Make a new one" failed; three of its ten genres look for games the installer puts elsewhere, ticket 0116). It was in 0.9.3 only. Later it gets an installer of its own, ComfyGames-Setup, with its ComfyUI parts; before that, the games are reviewed for more ComfyUI versions.
3. **The zip stays** beside the installer, for people who do not want to install (owner, 28 Dec). Since 0.9.4 it opens the Library too: `make_setup.py` makes both from the same files (owner, 29 Dec).
4. **uDead Hiding Test is out** of the installer (owner, 28 Dec).

## Steps

1. This project, on GitHub, with a post. *(28 Dec)*
2. The table above, checked and decided.
3. Put in what is missing: the AI port first, then the tools and the guides. The port stays off until the player turns it on, with the words the zip uses.
   - *28 Dec:* the AI port, the user's own games in the list and the writing guide are in (branch, tried in a real program).
   - The tools: their files go into `Vibecode3D Common`, which already has the shape of the projects folder, so they find each other as in the zip.
     Menu Screen Maker looks for the games in `LIB_GAMES` and starts its own folder beside itself: it must learn the installed folders, and
     save in Documents where the program's folder is locked. BitEditor: its maps, packs and fonts likewise. Energy Editor, Face Studio and
     Comfy Games save in Documents already.
   - *28 Dec, later:* done (branches), and tried in a real program: all five open from the Library, save in Documents, and leave the
     program's folder as it was. Found on the way: "Make a new one" fails in every program built with OXT-Beyond, so in the zip 0.9.1 too
     (its shell adds the outer quotes itself); fixed in LIB_COMFY.
   - *28 Dec, after the laptop:* Comfy Games is out again, so four tools (29 Dec: five, with Audit). Comfy Pong 1 stays: a finished game among the titles, it needs no Python.
   - Left out: Vector Map and Vector Grid (they draw our own work history, which is not in the zip either: there they open empty), and
     GameList (the Library is the games list here).
   - The Library starts a tool as a second copy of itself, only from the list in `browser_tools.txt`.
4. Get everything fresh from GitHub, build with a new number, run `windows/test_setup.py` and play every title and tool from that very file.
5. The owner tries it on the laptop.
6. Only then the public pages, the register line and a post.
