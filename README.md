# LIB_INSTALLER

Makes the Vibecode3D installer: one .exe that puts Vibecode3D and its games on an ordinary Windows 10 or 11 PC, and takes them off again.

<!-- PICTURE SLOT: the Setup window with its folder and Install button -->

**[Download the installer, or the same games as a zip](https://xaction.itch.io/vibecode3dgames)**, or [play in your browser](https://xaction.itch.io/vibecode3d-arcade).

**You need**, to build it: Windows with WSL (Python 3, Git), the OXTBox projects side by side, OXT-Beyond, and Visual Studio's C++ for the sound maker.

**Start it:**
1. Get the projects into an empty folder: `LIB_BAT/get_everything.bat`.
2. Follow **Build** in [windows/README.md](windows/README.md).
3. Try the result with `windows/test_setup.py` before anyone else gets it.

**Ask or report:** [Issues](https://github.com/OXTBox/LIB_INSTALLER/issues) for bugs, [Discussions](https://github.com/orgs/OXTBox/discussions) for questions.

---

## More about this project

| File | What it is |
|---|---|
| [PLAN.md](PLAN.md) | what the installer had to hold, and the steps to it |
| `make_setup.py` | builds `Vibecode3D-Setup-<version>.exe` and `Vibecode3D-<version>.zip`, the same files in both, from a GitHub download |
| `windows/` | the installer and uninstaller themselves (one C# source), what goes beside the program, the tests |
| `vibeinstall.py` | lays out the install; `make_setup.py` uses it, and it can install, verify and uninstall by itself from WSL |
| `catalog.tsv` | the titles, each with its number |
| [LAYOUT.md](LAYOUT.md) | where everything goes on a PC, and why |
| [GITHUB_INSTALL_RESULTS.md](GITHUB_INSTALL_RESULTS.md) | what broke when we installed from a GitHub download |
| [SIMULATION.md](SIMULATION.md) | made-up people who break installs in real ways (`escape_sim.py`), with [the last run](ESCAPES_RESULTS.md) |
| `ISSUES/` | bug notes |

**What stays in [LIB_PUBLIC](https://github.com/OXTBox/LIB_PUBLIC):** the program's own source (`launcher/`), the other zips for itch.io (`itch/`, whose cleaning rules the installer uses too), and the change logs and register of every download (`Changes/`).

This was `LIB_PUBLIC/install` until 28 Dec 2026; the older history is there.

## Licence

GPL-3.0 (see `LICENSE`), because the xTalk work here is built on the GPL-licensed LiveCode Community 9 engine. Copyright (c) 2026 xAction.
