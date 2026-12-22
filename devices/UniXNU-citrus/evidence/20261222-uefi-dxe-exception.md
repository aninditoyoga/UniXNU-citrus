# Citrus firmware-only boot image: first hardware run (2026-12-22)

Artifact `citrus-boot-1` of run 50474981116 (commit `5c1024b9fc62bc064304a93b38562b1c7084251f`),
`boot.img` 1613824 bytes, SHA-256 `e78e70450dcbec2a00c047aacae893fb99a0d9096ec050eb6d9424c73d2f2460`,
flashed to a POCO M3 (`3ab1e4c60521`, MIUI `V14.0.2.0.SJFIDXM`, bootloader unlocked).

## Why flashing instead of `fastboot boot`

The ABL on this build does not implement the `boot` command. Both platform-tools
35.0.2 and 37.0.3, and both this image and the HackiOS `citrus-boot.img`, fail the
same way after the transfer succeeds:

```
Sending 'boot.img' (1576 KB)   OKAY
Booting                        FAILED (remote: 'unknown command')
```

So every hardware iteration uses `fastboot flash boot`, with the stock image kept
ready for restore (below).

## What appeared on screen

Within seconds of reboot the framebuffer came up and printed a UEFI ARM64 exception
dump (photographed by hand; this file transcribes the legible parts):

```
... module list, addresses as (base+offset) with names:
  ... ShwBridgeDxeLA.dll
  ... TzDxe.dll            (several rows)
  ... BxeCore.pdb          (several rows)
  paths: C:\work\citrus-t-stable-build\vendor\qcom\...\non-hlos\BOOT.XF.4.1\
         boot_images\Build\...\QcomPkg\Drivers\ShmBridgeDxeLA\...ShmBridgeDxeLA.dll
         ...\QcomPkg\Drivers\TzDxe\TzDxeLA\DEBUG_CLANG...TzDxe.dll
         ...\Build\citrusPkg\DEBUG_CLANG...BxeCore.pdb

register grid (selected rows):
  X2  0x000000005FC08BE1      <- inside the firmware volume (FD_BASE 0x5FC00000)
  X6  0x000000005FFC3EA8
  X10 0x0000000000000044
  X19 0x0000000000000523
  X22 0x000000005597C000
  X26 0x00000000000002AF
  LR  0x000000005523E7A0

SP   0x000000005FFCE800
ELR  0x000000005523F394       <- faulting instruction, in DRAM-loaded DXE code
SPSR 0x0000000006000005       <- EL1h
FPSR 0x0000000000000012
ESR: EC 0x25 IL 1x1 ISS 0x00000046
Data abort; Translation fault, second level

stack dump: ~15 rows of words around 0x000000005FFCE780 .. 0x000000005FFCE960

ASSERT [ArmCpuDxe] CpuExceptionHandlerLib.c(439): ((BOOLEAN)(0==1))
```

Interpretation: BootShim started the firmware volume, PEI/DXE came up, the DXE core
dispatched the prebuilt `BOOT.XF.4.1` TrustZone-adjacent drivers (`ShmBridgeDxeLA`,
`TzDxe`, `BxeCore`), and one of them took a level-2 translation fault at
`ELR 0x5523F394`. `EC 0x25` with `ISS 0x46` (DFSC = translation fault, level 2)
means the faulting access had no valid second-level table entry; `X2` pointing into
the FD region suggests a pointer derived from the firmware volume or an unmapped
device address. The FAR register and the exact module row were not legible in the
photograph. The default EDK2 exception handler asserted and the device ended up
back in fastboot mode.

This is the first observation of the firmware running on the POCO M3. DarwinBoot
handoff, the framebuffer path after this point, and the memory map remain unverified.

## Restore to MIUI (verified)

```sh
fastboot flash boot "J:/ISO/citrus_id_global_images_V14.0.2.0.SJFIDXM_20230425.0000.00_12.0_global/images/boot.img"
fastboot reboot
```

The stock file (100663296 bytes) is byte-identical to the pre-test backup
`android-boot-miui.img`, SHA-256
`67c5b42190585cdb348e480b39afbc13de32e3c2402a7eb15ed8550ac2663752`.
After flashing, Android boots normally: `sys.boot_completed=1`,
`ro.build.version.incremental=V14.0.2.0.SJFIDXM`, `ro.product.device=citrus`.

## Notes for the next run

- `fastboot flash boot` prints `Fetching super ... FAILED (fetch:super ... 'unknown command')`
  first: the ABL has no `fetch` verb either. fastboot then writes `boot` directly
  (`Sending 'boot' ... Writing 'boot' OKAY`), which is what counts.
- Take a sharper photograph of the top of the dump (the module list with addresses)
  so the row containing `ELR 0x5523F394` identifies the faulting driver.
