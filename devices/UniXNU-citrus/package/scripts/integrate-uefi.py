#!/usr/bin/env python3
"""Add UniXNU's boot and initrd drivers to the pinned Mu-Silicium Citrus build."""
from pathlib import Path
import os
import re
import sys


DSC_MODULES = (
    "UniXNUPkg/Application/UniXNU/UniXNU.inf",
    "UniXNUPkg/Driver/UniXNUDxe/UniXNUDxe.inf",
    "DarwinBootPkg/Driver/DarwinBoot.inf",
    "UniXNUPkg/Driver/UniXNURamDiskDxe/UniXNURamDiskDxe.inf",
    "MdeModulePkg/Universal/Disk/DiskIoDxe/DiskIoDxe.inf",
    "FatPkg/EnhancedFatDxe/Fat.inf",
)
FDF_MODULES = DSC_MODULES
LIBRARIES = {
    "HobLib": "MdePkg/Library/DxeHobLib/DxeHobLib.inf",
    "FdtLib": "MdePkg/Library/BaseFdtLib/BaseFdtLib.inf",
    "UniXNULib": "UniXNUPkg/Library/UniXNULib/UniXNULib.inf",
}


def section(text, title):
    match = re.search(rf"(?ms)^\[{re.escape(title)}\]\s*\r?\n(.*?)(?=^\[|\Z)", text)
    if not match:
        raise RuntimeError(f"missing [{title}] section")
    return match


# The pinned Mu-Silicium shim writes FD_SIZE alone into the ARM64 image_size field, but the image
# the bootloader receives is the shim plus the firmware volume, which is what unixnu bootimg
# verifies (image_size == len(shim) + FD_SIZE). Keep requires_kernel_header and correct that one
# field; the copy loop keeps using FD_SIZE, so the relocation itself is unchanged.
IMAGE_SIZE_FIELD = re.compile(r"(?m)^(\s*)\.quad\s+FD_SIZE(\s*/\*\s*Image Size\s*\*/)\s*$")
IMAGE_SIZE_FIXED = r"\1.quad FD_SIZE + (_Payload - _Head)\2"


def fix_bootshim_image_size(uefi):
    path = uefi / "BootShim/BootShim.S"
    text = path.read_text(encoding="utf-8")
    if "FD_SIZE + (_Payload - _Head)" in text:
        return False
    fixed, count = IMAGE_SIZE_FIELD.subn(IMAGE_SIZE_FIXED, text, count=1)
    if count != 1:
        raise RuntimeError(f"unexpected {path} layout: the Image Size field was not found")
    path.write_text(fixed, encoding="utf-8", newline="\n")
    return True


def add_entries(text, title, entries, render):
    match = section(text, title)
    body = match.group(1)
    missing = [entry for entry in entries if not re.search(render(entry), body, re.I | re.M)]
    if not missing:
        return text, False
    addition = "".join(f"  {render_line}\n" for render_line in (render(entry, True) for entry in missing))
    text = text[:match.end(1)] + addition + text[match.end(1):]
    return text, True


def main():
    uefi = Path(os.environ["UNIXNU_UEFI"]).resolve()
    tree = Path(os.environ.get("UNIXNU_TREE", Path(__file__).resolve().parents[3])).resolve()
    dsc = uefi / "Platforms/Xiaomi/citrusPkg/citrus.dsc"
    fdf = uefi / "Platforms/Xiaomi/citrusPkg/citrus.fdf"
    if not dsc.is_file() or not fdf.is_file():
        raise RuntimeError(f"Citrus DSC/FDF not found under {uefi}; expected Mu-Silicium BASE e51cd877")
    edk2 = Path(os.environ.get("UNIXNU_EDK2", uefi / "Mu_Basecore")).resolve()
    shim_changed = fix_bootshim_image_size(uefi)
    for module in DSC_MODULES:
        if module.startswith("UniXNUPkg/"):
            source = tree / "package/UniXNUPkg" / module[len("UniXNUPkg/"):]
        elif module.startswith("DarwinBootPkg/"):
            source = tree / "drivers/DarwinBoot" / module
        else:
            source = edk2 / module
        if not source.is_file():
            raise RuntimeError(f"UniXNU firmware module is unavailable in assembled tree: {module} ({source})")

    dsc_text = dsc.read_text(encoding="utf-8")
    dsc_text, dsc_changed = add_entries(dsc_text, "Components", DSC_MODULES,
                                        lambda item, emit=False: rf"^\s*{re.escape(item)}\s*$" if not emit else item)
    # The rendering helper above uses literal INF paths in DSC component lists.
    # Add shared library mappings only when this DSC has not already selected them.
    libs_match = section(dsc_text, "LibraryClasses")
    libs_body = libs_match.group(1)
    missing_libs = []
    for name, path in LIBRARIES.items():
        existing = re.search(rf"(?m)^\s*{re.escape(name)}\s*\|\s*(\S+)\s*$", libs_body)
        if existing:
            if existing.group(1).replace("\\", "/") != path:
                raise RuntimeError(f"[{name}] maps to {existing.group(1)} in citrus.dsc; inspect before overriding")
        else:
            missing_libs.append(f"  {name}|{path}\n")
    if missing_libs:
        dsc_text = dsc_text[:libs_match.end(1)] + "".join(missing_libs) + dsc_text[libs_match.end(1):]
        dsc_changed = True
    if dsc_changed:
        dsc.write_text(dsc_text, encoding="utf-8", newline="\n")

    fdf_text = fdf.read_text(encoding="utf-8")
    include = "  !include Include/DXE.inc"
    if include not in fdf_text:
        raise RuntimeError("expected !include Include/DXE.inc anchor in citrus.fdf")
    dxe_inc = dsc.parent / "Include/DXE.inc"
    included_text = dxe_inc.read_text(encoding="utf-8") if dxe_inc.is_file() else ""
    missing_fdf = [module for module in FDF_MODULES
                   if module not in fdf_text and module not in included_text]
    if missing_fdf:
        insertion = include + "\n" + "".join(f"  INF {module}\n" for module in missing_fdf)
        fdf_text = fdf_text.replace(include, insertion, 1)
        fdf.write_text(fdf_text, encoding="utf-8", newline="\n")
    if shim_changed:
        print("BootShim.S image_size now records the shim plus the firmware volume "
              "(FD_SIZE + (_Payload - _Head)).")
    print("Citrus UniXNU UEFI integration is present (UniXNU, DarwinBoot, initrd, DiskIoDxe, FAT, HobLib, FdtLib).")


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, RuntimeError) as error:
        print(f"integrate-uefi: {error}", file=sys.stderr)
        raise SystemExit(1)
