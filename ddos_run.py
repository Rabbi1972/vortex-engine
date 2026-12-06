#!/usr/bin/env python3
import sys, os, glob, shutil

HERE = os.path.dirname(os.path.abspath(__file__))

# If we're on /sdcard or /storage (noexec), mirror .so to private storage
if "/sdcard" in HERE or "/storage" in HERE:
    private = os.path.expanduser("~/ddos_runtime")
    os.makedirs(private, exist_ok=True)
    for so in glob.glob(os.path.join(HERE, "ddos*.so")):
        dst = os.path.join(private, os.path.basename(so))
        if not os.path.exists(dst) or os.path.getmtime(so) > os.path.getmtime(dst):
            shutil.copy2(so, dst)
    sys.path.insert(0, private)
else:
    sys.path.insert(0, HERE)

try:
    import ddos
except ImportError as e:
    print(f"[!] Import failed: {e}")
    sys.exit(1)

if hasattr(ddos, "main"):
    ddos.main()
