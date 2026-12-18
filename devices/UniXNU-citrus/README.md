# Xiaomi POCO M3 (citrus)

Follow [Port a device](https://unixnu.com/porting/) from input collection through publication. Complete the [driver adaptation checklist](https://unixnu.com/porting/drivers) before selecting board-dependent components.

This is an initial POCO M3 (citrus) bring-up tree based on Qualcomm SM6115. Its memory banks and fixed carveouts come from the pinned Citrus DTB and Mu-Silicium platform source. Firmware integration and peripheral drivers still need UniXNU-specific work.

- Default OS profile: `ipados-17.7.11-21H461` (legacy arm64).
- Page tables: 4 KiB CPU pages, matching reported ARMv8.0 Cortex-A53/A73 cores (`TGran16=0`).
- Initial component list is limited to platform, CPU, and loader support. Display, upstream HackiOS Adreno 610, WCN3980, audio, and touch code still need Citrus-specific UniXNU integration.

Read [hardware-source-notes.md](hardware-source-notes.md) for facts from the linked HackiOS citrus port. Its custom kernel drivers are not drop-in UniXNU components. Complete and verify DTS/firmware integration before building.

1. Read `AGENTS.md` and [hardware-source-notes.md](hardware-source-notes.md).
2. Review the board name, firmware paths, and conservative component list in `board.toml`. Add the shared `UniXNURamDiskDxe` and filesystem dependencies to the firmware DSC and FDF using the [firmware integration guide](https://unixnu.com/porting/uefi-firmware#required-integration).
3. The SM6115 common profile is pinned in `feeds.toml`; verify its source revision before fetch/build.
4. Review the sourced memory map and fixed carveouts in `dts/citrus.dts`; complete board peripheral nodes and update the source record as their UniXNU drivers are integrated.
5. Pin the official firmware archive in `board.toml` `[firmware.image]` and list the extracted inputs and SHA-256 hashes in `proprietary-files.txt`; extracted firmware lives in no repository.
6. Set partition geometry and payload runtime inputs from the device's records.
7. Match the identity in `porting.toml` to `board.toml`. Cover every selected component and transitive dependency, with board-specific ownership paths, findings, and completion criteria.
8. Enable the template CI workflows (`.github/workflows/package.yml` and `.github/workflows/porting-record.yml`) and require the `Porting record` check on the official device branch.
9. Set `example = false` only after inputs and checks are complete. Inspect the resolved build command with `scripts/package.sh --dry-run`, run `scripts/package.sh --check --os <profile>`, and commit the generated `unixnu.lock`; keep local overrides in the ignored `local.toml`.
10. Complete the shared [repository checklist](https://unixnu.com/porting/device-repository#completion), build and record results, then follow [publication](https://unixnu.com/porting/device-repository#publish). Add the **`unixnu` GitHub topic** and verify it appears in the repository topics.

Dynamic memory reservations, firmware handoff verification and peripheral driver integration remain bring-up inputs; see `hardware-source-notes.md`.
`patches/xnu/series` lists board patches in application order. `package/` contains
board packaging. Shared resources come from the selected SoC and component sources.

- [Device repository](https://unixnu.com/porting/device-repository)
- [Device tree](https://unixnu.com/porting/device-tree)
- [Component catalog](https://unixnu.com/reference/components)
- [Migration](https://unixnu.com/porting/migration)

## Packaging commands

```sh
scripts/package.sh --dry-run --os 17 --page-size 4k
scripts/package.sh --check --os 17
scripts/package.sh --os 17 --page-size 4k --uefi ../../Mu-Silicium
scripts/package.sh --os macos --page-size 16k --gpu-backend native --uefi ../uefi-citrus --init-data
```

Pass `--page-size 4k` to build the optional 4 KiB CPU defconfig (`*_4k_defconfig`),
or `--gpu-backend m2v` to fall back to the deprecated `AdrenoMetal` backend.

## Porting record

`porting.toml` is the shared maintainer and agent record. Publish it with
`board.toml` and the `unixnu` topic. The central catalog workflow pins the
source and generates both language editions twice daily. Put board driver
submodules in this device repository. See the [record guide](https://unixnu.com/porting/records)
and [UFS guide](https://unixnu.com/porting/ufs).

```sh
python3 scripts/porting-record.py check --device ../UniXNU-citrus
```

Run this command from the `UniXNU` checkout.

## Local builds and boot diagnosis

Copy `unixnu.citrus.toml` to `unixnu.local.toml` in the main `UniXNU` checkout and fill
in device inputs using the [configuration reference](https://unixnu.com/reference/configuration#local-build-inputs).
Read [boot arguments](https://unixnu.com/xnu/boot-arguments#apply-arguments)
before changing the command line. Rebuild the payload and boot image after
argument changes. Use the [green-bar diagnosis](https://unixnu.com/guide/debugging#green-bar)
for stalls at loader handoff. Record the last confirmed stage and relevant logs.
