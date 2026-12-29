# Vibecode3D Setup for Windows

One .exe that installs Vibecode3D and all its titles on Windows 10 or 11, 64-bit. The PC needs nothing else: no WSL, no Python, no Git.

| File | What |
|---|---|
| `Setup.cs` | the installer and the uninstaller, one source (what it writes, and its words: at the top) |
| `app.manifest` | runs without administrator rights; asks Windows for them only when the folder needs them |
| `START_HERE.txt` | goes beside the program; lines with [SETUP] or [ZIP] in front go into that one only |
| `../make_setup.py` | builds it, and `Vibecode3D-<version>.zip` with the same files, to unzip anywhere |
| `test_zip.py` | unzips that zip and compares it with an installed copy, file by file |
| `test_setup.py` | installs, updates, uninstalls and tries to break it, on the real Windows but in a folder of its own |

**Build**, all from a GitHub download, never from our working folders:
1. `LIB_BAT/get_everything.bat` in an empty folder.
2. The program: `LIB_PUBLIC/launcher/README.md`, into a new folder.
3. The sound maker: `LIB_SFX\build.bat` with `XTSFX_WORK` on a new folder (needs Visual Studio's C++ and LiveCode 9.6.3's compiler).
4. A new version on top of `LIB_PUBLIC/Changes/Vibecode3D-Setup_changes.txt` and the same number on top of `Vibecode3D_changes.txt`, then
   `python3 -I make_setup.py --projects ... --program ... --xtsfx ... --out ...` (WSL).
5. `python3 -I windows/test_setup.py <Setup.exe> <new folder on a Windows drive>`, then
   `python3 -I windows/test_zip.py <the .zip> <Setup.exe> <another new folder>`

**Good to know**
- It is not signed, so Windows warns: More info, then Run anyway.
- A game somebody changed is kept: as `<name>.yours` by an update, where it is by the uninstaller.
- It installs only into an empty folder or one of its own, and the uninstaller touches only the files in `uninstall.log`.
