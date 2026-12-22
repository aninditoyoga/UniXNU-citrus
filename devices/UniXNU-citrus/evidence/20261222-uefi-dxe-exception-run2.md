# Citrus firmware-only boot image: second hardware run (2026-12-22)

Artifact `citrus-boot-1` of run 50968596159 (commit `b361ed646bd8fc4af54a37efb5ce8f413292e8fc`),
`boot.img` 1613824 bytes, SHA-256 `31a833ac28f98a0261776380217dd44bf0f6b943f25234309aded303f3fb270d`,
`fd_sha256` `f9d337a536b787d0b98e07d6eb87570273e83a60e9212571c72828b1b367b1e7`,
`dtb_sha256` `1d398674c382319b426b61df9f9fcd88e1fe8a865180f80ea038488c6ba7cde7`,
flashed to POCO M3 (`3ab1e4c60521`, MIUI `V14.0.2.0.SJFIDXM`, bootloader unlocked).

## Preflight delta from run 1

`integrate-uefi.py` added reserved memory entries for SM6115 `QSEE`
(`0x60000000 + 0x01800000`) and `TZApps` (`0x61800000 + 0x02100000`) right after
`Info Blk` in `Platforms/Xiaomi/citrusPkg/Library/MemoryMapLib/MemoryMapLib.c`.
`firmware-preflight.log` confirmed all three preflight actions ran:

- `BootShim.S image_size now records the shim plus the firmware volume (FD_SIZE + (_Payload - _Head)).`
- `Citrus memory map now reserves the SM6115 QSEE carveout and the declared TzApps region (0x60000000-0x63900000) instead of leaving them unmapped.`
- `Citrus UniXNU UEFI integration is present (UniXNU, DarwinBoot, initrd, DiskIoDxe, FAT, HobLib, FdtLib).`

## What appeared on screen

Within seconds of reboot the framebuffer printed the same style of UEFI ARM64
exception dump (photographed clearly; all fault registers are legible):

```text
top module lines:
  .../QcomPkg/Drivers/TzDxe/TzDxeLA/DEBUG/TzDxe.dll
  /Users/runner/work/UniXNU-citrus/UniXNU-citrus/uefi-citrus/Build/citrusPkg/DEBUG_CLANGPDB/AARCH64/MdeModulePkg/Core/Dxe/DxeMain/DEBUG/DxeCore.pdb

selected registers:
  X1  0x000000005FC08BEC
  X4  0x0000000000000001
  X5  0x0000000000000002
  X6  0x000000005FFCE9A8
  X8  0x00000000010AC000
  X10 0x0000000000000044
  X12 0x00000000FFFFFFF3
  X20 0x0000000000000185
  X21 0x000000005523E522
  X22 0x0000000055977000
  X24 0x0000000055240000
  X25 0x000000005AAF0000
  X26 0x00000000000002AF
  X28 0x0000000055BBE018
  FP  0x000000005FFCE890
  LR  0x000000005523C7A0

SP   0x000000005FFCE880
ELR  0x000000005523D394
SPSR 0x60000005
FPSR 0x00000012
ESR  0x96000046
FAR  0x00000000010AC000

ESR : EC 0x25  IL 0x1  ISS 0x00000046
Data abort: Translation fault, second level

stack dump: 00005FFCE780 .. 00005FFCE960
  (includes ASCII "Reserved" at 00005FFCE800 and 0x5C000000 / 0x01000000 display region)

ASSERT [ArmCpuDxe] CpuExceptionHandlerLib.c(438): ((BOOLEAN)(0==1))
```

## Diagnosis

1. This is the **same fault** as run 1, not a QSEE/TZApps fault:
   - Run 1 `ELR` was `0x5523F394`; run 2 `ELR` is `0x5523D394` (shifted by exactly `-0x2000`).
   - Run 2 `ESR` is `0x96000046` (`EC 0x25`, `WnR = 1` write, `DFSC = 0x06` level-2 translation fault).
   - Run 2 **`FAR` is `0x00000000010AC000`** (matching `X8 = 0x00000000010AC000`).
2. In the pinned Mu-Silicium `Platforms/Xiaomi/citrusPkg/Library/MemoryMapLib/MemoryMapLib.c`
   (`e51cd877e31c8fbb322032dc4cb6715e83d25ad3`), `0x01000000–0x01400000` is an unmapped gap
   between `TLMM_EAST` (`0x00D00000 + 0x00300000`) and `GCC CLK CTL` (`0x01400000 + 0x00200000`).
3. Code search on `Project-Silicium/Mu-Silicium` shows `0x010AC000` only in:
   - `Platforms/Xiaomi/nitrogenPkg/Library/MemoryMapLib/MemoryMapLib.c` (SDM636)
   - `Platforms/Xiaomi/lavenderPkg/Library/MemoryMapLib/MemoryMapLib.c` (SDM660)
   - `Platforms/OnePlus/cheeseburgerPkg/Library/MemoryMapLib/MemoryMapLib.c` (MSM8998)
   On those SoCs `0x010AC000` is `MPM2_PSHOLD`. On SM6115 (`citrusPkg`), `PSHOLD` is mapped at
   `0x0440B000 + 0x00001000`, so `0x010AC000` is NOT a Citrus `MemoryMapLib.c` entry.
4. The `TzDxeLA` / `ScmDxeLA` / `ShmBridgeDxeLA` trio appears in both
   `Platforms/Xiaomi/citrusPkg/Include/DXE.inc` and `Platforms/Xiaomi/citrusPkg/Include/APRIORI.inc`.
   Next test: omit those three drivers from both files via `UNIXNU_CITRUS_SKIP_TZ=1` in
   `integrate-uefi.py` (following the HackiOS citrus tree).

## Stock restore image verified

- `J:\hackios-citrus\portable\out\android-boot-miui.img` (100663296 bytes)
- SHA-256 `67c5b42190585cdb348e480b39afbc13de32e3c2402a7eb15ed8550ac2663752` (matches run 1 backup)

