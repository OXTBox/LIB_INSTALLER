#!/usr/bin/env python3
"""test_zip.py: is Vibecode3D-<version>.zip the same as the Setup of that version? From WSL.

    python3 -I test_zip.py ZIP SETUP.exe WORKFOLDER      WORKFOLDER: a new folder on a Windows drive; the unzipped copy is left there

Installs the Setup quietly into WORKFOLDER (as test_setup.py does), unzips the zip with Windows' own Extract All into a folder with a
space in its name, compares every file, uninstalls the Setup again. What a player does with it is not tried here.
"""
import hashlib, subprocess, sys, time
from pathlib import Path

zipf, setup, work = map(Path, sys.argv[1:4])
if work.exists():
    sys.exit("STOP: %s is there already" % work)
work.mkdir(parents=True)
OWN = {"START_HERE.txt", "CHANGES.txt", "BUILT_FROM.txt", "install.txt"}
bad = 0


def ck(what, got, want=True):
    global bad
    bad += got != want
    print("PASS" if got == want else "FAIL", what, "" if got == want else "got %r want %r" % (got, want))


def win(p):
    return subprocess.run(["wslpath", "-w", str(p)], capture_output=True, text=True, check=True).stdout.strip()


def ps(code):
    return subprocess.run(["powershell.exe", "-NoProfile", "-Command", code], capture_output=True, text=True, cwd="/mnt/c").stdout.replace("\r", "").strip()


def files(d):
    return {f.relative_to(d).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest() for f in d.rglob("*") if f.is_file()}


def quiet(exe, *args):
    a = ",".join("'\"%s\"'" % x if not x.startswith("/") else "'%s'" % x for x in args)
    return ps("(Start-Process -FilePath '%s' -ArgumentList %s -Wait -PassThru).ExitCode" % (win(exe), a))


test, to, un = work / "test", work / "setup/Vibecode3D", work / "un zipped"
ck("the Setup installs", quiet(setup, "/quiet", "/test", win(test), "/folder", win(to)), "0")
ps("Expand-Archive -LiteralPath '%s' -DestinationPath '%s'" % (win(zipf), win(un)))
ck("one folder in the zip, named after it", [f.name for f in un.iterdir()], [zipf.stem])
z, s = files(un / zipf.stem), files(to)
ck("only the zip has", sorted(z.keys() - s.keys()), [])
ck("only the Setup has", sorted(s.keys() - z.keys()), ["Uninstall.exe", "uninstall.log"])
ck("the same name, not the same inside", sorted(k for k in z.keys() & s.keys() if z[k] != s[k]), sorted(OWN))
start = (un / zipf.stem / "START_HERE.txt").read_text(encoding="utf-8")
ck("START_HERE is the zip's", ("Extract All" in start, "Start Menu" in start, "[" in start), (True, False, False))
start = (to / "START_HERE.txt").read_text(encoding="utf-8")
ck("  and the Setup has its own", ("Extract All" in start, "Start Menu" in start, "[" in start), (False, True, False))
version = zipf.stem.split("-")[1]
ck("CHANGES starts with this version", next(x for x in (un / zipf.stem / "CHANGES.txt").read_text(encoding="utf-8").splitlines() if x.startswith("Version ")).split()[1], version)
quiet(to / "Uninstall.exe", "/quiet", "/test", win(test))
t = time.time()
while to.exists() and time.time() - t < 60:
    time.sleep(0.5)
ck("the Setup's copy is gone, the unzipped one is as it was", (to.exists(), files(un / zipf.stem) == z), (False, True))
print("%d files in the zip, %d failed" % (len(z), bad))
sys.exit(bool(bad))
