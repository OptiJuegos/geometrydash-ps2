#!/usr/bin/env python3
"""Run existing portable C smoke tests without PS2 hardware or PowerShell."""
import os
from pathlib import Path
import shlex
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
CC = shlex.split(os.environ.get("CC", "cc"))
TESTS = {
    "sprite_sort_small_smoke": [],
    "level_split_smoke": [],
    "aspect_4_3_smoke": [],
    "ps2_fast_float_smoke": ["-D__PS2__"],
    "romfs_paths_smoke": ["ps2/src/romfs_paths.c"],
    "asset_locator_smoke": ["ps2/src/asset_locator.c"],
    "disc_names_smoke": ["ps2/src/disc_names.c"],
    "audsrv_stream_smoke": ["ps2/src/audsrv_stream.c"],
    "mp3_decode_flow_smoke": [],
    "ndsp_mixer_smoke": ["ps2/src/ndsp_mixer.c"],
    "swkbd_edit_smoke": ["ps2/src/swkbd_edit.c"],
    "json_compat_smoke": ["ps2/third_party/cjson/cJSON.c"],
}

def main():
    with tempfile.TemporaryDirectory(prefix="gdps2-tests-") as tmp:
        for name, extra in TESTS.items():
            exe = Path(tmp) / (name + (".exe" if os.name == "nt" else ""))
            cmd = CC + ["-std=c11", "-O2", "-Wall", "-Wextra",
                        "-Ips2/src", "-Ipsp/include", "-Ips2/third_party",
                        f"ps2/tests/{name}.c", *extra, "-lm", "-o", str(exe)]
            print(f"=== {name} ===", flush=True)
            subprocess.run(cmd, cwd=ROOT, check=True)
            subprocess.run([str(exe)], cwd=ROOT, check=True)
    print(f"PASS: {len(TESTS)} host smoke tests")

if __name__ == "__main__":
    main()
