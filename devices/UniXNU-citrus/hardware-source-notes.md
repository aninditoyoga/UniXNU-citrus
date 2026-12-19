# POCO M3 citrus hardware source notes

Source inspected: [aninditoyoga/hackios-xnu-citrus](https://github.com/aninditoyoga/hackios-xnu-citrus), branch `main`, commit `1c0b26c1819e627e385b24a11650f42c2ac3e5e5` (checked 2026-12-18). This is third-party HackiOS evidence. It helps discover board inputs; its XNU fork and drivers are not UniXNU-ready components.

The repository's `citrus-assets/citrus.dtb` from that commit is retained as [`package/boot/citrus.dtb`](package/boot/citrus.dtb), SHA-256 `1d398674c382319b426b61df9f9fcd88e1fe8a865180f80ea038488c6ba7cde7`; it is the device tree `board.toml` `[bootimg] dtb` hands to BootShim, and it cannot be regenerated from `dts/citrus.dts`, which carries only the sourced memory and carveout facts.

The matching [Mu-Silicium Citrus package](https://github.com/Project-Silicium/Mu-Silicium/tree/e51cd877e31c8fbb322032dc4cb6715e83d25ad3/Platforms/Xiaomi/citrusPkg) exists at `BASE` commit `e51cd877e31c8fbb322032dc4cb6715e83d25ad3`. Its `Resources/DTBs/citrus.dts` provides the three DDR banks now used in `dts/citrus.dts`; its `MemoryMapLib.c` provides the firmware allocation map summarized below. This is stronger board-specific evidence than the merged Android DTB's zero-filled `/memory` property.

## Facts recorded by that port

- Device: POCO M3 / `citrus`, 4 GB SKU, Qualcomm SM6115 (Snapdragon 662 / Kamorta).
- CPU: eight cores, four Kryo 260 Silver (MPIDR 0..3) and four Gold (0x100..0x103); GICv3 distributor `0x0f200000`, redistributor `0x0f300000`. The HackiOS notes describe Cortex-A53/A73 ARMv8.0 with `TGran16=0`; its citrus kernel uses 4 KiB pages.
- Boot: fastboot boot, Mu-Silicium UEFI, Android boot image header v0. The device profile records FD base `0x5fc00000`, FD size `0x00300000`, framebuffer `0x5c000000`, and payload base `0x80000000`. Verify these against the selected Mu-Silicium citrus package before use.
- Display/input: GOP framebuffer; FocalTech FT8719/FT8720M touchscreen.
- GPU: Adreno 610; Wi-Fi: WCN3980 using the ath10k/SNOC path. These require UniXNU driver/component implementations. HackiOS also notes that GPU, Wi-Fi, and audio firmware are extracted from stock Android.
- Its merged citrus DTB was built from crDroid Android 16 `boot.img` + `dtbo.img` (`crDroidAndroid-16.0-20261110-chime-v12.13.zip`).

## Reserved memory reported from that DTB

| Region | Base | Size | Notes |
| --- | ---: | ---: | --- |
| Hyp | `0x45700000` | `0x00600000` | no-map |
| XBL/AOP | `0x45e00000` | `0x00140000` | no-map |
| Secure apps | `0x45fff000` | `0x00001000` | no-map |
| SMEM | `0x46000000` | `0x00200000` | Qualcomm shared memory |
| Modem | `0x4ab00000` | `0x06900000` | MPSS |
| Video PIL | `0x51400000` | `0x00500000` | no-map |
| WLAN MSA | `0x51900000` | `0x00100000` | WCN3980 |
| CDSP | `0x51a00000` | `0x00a00000` | no-map |
| ADSP PIL | `0x53800000` | `0x02200000` | no-map |
| IPA firmware | `0x55a00000` | `0x00010000` | no-map |
| IPA GSI | `0x55a10000` | `0x00005000` | no-map |
| GPU | `0x55a15000` | `0x00002000` | no-map |
| Removed | `0x60000000` | `0x03900000` | no-map |
| Continuous splash | `0x5c000000` | `0x00f00000` | overlaps display dump/DFPS aliases |
| Display dump / DFPS | `0x5cf00000` | `0x00100000` | two source nodes share same range |
| ramoops | `0x64000000` | `0x00400000` | persistent log buffer |

The source notes also list modem (`0x06080000`), APCS mailbox (`0x0f111000`), RPM message RAM (`0x045f0000`), IPA (`0x05800000`) and WCN3980 (`0x0c800000`) resources and IRQs. Bring these into the ADT only when a corresponding UniXNU subsystem is implemented and each binding is checked.

## Remaining board inputs

The merged Android DTB's `/memory` node has `reg = <0 0 0 0>`, but the pinned Mu-Silicium Citrus DTS supplies the three banks now copied into the board DTS: `0x40000000+0x3dd00000`, `0x80000000+0x40000000`, and `0xc0000000+0x80000000`. Its UEFI memory map describes the low DDR handoff from `0x40000000` through `0x62000000`, including the named kernel, PIL, display, firmware-volume, FD, heap and runtime regions; check that map against the exact UEFI build before booting. The merged DTB also has dynamic reusable carveouts without fixed `reg` values; those are not copied into the DTS.

UEFI's Citrus `MemoryMapLib.c` assigns the initial `Kernel` range `0x40000000+0x05700000`, HYP `0x45700000+0x00600000`, boot info `0x45d00000+0x00020000`, SMEM `0x46000000+0x00200000`, PIL reservation `0x4ab00000+0x09400000`, DXE heap `0x53f00000+0x02800000`, display reservation `0x5c000000+0x01000000`, FV `0x5f800000+0x00200000`, ABOOT FV `0x5fa00000+0x00200000`, UEFI FD `0x5fc00000+0x00300000`, and SEC/runtime areas up to `0x62000000`. Payload staging at `0x80000000` is outside that initial map and must stay clear of the DTB's second/third RAM banks and firmware allocations.

The Citrus Mu-Silicium package source and build workflow are available at the pinned `BASE`; `board.toml` now points at its actual `Platforms/Xiaomi/citrusPkg/citrus.dsc` and `Build/citrusPkg/...` output. UniXNU-specific firmware integration still needs review: include DarwinBoot, UniXNU, the initrd filesystem drivers, and the correct handoff/boot image settings. The repo's custom XNU drivers (including FocalTech touch, Adreno 610 and Wi-Fi) are not compatible drop-ins for UniXNU.

## Upstream references

- [Device profile](https://github.com/aninditoyoga/hackios-xnu-citrus/blob/1c0b26c1819e627e385b24a11650f42c2ac3e5e5/common/devices/citrus.conf)
- [SM6115 DTB notes](https://github.com/aninditoyoga/hackios-xnu-citrus/blob/1c0b26c1819e627e385b24a11650f42c2ac3e5e5/docs/citrus-dts-notes.md)
- [Citrus loader platform](https://github.com/aninditoyoga/hackios-xnu-citrus/blob/1c0b26c1819e627e385b24a11650f42c2ac3e5e5/common/devices/citrus.platform.c)
- [Porting notes](https://github.com/aninditoyoga/hackios-xnu-citrus/blob/1c0b26c1819e627e385b24a11650f42c2ac3e5e5/docs/PORTING.md)
- [Mu-Silicium Citrus DDR DTS](https://github.com/Project-Silicium/Mu-Silicium/blob/e51cd877e31c8fbb322032dc4cb6715e83d25ad3/Resources/DTBs/citrus.dts)
- [Mu-Silicium Citrus firmware memory map](https://github.com/Project-Silicium/Mu-Silicium/blob/e51cd877e31c8fbb322032dc4cb6715e83d25ad3/Platforms/Xiaomi/citrusPkg/Library/MemoryMapLib/MemoryMapLib.c)
- [Mu-Silicium Citrus DSC](https://github.com/Project-Silicium/Mu-Silicium/blob/e51cd877e31c8fbb322032dc4cb6715e83d25ad3/Platforms/Xiaomi/citrusPkg/citrus.dsc)
