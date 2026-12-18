#!/usr/bin/env python3
"""Build Citrus defaults for optional hooks imported by the generic ArmCpu driver."""
import json
import os
from pathlib import Path
import subprocess


tree = Path(__file__).resolve().parents[1]
device = Path(os.environ["UNIXNU_DEVICE"])
record = tree / "build/armcpu/compile-command.json"
command = json.loads(record.read_text())
source = device / "package/src/CitrusPlatformHooks.cpp"
output_dir = tree / "build/citrus-platform-hooks"
output_dir.mkdir(parents=True, exist_ok=True)
object_file = output_dir / "CitrusPlatformHooks.o"

replaced_source = False
for index, value in enumerate(command):
    if value.endswith("ArmCpu.cpp"):
        command[index] = str(source)
        replaced_source = True
    elif value == "-o":
        command[index + 1] = str(object_file)
    elif value == "-MF":
        command[index + 1] = str(output_dir / "CitrusPlatformHooks.d")
if not replaced_source:
    raise SystemExit(f"ArmCpu compile command has no source operand: {record}")

subprocess.run(command, cwd=tree / "build/xnu/ios-obj/DEVELOPMENT_ARM64_BCM2837/iokit/DEVELOPMENT", check=True)
archive = output_dir / "libCitrusPlatformHooks.a"
archive.unlink(missing_ok=True)
subprocess.run(["xcrun", "ar", "rcs", archive, object_file], check=True)
print(f"Citrus platform hooks: {archive}")
