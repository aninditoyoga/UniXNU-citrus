# Acer Swift Go Pro AI SFA14-11 \(Snapdragon X Elite X1E-78-100, Adreno X1-85\): native EL1 4 KiB macOS 27.3 bring-up via stock ARM64 UEFI

[Megumi-Kato-Luo/UniXNU-acer-sfa14-11](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11)

<div v-pre>

Acer Swift Go Pro AI SFA14-11-QWU1 \(X1E-78-100, Adreno X1-85 0x43050c01\): macOS 27.3 native EL1 4 KiB bring-up via stock ARM64 UEFI. Facts from a single Windows-side round \(2026-12-23\) plus Mac-side source review \(2026-12-24\). No XNU on-device run.

Source record: [porting.toml](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/porting.toml), `dbf162cda425532a08ad872e1894bbb65bf7d7bb`.

This page is generated from the device record.

| Area | Status |
| --- | --- |
| [Configuration](#configuration) | `host-verified` |
| [Firmware and boot](#firmware) | `host-verified` |
| [Storage and root](#storage) | `host-verified` |
| [pcie](#pcie) | `host-verified` |
| [Display](#display) | `host-verified` |
| [Input](#input) | `host-verified` |
| [Network](#network) | `host-verified` |
| [GPU](#gpu) | `host-verified` |
| [Power](#power) | `planned` |
| [CPU and interrupts](#cpu) | `host-verified` |
| [Memory and DMA](#memory) | `host-verified` |
| [Audio](#audio) | `planned` |
| [Image assembly](#packaging) | `host-verified` |
| [Diagnostics](#diagnostics) | `host-verified` |

## Configuration {#configuration}

`host-verified`

Components: `ArmDTPlatform`, `ArmCpu`, `SoftwareAES`, `XnuPrelink`, `DarwinBoot`.

### Hardware and dependencies {#configuration-inputs}

- Format 2 field structure from ccmd16/UniXNU-yoga-slim7x HEAD 2ad5ffd9a88fc9cc5e6eb3a124ef29a65edeb5f5.

### Configuration {#configuration-configuration}

- Defconfig keeps only the baseline symbols; board-specific values are left as TBD and must come from this board.

### Procedure {#configuration-procedure}

- Run ./unixnu defconfig acer\_sfa14\_11\_macos\_defconfig -D &lt;device repo&gt; and python3 scripts/porting-record.py check --device &lt;device repo&gt; once the device repository exists.

### Development findings {#configuration-findings}

- Defconfig symbols are carried from the baseline file; CONFIG\_XNU\_OWNER\_DATA\_VOLUME\_UUID is that board's own data volume UUID and cannot be reused, so this board keeps a TBD placeholder.
- The force\_load archives in the baseline defconfig are named after the baseline board; the archive names in this board's defconfig must match this board's build scripts.
- kit and catalog membership for this board are not decided; the Sm8550Platform kit is pinned only because the baseline uses the sparse path to resolve Adreno740 header and source dependencies.
- Canonical component ID for the mainline Metal frontend is NativeMetal. AdrenoMetal is the deprecated legacy name still present in the baseline include list, so this board selects NativeMetal.
- Patch series check \(F2 closed\): device:patches/xnu/hamoa-series applies sheng-platform-power.patch then hamoa-oryon-smp.patch, which sets MAX\_CPUS 12 and MAX\_CPU\_CLUSTERS 3, adds HAS\_CLUSTER 1 and NO\_CPU\_OVRD 1, and maps MPIDR\_CPU\_ID from Aff1 and MPIDR\_CLUSTER\_ID from Aff2. This matches the baseline DTS topology of 3 clusters of 4, so the earlier '8 cores in 2 clusters' concern about the reused sm8750 feed does not apply to this board.
- patches/armcpu/hamoa-12-cpu.patch sizes the pinned ArmCpu driver to 12 slots \(replacing ARMCPU\_SMP\_SLOTS 8\) and keeps the full MPIDR affinity mask 0xff00ffffff for the GIC SGI1R target write.
- Time base \(F1\): the DTS value 19200000 and the default in tools/pack-stage1-esp.py are the same setting. The baseline added timebase-hz=24000000 with timebase-user=1 as a measured performance choice on its own board \(device evidence run 49096094217, revision 320457474ec3e05fa4b016c1a49d9119ea3407e0: launchd to WindowServer 143 s to 24.0 s\). These are two different paths, not one contradiction. This board keeps 19.2 MHz as the hardware value and reproduces the 24 MHz override only as a controlled A/B test.
- R2 XNU build path assessed 2026-12-26 \(host-validation level; docs/R2\_XNU\_BUILD.md\): main checkout UniXNU/UniXNU @ ef97191f9624513d043f72de91f778d8e3f4f3d3 carries the macos-27.3-26C5035r OS profile \(arm64e, target=macosx, ios\_version 27.0, optional 4 KiB page mode\). XNU source = apple-oss-distributions/xnu tag xnu-12377.121.6 \(commit ac9718fb1af618d5ce8678d0dc6e8a58f252216f\); Darwin 26 source unpublished, the patch series bridges macOS syscalls/KPIs \(Apple's own kernel for this build is xnu-13432.60.57; other boards boot 26C5035r on this exact profile per main-repo device records\). kernelcache comes from the profile-embedded macOS 27.3 IPSW URL \(HEAD 200, 27,206,093,542 bytes\) with prelink sha256 pin. Kit ran for real against the pinned baseline snapshot: defconfig + status resolved 16 components and the four patch-series layers; scripts/porting-record.py check passed 14 areas. Embedded components compile via anchor-based archive scripts \(build-yoga-usb-storage.py pattern\) - our channel-B adapter lands the same way via a board build-s2b-staging.py. Host decision open: A local Xcode 26.x \(only gap on this machine, ≈40 GB\) / B GitHub macOS runner \(Xcode 26.6 preinstalled but build-check only - artifact step is ours\) / C Linux toolchain \(no Xcode; no container on this machine\).

### Completion criteria {#configuration-completion}

- Device repo stood up at the workspace root \(board.toml/feeds.toml/configs/dts/patches/tools all at repo root; Format 2\). Kit defconfig + status resolve cleanly for this board \(2026-12-27\): 186 patches across four series layers, all refs pinned \(xnu ac9718fb1af6, edk2 cfb93724a06f, sm8750 feaa135df476\). F1/F2 resolved at source-review level; time base re-opened then narrowed by GTDT CntFreqBase=0xFFFFFFFF \(unspecified; CNTFRQ\_EL0 is the source of truth\).

### Current limits {#configuration-limits}

- No board kernel built yet; the kit runs were resolution-only \(defconfig/status/check\). Hardware: NOT RUN.

### Next action {#configuration-next_action}

- Configuration CLOSED \(defconfig + status + porting-record check all green 2026-12-27; repo published as Megumi-Kato-Luo/UniXNU-acer-sfa14-11\). Next: host decision A/B/C \(docs/R2\_XNU\_BUILD.md section 2; A recommended\), then first ./unixnu build kernel smoke, wiring tools/build-acer-sfa14-11-stage1-stubs.py symbol sets from link errors and build-s2b-staging.py anchors \(O1-O4\).

### Evidence {#configuration-evidence}

- `source`: [Full file read \(1154 bytes\); 24 symbols, board-specific values identified.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/baseline/yoga_slim7x_macos_defconfig)
- `source`: [Format 2 sections and adt blocks read \(4405 bytes\); field semantics matched to board/board.toml.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/board.toml)
- `source`: [Two entries: arch:../../../patches/xnu/sheng-platform-power.patch and hamoa-oryon-smp.patch.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/patches/xnu/hamoa-series)
- `source`: [MAX\_CPUS 8/2 changed to 12/3, HAS\_CLUSTER 1, NO\_CPU\_OVRD 1, CPU\_ID from Aff1 and CLUSTER\_ID from Aff2.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/patches/xnu/hamoa-oryon-smp.patch)
- `source`: [ArmCpu sized to 12 slots, ARMCPU\_SMP\_SLOTS 8 removed, affinity mask 0xff00ffffff, SPI IPI range check kIpiSpiBase + 12 &lt;= 1020.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/baseline/repo/patches/armcpu/hamoa-12-cpu.patch)
- `source`: [Default kernel\_args carry timebase-hz=19200000; board.toml overrides with 24000000.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/baseline/repo/tools/pack-stage1-esp.py)
- `host`: [defconfig emitted .config; status resolved the full module/patch matrix \(186 patches incl. device series; all refs pinned\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/configs/acer_sfa14_11_macos_defconfig)
  Command: <code>./unixnu defconfig acer_sfa14_11_macos_defconfig -D ../Macos &amp;&amp; ./unixnu status -D ../Macos (kit UniXNU @ ef97191f9624513d043f72de91f778d8e3f4f3d3, 2026-12-27)</code>. Revision: `ef97191f9624513d043f72de91f778d8e3f4f3d3`.
- `source`: [Record schema read: 13 required areas; host/device evidence needs command + 40-hex commit revision; component closure checked against components.toml.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/docs/R2_XNU_BUILD.md)
- `host`: [14 structured areas checked - PASS; all host/device evidence bound to real commits and in-repo files.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/porting.toml)
  Command: <code>python3 scripts/porting-record.py check --device ../Macos (kit @ ef97191f9624513d043f72de91f778d8e3f4f3d3, 2026-12-27)</code>. Revision: `ef97191f9624513d043f72de91f778d8e3f4f3d3`.

## Firmware and boot {#firmware}

`host-verified`

Components: `DarwinBoot`.

### Hardware and dependencies {#firmware-inputs}

- 18 .mbn blobs in DriverStore/FileRepository with manifest and SHA-256 in docs/FIRMWARE\_MANIFEST.md; stock Acer ARM64 UEFI \(BIOS 1.00, QCOM - 8380, 2024-06-07\).

### Configuration {#firmware-configuration}

- No OEM firmware flashing. Boot via stock ARM64 UEFI + GOP with an external USB ESP; Secure Boot recorded as disabled from a prior record, unverified this round.

### Procedure {#firmware-procedure}

- Extract only the blobs the XNU side consumes, record path, source, SHA-256 and consumer in proprietary-files.txt.

### Development findings {#firmware-findings}

- The prior claim that a disk partition is the only blob source is overturned: the disk has 4 partitions and partition 4 is a data volume; DriverStore already provides ADSP, CDSP, VSS, EVA, WLAN and HDCP blobs without flashing.
- Which WLAN firmware variant the device loads \(hmt or hsp\) is unknown; both driver packages are present on the Windows side.

### Completion criteria {#firmware-completion}

- Manifest and hashes are reproducible from the target machine without flashing.

### Current limits {#firmware-limits}

- Blob contents are not in this workspace. Partition contents are unknown; the ESP read was denied \(administrator required\).

### Next action {#firmware-next_action}

- List the blobs the XNU side actually requests, then fill proprietary-files.txt and re-read the ESP as administrator.

### Evidence {#firmware-evidence}

- `host`: [Firmware version, device presence and the ADSP/Slimbus path recorded on a single round \(2026-12-23\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/devices.csv)
  Command: <code>admin PowerShell round 2026-12-23: Get-PnpDevice + pnputil /enum-drivers</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [18 blobs with file name, source package, size and SHA-256.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/docs/FIRMWARE_MANIFEST.md)
- `host`: [2026-12-25: 15 ACPI firmware tables exported through kernel32 GetSystemFirmwareTable and archived with hashes \(IORT/APIC/MCFG/GTDT/PPTT/SPCR/DBG2/SDEV/TPM2/UEFI/FACP/CSRT/BGRT/FPDT/DSDT\). MSDM excluded as a credential \(both copies deleted unread\). Decode in docs/ACPI\_TABLES.md.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/provenance.csv)
  Command: <code>powershell -File tools/dump_acpi_windows.ps1 (admin, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [Component review 2026-12-25 closes the handoff gap: start\(\) consumes /chosen/memory-map PackedRAMDisk \(16B phys+len slot; DBRDISK1 blob &lt;=256 MiB, extents &lt;=65536, logical &lt;=2^40, big-seed path above 2 GiB\) or RAMDisk; kernel exports native\_ram\_block\_seed\_sha256; boot-args data-fua/data-reset/boot-payload-release. Catalog pin in evidence/upstream/components-unixnu-main.toml. Snapshot evidence/baseline/ramblock/.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/baseline/ramblock/NativeRamBlock.cpp)
- `source`: [Stage-1 chain review 2026-12-25: DarwinBoot is a UEFI\_DRIVER producing gUniXNULoaderProtocolGuid; its AdtNode\(\) fills /chosen/memory-map slots \(RAMDisk xor PackedRAMDisk, TrustCache, GpuAddon, RootPolicies, darwinboot-memory-size/floor/excluded, darwinboot-loader-inputs\) and RamdiskLayout\(\) validates DBRDISK1 with the same constraints as the kernel side. KeepPacked passes the blob straight to NativeRamBlock. Snapshot evidence/baseline/darwinboot/.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/baseline/darwinboot/DarwinBoot.c)
- `source`: [First-stage review 2026-12-25: BOOTAA64.EFI=UniXNU.efi reads unixnu.toml; initrd is boot-volume-file only; \[\[block\_slice\]\] publishes read-only firmware BlockIo views \(writable defaults false\) but copies nothing. Board-side first-stage extension is therefore required for internal-NVMe window staging \(D4 S2b\). Data-seed channel already exists \(initrd=Payloads/scratch-data.img + macos-data-seed.yml recipe\). Snapshot evidence/baseline/unixnu-app/.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/baseline/README.md)
- `host`: [G1 round 4 2026-12-25: firmware self-reports UEFI 2.90 \(INSYDE Corp., 0x00000000\) — the BIOS house behind the QCOM/8380 identifier, first direct confirmation.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/g1/run4/00_ver.txt)
  Command: <code>UEFI Shell: ver (startup.nsh v4, run4, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.

## Storage and root {#storage}

`host-verified`

Components: `RamBlock`, `QcomDwc3`, `VerifiedRoot`.

### Hardware and dependencies {#storage-inputs}

- Kingston OM8PGP41024Q-A0, 1024209543168 bytes, 4 partitions \(Recovery, System/ESP, Basic, Basic data\).

### Configuration {#storage-configuration}

- Hard gate: the internal NVMe as the root volume. The baseline reaches root through external USB first \(QcomDwc3\) and only then PCIe NVMe, so this board's selection and mount order need confirming.

### Procedure {#storage-procedure}

- Verify PCIe enumeration, reset timing, APFS mount and Data persistence on device.

### Development findings {#storage-findings}

- Mainline reference file places NVMe on &amp;pcie6a with vddpe-3v3-supply = &lt;&amp;vreg\_nvme&gt;, reset GPIO 152 and wake GPIO 154, nvme\_reg\_en on gpio18. Source-review reference only.
- Partitions 3 and 4 are kept during Stage 1-2.
- Driver gap \(F5\): the component catalog lists ShengUfs, RamBlock, VirtioMmioBlock and VerifiedRoot for the storage and root capability, and there is no PCIe NVMe implementation. ShengUfs fits the baseline board's UFS, not this board's M.2 NVMe, so the internal-NVMe root gate has no maintained driver path. It needs a new PCIe host plus NVMe namespace driver, or a firmware block I/O route, before the gate can be met.
- Working order that does not depend on that gap: external USB root through QcomDwc3 first \(the baseline reaches root this way\), then the internal NVMe path.
- Endpoint identity measured 2026-12-24 \(single Windows round, G7\): controller PCI\\VEN\_2646&amp;DEV\_501B&amp;SUBSYS\_501B2646 at device 0 function 0 \(0x2646 is Kingston Technology; external Linux probes of this model report the same 2646:501b\), parent root port PCI\\VEN\_17CB&amp;DEV\_0111, parent root complex ACPI\\PNP0A08\\6. Exactly two root ports exist on this machine; the other hosts Wi-Fi 17cb:1107, confirming the baseline device ID at device level.
- Gate plan \(2026-12-24 round 3\): S2a external USB root, S2b firmware block I/O staging the internal NVMe content into a volatile RAM root, S2c in-kernel PCIe plus NVMe as the real gate. See docs/NVME\_PCIE\_PLAN.md.
- SMMU assumption corrected: the earlier inference from mainline hamoa.dtsi that PCIe endpoint DMA needs no SMMU \(no iommus, dma-coherent\) is void for this board, which boots through UEFI plus ACPI. The baseline IORT study assigns Wi-Fi SID 0x40100 and storage SID 0x60100 to the same SMMUv3 and states that coherency alone does not establish identity DMA, with a default 32-bit DMA mask and a required bounded map\_phys. This board must read its own IORT before choosing a stream ID. See docs/NEGATIVE\_RESULTS.md entry 13.
- Baseline support state: neither main nor any of the 35 refs of ccmd16/UniXNU-yoga-slim7x contains an NVMe block-device implementation. The claim that Yoga already supports the internal NVMe as root is not supported by the collected evidence. See docs/NEGATIVE\_RESULTS.md entry 14.
- Decision D4 \(owner, 2026-12-25\): S2b's firmware block read runs in the LOADER stage, not in the kernel. Loader contract \(design inference until G1\): enumerate handles supporting EFI\_BLOCK\_IO, identify the internal NVMe via its device path \(PCI instance 6 root complex, dev 0 fn 0 per G7 and MCFG segment 6\), stage only the byte ranges the boot needs from the partitions recorded in evidence/partitions.csv, copy them into a contiguous RAM buffer allocated as EfiRuntimeServicesData so it survives ExitBootServices, and hand the kernel a RamBlock description \(base, size, block size\). The kernel carries no storage duty before S2c. Acceptance: kernel mounts the RAM buffer as root and the staged ranges hash SHA-256 identical on both sides; 32 GB RAM bounds are a non-issue for a range-limited stage. G1 verified the prerequisite the same day: the stock UEFI carries an NVMe driver and publishes EFI\_BLOCK\_IO per GPT partition — device path PcieRoot\(0x6\)/Pci\(0x0,0x0\)/Pci\(0x0,0x0\)/NVMe\(0x1,&lt;EUI64 redacted&gt;\)/HD1\|HD3\|HD4, namespace ID 1, LBAs byte-exact against evidence/partitions.csv — so the loader can address staging ranges by partition GUID. Round 2 the same day added the whole-disk handle \(arbitrary LBA ranges work\) and six byte-exact LBA fields, and showed BLKx alias numbering is unstable across boots \(HD4 was BLK7, then BLK6\) — loader matching keys on device path and GPT partition GUIDs only. The v3 probe rerun still owes: driver name, the HD2/BLK1/BLK4 identities, devtree, memmap, hdinfo.
- S2b staging-logic prototype built 2026-12-25 \(build and unit test level, host-side only\): s2b\_proto/ compiles with -Werror; DBRDISK1 packer/validator mirrors DarwinBoot RamdiskLayout\(\) and RamBlock ramPackedLayout\(\); seedIdentity \(&lt;=2 GiB path\) matches an independent Python reference byte for byte; extent counts and blob sizes match expectations; 6 adversarial corruptions rejected; section-3 identification rules pass accept/reject cases. Not yet: big-seed identity reference test, the thin UEFI layer \(BlockIo reads + loader-protocol call\), manifest/partition-GUID wiring. No device or firmware touched.
- S2b thin UEFI layer written 2026-12-25 \(compile level\): s2b\_proto/uefi/S2bStage.c + S2bStage.inf \(UEFI\_APPLICATION\) implement the whole channel-A path — ASCII manifest \\S2B\\manifest.txt on the boot volume, internal whole-disk BlockIo located strictly by section-3 device-path rules \(never BLKx alias/EUI64/serial; /HD\( filtered\), GPT parse, partition by GUID, DBRDISK1 pack into an EfiRuntimeServicesData copy, seedIdentity printed as the D4 acceptance hook, optional diagnostic blob on the ESP \(only volume written; internal disk read-only\), LoadImage+StartImage of DarwinBoot.efi, loader-protocol handoff with Request-&gt;Ramdisk. Shared logic is dependency-free dual-mode via s2b\_proto/s2b\_std.h. The loader-protocol struct/GUID is copied verbatim from the pinned snapshot and declared locally. Syntax-checked with -Wall -Werror against real edk2 headers \(MdePkg, AArch64 include dirs, -fshort-wchar; edk2 @ ad79787acf3995160bfb2656b2dfccc1658b52cb, sparse MdePkg/Include only, snapshot evidence/upstream/edk2-inc/\). Compile level only: not built through a full edk2 workspace, never loaded or run on the target. Runtime gaps: DTB provisioning \(Request-&gt;DeviceTree left NULL\), IoAlign/LogicalBlockSize confirmation, DMA-behaviour of high-address staging.
- S2b pack-stage ADT slot reservation + real build 2026-12-25 \(round 18\). DarwinBoot Boot\(\) contract refined by source review: it reads &lt;KernelPath&gt;.adt from the volume itself, REJECTS non-NULL Request-&gt;DeviceTree, and fills slots with strict in-place 16-byte \(phys,len\) WriteUnaligned64 patches — AdtNode only finds existing properties, the ADT is never resized; presence is paired \(Ramdisk input &lt;=&gt; zero RAMDisk/PackedRAMDisk slot; TrustCache slot &lt;=&gt; .trustcache file\). Hence pack-time pre-placement. Board tool tools/s2b\_pack/adt\_slots.py \(pure Python, no UniXNU dep\): FDT to ADT converter, place \(16B zero slots PackedRAMDisk / optional TrustCache / RamBlockWindows\), check \(mirrors pack-stage1-esp.py assertions\), fill \(same-length in-place patch, the channel-B RamBlockWindows runtime route = fill the .adt on the boot ESP just before StartImage\). selftest+e2e green \(build and unit test\). The thin layer then built for real: board/edk2/S2bStage.dsc + s2b\_proto/S2bProto.dec, edk2 ad79787 \(full tree, submodules\) + Arm GNU Toolchain 13.2.rel1 darwin-x86\_64 aarch64-none-elf \(sha256 8473b672...\), build -a AARCH64 -t GCCNOLTO -b RELEASE -&gt; S2bStage.efi 61440 bytes PE32+ AArch64 subsystem 10 \(artifact+provenance evidence/build/s2bstage/, sha256 01f13f9e5d9e2b30df18d7b59655edd29d2b81b66b4c9fe63f6b60f82cf1d409\). Upstream drift noted: GCC5 dropped \(GCCNOLTO + GCCNOLTO\_AARCH64\_PREFIX\), BaseCpuLib class renamed CpuLib, StackCheckLib+StackCheckFailureHookLib required, GCC13 BasePrintLib emits real memcpy and ArmPkg CompilerIntrinsicsLib is gone — board shim s2b\_proto/uefi/IntrinsicsLib + BaseMemoryLibOptDxe instance. Still compile/link level; nothing ran on the board.
- S2b round 19 \(2026-12-26, build and unit test\): big-seed seedIdentity parity closed with an independent Python reference mirroring SeedDisk.h \(seedImportSparse skip of interior all-zero extent pages + SHNGSEED2 big-path stream\); it immediately caught a real bug — our C big path hashed interior zero pages that upstream never keeps; fixed in dbrdisk1.c \(s2b\_dbr\_pack output never has such pages, so self-produced channel-A blobs unaffected\). The channel-B host logic layer landed: s2b\_proto/rbdesc.&\#123;h,c&\#125; serializes and structurally validates the URB1 handoff block \(length-vs-count tail accounting, bytes=cnt\*bs, 4KiB-aligned phys, window-inside-disk via subtraction-safe bounds, coverage enum, FULL implies off=0, reserved=0\) with accessors; probe selftest adds the round-trip plus 10 single-byte corruptions all rejected. Still missing: the in-kernel adapter class \(descriptor to block device\), the real System-volume packed-size measurement after macOS install, and everything device-level. All files re-checked green under -DS2B\_UEFI against edk2 headers; host suite ALL PASS.
- S2b round 20 \(2026-12-26, compile/link level\): the channel-B write path is wired into S2bStage. Manifest key winb &lt;partGuid&gt; &lt;lbaOff&gt; &lt;lbaCount&gt; \(presence selects B\); per window ReadBlocks -&gt; SHA-256 -&gt; own EfiRuntimeServicesData buffer; URB1 handoff block assembled and self-validated; then an in-place patch of chosen/memory-map/RamBlockWindows \(16-byte phys,len\) in &lt;KernelPath&gt;.adt on the boot volume via the new shared bounds-checked ADT walker s2b\_proto/adt.&\#123;h,c&\#125;; missing slot fails with the exact pack command \(place --no-packedramdisk — channel B packs must not carry PackedRAMDisk since DarwinBoot rejects input-less slots; adt\_slots.py gained that flag plus negative assertions\). Channel A untouched; request branches per channel \(B: Ramdisk=NULL\). C walker offset-pinned against adt\_slots.py in the host suite \(ADTWALK PASS: identical offsets, 16-byte-only touch, truncated/bad-path rejected\). edk2 rebuild passes: S2bStage.efi 69632 bytes sha256 a5fa732707ea79b4ec820bb015e18cf88fb59f26ef3b12e9417191d980f881fa \(archive+PROVENANCE updated\); new pitfalls: GCC13 -Wmaybe-uninitialized across channel branches \(A vars initialized at declaration\) and gEfiFileInfoGuid needing an INF \[Guids\] entry for AutoGen to emit the definition. Still compile/link only; kernel-side adapter class and everything device-level remain open.
- S2b round 21 \(2026-12-26\): channel-B kernel adapter skeleton landed in two layers. Host logic core s2b\_proto/rbwin.&\#123;h,c&\#125; \(build and unit test\): s2b\_rb\_setup \(rbdesc validation + map callback as phys-&gt;virt AND liveness gate, uniform blockSize, absolute-LBA sort, overlapping-window rejection\), s2b\_rb\_read \(virtual disk = whole-disk LBA space; two-pass contract so gap/straddle/beyond reads return EIO without touching the destination\), s2b\_rb\_verify \(per-window SHA-256 recompute vs descriptor digests, the channel-B D4 hook, reporting only the window index\); probe selftest covers cross-window reads, gap/straddle/beyond EIO with untouched buffers, overlap and map-refusal rejection, tamper-location and restore, all green. XNU skeleton s2b\_proto/kernel/rbwin\_xnu\_skeleton.cpp is design-inference text only \(no XNU/IOKit build here\): IOBlockStorageDevice subclass following NativeRamBlock.cpp patterns line-annotated \(memory-map property fetch, gPhysBase bounds, ml\_static\_ptovirt, doAsyncReadWrite reads-only with kIODirectionIn gate, reportWriteProtection=true, registerService\), with explicit TODOs O1 service matching, O2 liveness gate pending the EFI-stub mapping device test, O3 exclusion from DarwinBoot window-return, O4 read-only contract. Compatibility fixes found by a c++ -fsyntax-only probe: extern "C" guards added to rbdesc.h/rbwin.h and explicit casts in s2b\_std.h \(C++ has no implicit void\* conversion\). Host suite ALL PASS; UEFI-mode syntax still green for all shared files.
- S2b round 22 \(2026-12-26\): stageonly mechanism-round switch added to S2bStage \(manifest key stageonly=1: full staging path runs - locate/GPT/read/pack or URB1/digests/diagnostics - but the .adt patch and DarwinBoot handoff are skipped, the URB1 table is dumped to S2B\\handoff.bin instead, then halt in Boot Services\). Rebuilt: S2bStage.efi 73728 bytes sha256 0cfb9d0661754761eff0fdd7316548220b6d9f5710e26ee8efa6fb2cd877441d \(archive updated; PROVENANCE lists all three builds\). Device runbook published: docs/S2B\_RUNBOOK.md \(+en\) rounds R1-A \(channel A: stage HD2/ESP first 32 MiB, staged.dbr back, Mac-side probe validate+identity must equal the on-screen seed\_identity\) and R1-B \(channel B: winb table, handoff.bin back\). Window choice is deliberate: HD2 is the firmware-published ESP; HD3/HD4 \(Windows data\) are forbidden for mechanism rounds; staged.dbr never enters the repo, only hashes and probe outputs archive under evidence/s2b/. R2 \(DarwinBoot+kernel, D4 two-side compare\) stays gated on the XNU build.
- S2b rounds 23-26 \(2026-12-26\): dual-mode identify + QEMU-only test build \(S2bStageTest.efi, -DS2B\_TEST\_ANY\_NVME, never on device\); runbook material prepared; FIRST DEVICE ROUND R1-A FAILED — direct boot of S2bStage.efi as BOOTAA64.EFI ends in the firmware dialog 'EFI USB Device boot failed.' Diagnostics: Secure Boot measured False, stick file hashes verified identical, the 1,105,920-byte G1 shell direct-boots the same \\EFI\\BOOT\\BOOTAA64.EFI path \(size exonerated\), PE forensics found stage/hello OptionalHeaders field-identical except sizes, and control S2bHello.efi \(20,480 B, same toolchain\) direct-boots and runs \(toolchain exonerated\). Stack hypothesis tested by a stack-reduced rebuild \(all &gt;1 KiB working sets moved to file scope; 102,400 B sha256 235c9131...\) — direct boot STILL fails, hypothesis unconfirmed. Leading suspect now: an early runtime crash/error inside StartImage whose console output the boot dialog overwrites. Next device step is the E2 shell-relay run \(startup.nsh v5 auto-executes \\S2B\\S2BSTAGE.EFI under the G1 shell; breadcrumbs, FAIL lines and exception dumps persist on screen\). Direct-boot root cause \(shared with the future UniXNU.efi path\) closes after E2 characterizes it.
- S2b rounds 27-29 \(2026-12-26\): E2 relay first try hit the NEG16 dialect trap again \(single-line 'if' rejected by the shell; v6 uses multi-line if-blocks + @echo -off — lesson: copy device-verified script patterns verbatim\). Under v6 the staged app RAN FULLY on device: breadcrumb, internal whole-disk location, GPT parse \(parts=4, CRC verified\), then 'manifest part ... not in GPT' — ROOT CAUSE: our s2b\_hextext put the 4th GUID dash at byte 12 instead of 10 \(8-4-4-8-8 groups, not canonical 8-4-4-4-12\), so GPT-rendered GUIDs never matched the manifest text from UEFI device paths. This retroactively closes the whole direct-boot-failure saga: every S2bStage run executed, hit this lookup error, returned non-success from StartImage, and the firmware's 'boot failed' dialog overwrote the console text — no firmware filter, no stack overflow. Fixed in round-29 \(dash i==10 + selftest assertion pinned to the real run4 HD2 GUID bytes\); S2bStage.efi 102400 B sha256 974de51003bf1a2992b3add94831bafc0154dd5feb2f87b6bd226bca8acfdb6f archived; screen evidence evidence/raw/S2B\_E2\_relay\_guidfail\_2026-12-26.jpg. Next device step: R1-A direct boot with round-29 \(expected to pass\), relay v6 as fallback.
- S2b round 30 \(2026-12-26\): the 23:44 E2 relay with the round-29 fix printed the disk GUID in canonical 8-4-4-4-12 form \(formatter fix verified on device\) but the partition lookup still failed — SECOND bug: s2b\_gpt\_parse copied GPT entry +0 \(PartitionTypeGUID\) as the identity instead of +16 \(unique PartitionGUID shown by device paths\); the host fixture shared the same wrong layout \(unique GUID at +0\), so no host test could catch it — meta-lesson: fixtures must be layout-isomorphic to the real structure. Fix: gpt.c reads e+16 \(empty-entry check remains the all-zero type GUID per UEFI 2.11\); make\_fixture.py writes ESP/Basic type GUIDs at +0 and unique GUIDs at +16; run.sh gained a GPT GUID PARITY section \(parser text must equal fixture unique GUIDs\). Round-30 artifacts: S2bStage.efi 102400 B sha256 2ba99ccc60ae132e095c11ece477213c857208124586ff785dc2491d4427a34c \(test build ad671d30...\); photo evidence evidence/raw/S2B\_E2\_relay29\_guidfail\_2026-12-26.jpg. Next device step: R1-A with round-30 \(direct boot or relay\) — expect 'source partition ... lba 0x200800-0x2827ff' \(cross-checkable with run4 HD2\) then pack/seed\_identity/STAGEONLY.
- S2b round 31 \(2026-12-27 00:02 device round with the round-30 build, E2 relay\): the predicted anchor line appeared on screen - 'source partition 874bf997-8ef2-488b-bd4d-eaf80234aa18 lba 0x200800-0x2827ff' - byte-consistent with run4's HD2 device path: section-3 whole-disk location, GPT parse and unique-GUID partition identity are now UPGRADED TO SINGLE-ROUND ON-DEVICE LEVEL. The run then failed at the packer: 'pack failed \(media read error, or blob &gt; cap 33685536\)'. Win/extents/cap branches are unreachable at this window by construction, so a ReadBlocks failure in the two-pass page reads is the only live cause; the old message conflated all three. Round-31: s2b\_dbr\_pack gained why/whyPage out-params; UEFI pg\_rd records failing absolute LBA + %r status and retries once \(channel-B whole-window reads also retry once\); selftest asserts why=READ. Host ALL PASS. Artifacts: S2bStage.efi 102400 B sha256 86d26f98263e111531904424a5843cb1fb658b1dea7f813243211fce0babd76b \(test d1e95b85...\). Photo evidence evidence/raw/S2B\_E2\_round30\_packfail\_2026-12-27.jpg. Next: rerun R1-A with round-31 - either the single retry absorbs a transient error and the round completes, or the screen names why/page/LBA/status for an exact fix \(genuine bad block =&gt; route around with a different window\).
- S2b round 32 \(2026-12-27 00:25 device round with round-31, E2 relay\): the new diagnostic named the fault outright - 'pack failed why=2 page=0x0 lba=0x200800 status=Invalid Parameter': the FIRST page failed with a PARAMETER error \(not device\), retry unchanged. Signature = edk2 BlockIo buffer-alignment gate: stock NvmExpressDxe advertises Media-&gt;IoAlign=0xFFF \(4 KiB\) and rejects misaligned ReadBlocks destinations; GPT buffers worked by landing page-aligned, pack\_page \(plain static, 16B\) did not; channel B's AllocatePool \(8B guarantee\) is the same class. Fix: S2B\_ALIGN\(4096\) in s2b\_std.h on every ReadBlocks destination; channel-B reads go straight into the page-aligned RSD buffer \(double copy removed\); retries stall 200 ms; whole-disk line now prints IoAlign+MediaId for live confirmation. Host ALL PASS. Artifacts: S2bStage.efi 118784 B sha256 15883c49b1095127728a7b80ad9252e84872ad94356a33e1f9f802552cbe0be7 \(test 81596aff...\). Photo evidence evidence/raw/S2B\_E2\_round31\_packwhy2\_2026-12-27.jpg. RESULT 2026-12-27 00:41: R1-A PASSED on the first round-32 attempt \(E2 relay\) - full ladder to STAGEONLY; host cross-check closed: probe validate OK, probe identity == on-screen seed\_identity character-for-character \(efbcfc9c...1a5b\), staged.dbr 29556912 B sha256 067ce450... \(transfer artifact, not archived per red line; record in evidence/s2b/R1A\_CROSSCHECK.md; success photo evidence/raw/S2B\_R1A\_success\_2026-12-27.jpg\). Channel-A loader path now single-round on-device proven.
- S2b round 33-34 \(2026-12-27 00:51 device R1-B + host work\): R1-B ladder PASSED \(round-32 via relay\): channel B staged HD2 first 16 MiB into a page-aligned RSD buffer \(phys 0xc2d3c000\), URB1 handoff block 144 bytes dumped to handoff.bin. New host subcommand probe handoff: URB1 structure VALID, desc fields all match \(file sha256 64a0c864d50f503263d214c47fc8d6ca3d913d7a7786f4fdd99e08b1c68517eb\). OPEN anomaly: expanded-R1-A first-16MiB sha \(40428491...57d21; expansion pinned bit-exact since full expansion hashes to the R1-A seed\) \!= R1-B window digest \(aa4d2e1d...16515b\). Hypotheses: H1 ESP changed between the two boots \(owner asked whether Windows booted in between\); H2 single 16 MiB ReadBlocks \!= page-wise reads \(only huge transfer ever on this board\). Mitigation shipped round-33: channel-B reads in 1 MiB page-aligned chunks \(channel A unchanged\); S2bStage.efi 118784 B sha256 fa92c23b5deed5b5a8f9ea6e4b22a0d5ca55fe14832af7a0ae68ba72d79ad99d. Discrimination protocol + 2x2 table in evidence/s2b/R1B\_CROSSCHECK.md: back-to-back boots \(R1-B r33, then R1-A r33\) with zero target-side edits between; manifest swapped only from the Mac.
- S2b round 35 \(2026-12-27 01:15 re-run pair + round-34\): owner confirms NO OS was ever booted on the target between rounds. The back-to-back round-33 pair produced FOUR pairwise-different digests \(A seed changed across boots; B desc changed; new A/B pair still mismatch\). A-old vs A-new blob: identical size and identical 9-extent layout, contents differ - small in-place metadata-style writes. Two live hypotheses: per-boot ESP writer \(firmware maintenance\) vs unstable read path \(driver DMA/cache coherency; would also explain the ORIGINAL round-32 A/B mismatch\). Discriminator shipped as round-34: channel A hashes the live window twice within one boot and prints stream\_hash1/stream\_hash2/determinism \(S2bStage.efi 126976 B sha256 c33c810cf1976203dae0432c681b18adcbd33bc07608e56ce2ec36374fac124a\). Next: two round-34 boots photographed \(all hash lines\); then if per-boot drift is indicated, per-boot-named blob copies for a byte-level diff to localize the writer. Artifact hygiene lesson: keep each boot's blob under a distinct name \(the 00:41 blob was overwritten before diffing\).
- S2b round 36 \(2026-12-27 01:36, round-34 two boots, DIRECT boot both times - no firmware dialog ever, fully closing the boot-failed saga\): within boot 1 seed==stream1==stream2=6a0a964af183f3a8e09cb3b8e5c80f5b9afdc24e56e660a5fb16b65a3a77f316; boot 2 all three equal 704f9fb7f1088c931a07aec3d2278136dc8fbdee4ded695358bca01bee11ae82. Verdict: reads are stable within a boot \(H2 set aside; H2-lite only for the old round-32 huge-read pair\), and the ESP first 32 MiB is WRITTEN between boots - H1 confirmed. Methodology: D4 two-side hash acceptance must close within one boot \(loader seed vs kernel re-hash - already designed so\); cross-boot blob comparisons are leads only. New measured fact: whole-disk IoAlign=0x8 MediaId=0x0 \(previous 0xFFF was OCR error; round-31 INVALID\_PARAMETER cause re-opened; 4 KiB alignment kept as defense\). Photos evidence/raw/S2B\_R34\_boot1/2\_2026-12-27.jpg \(sha 30955de6.../c10c2050...\). Next: two boots with per-boot-named staged blob copies for a byte-level diff to localize the ESP writer.
- S2b round 37 \(2026-12-27 01:51, writer identified via byte-level diff of a back-to-back round-34 blob pair saved under distinct names\): extent tables identical; across the full 32 MiB exactly ONE page \(1024\) and within it TWO bytes \(0x400096-97\) differ. Decode: page 0x400000 is the ESP root-directory cluster; the entry is PERSIS\~1BIN \(LFN PersistentInfo.bin, \~70 MiB, first cluster 0x1C3D outside the window\); the two bytes are the DOS last-write TIME: 2026-12-26 17:47:46 UTC vs 17:48:58 UTC - exactly the two boots \(72 s apart\). BOARD FACT: the firmware writes PersistentInfo.bin on the internal System/ESP at every boot \(its content likely changes too, outside the window\). This one fact retroactively explains ALL cross-boot digest mismatches \(the round-32 A/B pair, the four-hash review, the new pair\); H2/read-instability and the huge-transfer theory are fully retired; within-boot determinism stands. Rules: ESP forensics must close within one boot and record the boot id; the ported macOS ESP will carry this 70 MiB legacy file \(capacity/volatility planning\). Hashes: staged1 13b4564ce2d60e336565f999af5938aa3f1444fc316d534cdfa95d77e1fe1edf \(expanded 6222d23b...\), staged2 7f71005eb3dd40cc29e481045a2f8219d7fd7acb60e6a2cee8908593ce39132a \(expanded 2d80fac3...\). Record: evidence/s2b/R1B\_CROSSCHECK.md \(the writer named\). R1-A and R1-B CLOSED; next is R2 per the roadmap.
- S2b mechanism rounds PASSED on device 2026-12-27 \(R1-A channel A and R1-B channel B\): loader stages the ESP window into EfiRuntimeServicesData, packs DBRDISK1 and prints seed\_identity; the host probe reproduced the digest character-for-character; URB1 handoff block validated structurally. Section-3 identity rules, GPT unique-GUID matching \(entry +16\), 4 KiB-aligned destinations and measured IoAlign=0x8 all proven on board.
- Board rule: reads are deterministic WITHIN one boot, but the firmware writes the ESP file PersistentInfo.bin \(\~70 MiB\) EVERY boot, so cross-boot content hashes always differ. All two-side hash acceptance must close within one boot \(already the D4 design\); cross-boot comparisons are leads. Records: evidence/s2b/R1A\_CROSSCHECK.md and evidence/s2b/R1B\_CROSSCHECK.md.

### Completion criteria {#storage-completion}

- Geometry recorded from a read-only Windows round. Catalog search for a PCIe NVMe implementation returned no entry. Storage gate split into S2a/S2b/S2c with acceptance signals.

### Current limits {#storage-limits}

- No mount, no read-back, no cross-reboot persistence. Hardware: NOT RUN.

### Next action {#storage-next_action}

- G7 collected 2026-12-24 \(evidence/pci\_topology.csv\) and G8 closed on 2026-12-25 by the ACPI export \(docs/ACPI\_TABLES.md\): storage SID 0x60100 through \(segment&lt;&lt;16\)\|RID, pcie\_smmu 0x15400000 exposed as a named component, MCFG segment 6 ECAM 0x70000000. The P1 probe still closes bus-1/RID-0x100 and the identity question behaviourally. S2b stays a regular stage between S2a and S2c, so G1 \(whether the stock UEFI publishes EFI\_BLOCK\_IO for the internal NVMe\) is promoted to a prerequisite of S2b and runs in the second batch. Third batch: G2, G9 and the read-only P1 DMA probe in the first device round. Any write to the internal NVMe needs separate explicit owner authorisation with a backup taken first. Decision D4 \(2026-12-25, owner\) closed the open placement question: S2b's EFI\_BLOCK\_IO read lives in the loader stage; the loader-to-kernel RamBlock contract is recorded in the findings. G1 fully closed on 2026-12-25 \(fourth run, v4 probe pattern succeeded first try\): driver NvmExpressDxe, whole-disk handle with BlockIo2, HD2/ESP identity, devtree and memmap \(30 GiB contiguous block; \~445 MiB below 4 GiB\) all captured; SimpleFileSystem exists only on the ESP so APFS staging must use raw BlockIo; the disk serial, EUI64 and Wi-Fi MAC are redacted in all documents. Next: board-side first-stage extension is now the concrete S2b coding target \(chain reviewed 2026-12-25: UniXNU.efi reads unixnu.toml and loads DarwinBoot.efi, which fills the /chosen/memory-map slots — the slot filler needs no new code; snapshot evidence/baseline/darwinboot/ + evidence/baseline/unixnu-app/\). Work items: extend the first stage to locate the internal disk per docs/S2B\_RAMBLOCK\_INTERFACE.md §3, read GPT+windows, and feed UNIXNU\_LOADER\_BOOT\_REQUEST.Ramdisk a DBRDISK1 blob \(channel A if measured packed size &lt;=256 MiB — measure after macOS install\) or the channel-B window manifest \(needs a kernel adapter class, keep its buffers excluded from DarwinBoot's window-return\); reserve the PackedRAMDisk/RamBlockWindows slots in our pack step \(pack-stage1-esp.py mechanism\); clone the macos-data-seed.yml recipe for our Data seed and validate seed format against the catalog-pinned DarwinBoot 847e7207 \(baseline workflow pins 59fcf5d\). Status 2026-12-25: the pure-logic layer of the first-stage extension is built and unit-tested at build-and-unit-test level \(s2b\_proto/ — packer/validator/seedIdentity/GPT/identification, all tests green against an independent Python reference\); the thin UEFI layer is now written \(s2b\_proto/uefi/S2bStage.c + S2bStage.inf, compile-level: syntax-clean against real edk2 headers, never built in a full workspace nor run on device — see the findings row\). Next code steps: the real edk2 workspace build of the INF passed the same day \(S2bStage.efi 61440 bytes, evidence/build/s2bstage/\) and the pack-time ADT slot tool landed \(tools/s2b\_pack/adt\_slots.py: fdt2adt/place/check/fill, build-and-unit-test\); remaining S2b code work is wiring the full board stage-1 pack \(board DTB from the kit decision + board/dts, .adt with placed slots, S2B/manifest.txt generator with partition GUIDs after macOS install\) and the channel-B kernel adapter class. Then first device rounds bring up S2a \(QcomDwc3\) and G2 with the six DSDT USB candidates narrowed by run4's URS0-2/USB3-4 rows. The S2b mechanism rounds R1-A/R1-B are now standalone-runnable on device per docs/S2B\_RUNBOOK.md with the stageonly build \(currently round-32, sha256 15883c49...\). Status 2026-12-27 00:25: the pack failure was diagnosed live by the round-31 why-line \(EFI\_INVALID\_PARAMETER at page 0 = BlockIo IoAlign gate\) and fixed in round-32 \(aligned destinations + page-aligned channel-B reads + media printout\). Next device step: R1-B on the same round-32 binary \(manifest swap to r1b, bring back handoff.bin for the rbdesc/rbwin host check\); then R2 prep: board pack \(board DTB + placed-slot .adt + DarwinBoot\) on the device-repo/XNU-build track. Status 2026-12-27 00:41: R1-A PASSED with the two-side seedIdentity match \(evidence/s2b/R1A\_CROSSCHECK.md\).

### Evidence {#storage-evidence}

- `host`: [4 partitions with size, offset and hidden flags \(single round, 2026-12-23\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/partitions.csv)
  Command: <code>admin PowerShell round 2026-12-23: Get-Disk and partition enumeration</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [NVMe on &amp;pcie6a with regulator and reset/wake GPIO; community derivative file, not a measurement of this board.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/upstream/x1e78100-acer-sfa14-11.dts)
- `source`: [Storage and root capability lists ShengUfs, RamBlock, VirtioMmioBlock, VerifiedRoot; no PCIe NVMe entry. Snapshot evidence/upstream/site-porting-drivers.txt.](https://unixnu.com/porting/drivers)
- `source`: [ShengUfs scope is SM8550 UFS host, PHY, clocks and SMMU resources; runtime class NativeUfs; up to 32 concurrent commands, hybrid polling 200 us then sleep, zero-copy DMA up to 1 MiB per command. Snapshot evidence/upstream/site-drivers-sheng-ufs.txt.](https://unixnu.com/drivers/sheng-ufs)
- `source`: [IORT study: Wi-Fi SID 0x40100 and storage SID 0x60100 on one SMMUv3; coherency does not establish identity DMA; default 32-bit DMA mask; require bounded map\_phys.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/baseline/branch-pcie/yoga-wifi-pci.md)
- `host`: [G7 round 2026-12-24 \(single device round, Windows side, serials redacted\): controller 2646:501b dev0 fn0 under root port 17cb:0111 under ACPI PNP0A08 instance 6; Wi-Fi 17cb:1107 under the second root port; DEVPKEY\_Device\_PhysicalDeviceLocation returned Empty.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/pci_topology.csv)
  Command: <code>G7 admin PowerShell round 2026-12-24: PnP tree with PCI instance paths</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `host`: [ACPI export 2026-12-25: IORT closes G8 — SID=\(segment&lt;&lt;16\)\|RID to pcie\_smmu 0x15400000 \(named component\); storage SID 0x60100 under bus-1/RID-0x100 assumption. Full decode in docs/ACPI\_TABLES.md.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/acpi/IORT.bin)
  Command: <code>powershell -File tools/dump_acpi_windows.ps1 (admin, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `host`: [G1 four runs 2026-12-25, fully closed \(single rounds; originals evidence/g1/run4/ carry EUI64/serial/MAC, redacted digest evidence/g1/01\_run4\_findings.txt\): the stock UEFI carries NvmExpressDxe; whole-disk handle with BlockIo2/DiskIO2/DiskInfo/StorageSecurityCommand \(erase-class, red-lined\) and DiskInfo string '&lt;serial redacted&gt;-KINGSTON OM8PGP41024Q-A0'; path PcieRoot\(0x6\)/Pci\(0x0,0x0\)/Pci\(0x0,0x0\)/NVMe\(0x1,...\) with HD1..HD4 all published, NSID 1, six LBA fields byte-exact with partitions.csv, text-version partition GUIDs in the digest; SimpleFileSystem only on HD2/ESP; BLKx aliases unstable across boots; memmap: 30 GiB contiguous block at 0x880000000 plus \~445 MiB below 4 GiB. Also observed: QCA UEFI WLAN Controller with a firmware Wi-Fi SNP stack under PcieRoot\(0x4\), and a VenHw\(7CCE9C94-...\) virtual block family \(identity unresolved, excluded by matching rules\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/g1/00_screen_transcription_2026-12-25.txt)
  Command: <code>UEFI Shell startup.nsh v4 probe set (G1 runs 1-4, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `device`: [R1-A PASSED: staged ESP 32 MiB -&gt; DBRDISK1 29556912 B; on-screen seed\_identity equals host probe identity character-for-character.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/s2b/R1A_CROSSCHECK.md)
  Command: <code>docs/S2B_RUNBOOK.md R1-A ladder (round-34, direct BOOTAA64.EFI boot, 2026-12-27)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `device`: [R1-B PASSED: URB1 handoff 144 B structurally VALID, desc fields match GPT; byte-level diff named the per-boot ESP writer \(PersistentInfo.bin\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/s2b/R1B_CROSSCHECK.md)
  Command: <code>docs/S2B_RUNBOOK.md R1-B ladder (round-33/34, relay v6, 2026-12-27)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.

## pcie {#pcie}

`host-verified`

### Hardware and dependencies {#pcie-inputs}

- Internal NVMe on pcie6a \(PARF 0x01bf8000, DBI 0x70000000, ELBI 0x70000f40, ATU 0x70001000, CONFIG 0x70100000, MHI 0x01bfb000\); WCN7850 on pcie4 shares this layer.

### Configuration {#pcie-configuration}

- Take over a firmware-initialised port rather than re-powering it: the reference implementation states that firmware owns reset, rails and clocks and only validates them.

### Procedure {#pcie-procedure}

- Read-only validation: check the clock and power status block, open PARF, DBI, ATU and CONFIG, check bit29 of DBI 0x80 for link training, and confirm an enabled config-type ATU region whose bus address is 0x01000000.
- Read a 256-byte configuration header snapshot, walk the capability list rejecting missing, duplicate, bad-pointer, loop and overlapping entries, and verify endpoint identity.
- Program a MEM32 outbound ATU region only into a free slot, poll up to 100 us for it to take effect, and roll back on failure.
- Enable Memory Space and Bus Master through the command register and read it back.
- For interrupts, order is polling first, then the DWC iMSI \(DBI 0x820, 0x824, 0x828, 0x82c, 0x830\) with a 32-bit-addressable doorbell, and ITS plus MSI-X only later.

### Development findings {#pcie-findings}

- The baseline has a working PCIe host layer on X1E, but on the unmerged branch feat/yoga83ed-tlmm-dpu-smmu and for pcie4 \(WCN7850\), not for NVMe: docs/yoga-wifi-pci.md, package/yoga-wifi/YogaWifiPci.&\#123;c,h&\#125;, package/yoga-wifi/YogaWifiPcie.inc, tests/yoga-wifi-pci.&\#123;c,py&\#125;. Its network area carries device-level evidence including run \#151 mask 31, MSI 98 and later runs reporting 20 to 25 BSS scan results, so PCIe configuration, BAR, DMA and firmware load are proven on X1E at device level.
- Endpoint coordinates on the baseline board are segment 4, bus 1 device 0 function 0, requester ID 0x100 \(from tools/wcn7850/topology.md on branch codex/yoga-connectivity-lab at 3e645b1ae01dfe1748d686f8cd5c21cee9c6cdd6, which is not in the current remote ref list\). This board's pcie6a endpoint coordinates must be measured.
- pcie6a per-command and per-window limits differ from pcie4: num-lanes 4, MEM32 window 0x70300000 plus 0x3d00000, IO window 0x70200000 plus 0x100000, doorbell SPI 773/774/837-842, global SPI 672, legacy INTA-D on SPI 843/844/845/772.
- The mainline DT marks the separate pcie\_smmu at 0x15400000 as reserved and Gunyah-controlled, and no PCIe node references it. Whether XNU can program it is unverified; the first move is the read-only probe, never a write.
- SID pattern guess \(design inference, unverified\): the baseline IORT values look like \(root port &lt;&lt; 16\) \| requester ID, giving 0x40100 for Wi-Fi on pcie4 with requester 0x100 and 0x60100 for storage on pcie6a. If this board's NVMe also sits on pcie6a at bus 1 device 0 function 0, its storage SID is plausibly 0x60100. This must be confirmed from this board's own IORT root complex ID mapping before use.
- Collection route constraint \(owner confirmed 2026-12-24\): the target machine has no usable Linux and no self-made bootable media, so acpidump on Linux is unavailable. The first replacement, WMI Get-CimInstance Win32\_ACPITable, failed on the machine with HRESULT 0x80041010 \(invalid class\), recorded in docs/NEGATIVE\_RESULTS.md entry 15. Current route: tools/dump\_acpi\_windows.ps1 uses kernel32 EnumSystemFirmwareTables plus GetSystemFirmwareTable with provider 'ACPI' in elevated PowerShell, and tools/iort\_dump.py parses the result offline. Known limit: same-name tables \(several SSDTs\) return only the first. WSL2 is rejected because its /sys/firmware/acpi/tables describes the lightweight VM, not the host firmware. First run returned GetLastError 1 \(ERROR\_INVALID\_FUNCTION\) because the provider four-character code was built little-endian; the provider must be big-endian 0x41435049 while table IDs stay little-endian. Fixed, and the script now prints the elevation state.
- Measured endpoint chain on this board \(2026-12-24, G7\): NVMe controller 2646:501b at device 0 function 0 under root port 17cb:0111 under root complex ACPI PNP0A08 instance 6, which structurally matches mainline linux,pci-domain = 6 for pcie6a. Supporting signal, not an IORT fact. The SID guess \(root port &lt;&lt; 16 \| requester ID\) now also fits this topology, with RID inferred 0x100 assuming bus 1; the bus number and the ID mapping still must come from IORT.
- Firmware-table closure \(2026-12-25, docs/ACPI\_TABLES.md\): IORT decoded from this machine. 8 PCI root complexes \(segments 0..7\); each maps the full RID space \(0xffff\) to the named component with token 0x15400000 \(pcie\_smmu\) with output base segment&lt;&lt;16, so SID=\(segment&lt;&lt;16\)\|RID and the storage SID is 0x60100, identical to the baseline study value. Two legacy SMMU nodes: apps\_smmu 0x15000000 span 0x100000 model 3, and adreno\_smmu 0x3da0000. 14 ITS group nodes, one referencing \_SB.GPU0. The mapping records use a 16-byte vendor encoding, not the spec 20-byte order; semantics rest on consistency across the 8 nodes. MCFG: segment 6 ECAM 0x70000000 bus 0-1, NVMe config space at 0x70100000; segment 4 ECAM 0x7c000000 for Wi-Fi. MADT: GICD 0x17000000 version 4, one GITS 0x17040000, 12 GICC entries, no GICR node. GTDT has no generic watchdog frames. MSDM was exported by the tool but is a credential table: the copy was deleted unread and the tool now skips it.

### Completion criteria {#pcie-completion}

- Reference implementation located and snapshotted under evidence/baseline/branch-pcie/. No code written for this board.

### Current limits {#pcie-limits}

- No PCIe access has been attempted on this board. Hardware: NOT RUN.

### Next action {#pcie-next_action}

- G7 and G8 are closed at firmware-table level \(docs/ACPI\_TABLES.md\). Next: rewrite tools/iort\_dump.py to the verified node-header layout, then a read-only takeover attempt plus the P1 DMA-identity probe in the first device round; that probe closes the bus-1 and identity questions behaviourally.

### Evidence {#pcie-evidence}

- `source`: [pcie6a reg and ranges, clocks, resets, GDSC, phy, msi-map with gic\_its at 0x17040000, doorbell and legacy SPI numbers, status disabled; pcie\_smmu at 0x15400000 marked reserved and unreferenced.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/upstream/hamoa.dtsi)
- `source`: [Firmware owns reset, rails and clocks; ATU region walk \(0x200 stride, bit31 enable, type in low 5 bits, config bus address 0x01000000\); DBI 0x80 bit29 link check; 256-byte config snapshot; BAR in-window check; command register OR 6; iMSI at DBI 0x820/0x824/0x828/0x82c/0x830 with msi &lt;= 0xfffff000.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/baseline/branch-pcie/YogaWifiPcie.inc)
- `source`: [Run \#151 records mask 31 and MSI 98; runs 152-160 record 20 to 25 BSS scan results, so the PCIe chain reached device level for pcie4.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/baseline/branch-pcie/porting.toml)
- `host`: [PCI topology from a read-only Windows round \(2026-12-24\): exactly two root ports, both 17cb:0111; NVMe 2646:501b at dev0 fn0 under root complex instance 6; Wi-Fi 17cb:1107 under the other.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/pci_topology.csv)
  Command: <code>G7 admin PowerShell round 2026-12-24: PnP tree with PCI instance paths</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `host`: [ACPI export round 2026-12-25 via kernel32 GetSystemFirmwareTable: IORT/MCFG/MADT/GTDT/PPTT parsed per docs/ACPI\_TABLES.md; MSDM copy deleted unread.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/provenance.csv)
  Command: <code>documented round procedure (area findings text)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.

## Display {#display}

`host-verified`

Components: `GopFramebuffer`, `GeniI2c`, `ShengBacklight`, `DisplayTimingProbe`.

### Hardware and dependencies {#display-inputs}

- Panel vendor BOE, model 0A92 \(ACPI instance path DISPLAY\\BOE0A92\), physical 30 cm x 19 cm.

### Configuration {#display-configuration}

- Hard gate: panel lights up with brightness control. GOP is the accepted fallback with no acceleration.

### Procedure {#display-procedure}

- Record the GopFramebuffer first frame, CTL\_FLUSH frame rate, and the brightness control path \(DSE or ADM\).

### Development findings {#display-findings}

- 2560x1600 @ 120 Hz is a prior record, not verified this round; full EDID was not read \(administrator required\).
- Mainline reference file uses &amp;mdss\_dp3 with a generic edp-panel and pwm-backlight on &amp;pm8550\_pwm channel 3 with a 500000 ns period; enable-gpios pmc8380\_3\_gpios 4, backlight supply VBL9 at 3.6 V, panel supply vreg\_edp\_3p3. The T14s uses &amp;pmk8550\_pwm channel 0, so this is one of the acer-specific differences.
- Catalog path \(F5\): the brightness capability is served by GeniI2c plus ShengBacklight with DisplayTimingProbe. The mainline reference file describes a PWM backlight instead of an I2C \(DSE or ADM\) path, so which control path this panel uses is open and needs a device observation before selecting components.

### Completion criteria {#display-completion}

- Panel identity and physical size confirmed on the Windows side.

### Current limits {#display-limits}

- No frame, no brightness control, no 120 Hz cadence observed. Hardware: NOT RUN.

### Next action {#display-next_action}

- Read the EDID as administrator, then confirm the DPU path and the PWM controller and channel on device.

### Evidence {#display-evidence}

- `host`: [WMI WmiMonitorID and WmiMonitorBasicDisplayParams readings, single round.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/docs/HARDWARE_FACTS.md)
  Command: <code>admin PowerShell: Get-CimInstance -Namespace root/wmi WmiMonitorID and WmiMonitorBasicDisplayParams</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [Display link and backlight reference values; source review only.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/upstream/x1e78100-acer-sfa14-11.dts)

## Input {#input}

`host-verified`

Components: `ShengHidInput`, `GeniI2c`.

### Hardware and dependencies {#input-inputs}

- ACPI nodes QTEC0001 \(keyboard\) and QTEC0002 \(touchpad\), both \_UID 3; QCOM0C10 bus devices with \_UID 1, 2, 4, 5, 6, 8, 9; registry Device Parameters CommandRegister = 34.

### Configuration {#input-configuration}

- Hard gate: I2C-HID input. Stage 4 in the baseline plan; no I2C or HID nodes exist in the baseline device tree.

### Procedure {#input-procedure}

- Enumerate the I2C bus and 7-bit addresses on device, then read the HID descriptor address and length.

### Development findings {#input-findings}

- Windows cannot resolve the parent bus \(Win32\_PnPEntity.Parent empty, pnputil /enum-devicetree no output\). The prior 'both on i2c-1' claim remains source-review level.
- The baseline device tree has no I2C or HID nodes at HEAD, so the 'baseline value' column of the earlier diff table is void; no keyboard@5 exists in any read source.
- Mainline reference file: &amp;i2c0 \(QUPV3 Wrap0 SE0 at 0xb80000, qcom,geni-i2c, GIC\_SPI 373\), touchpad@2c with hid-descr-addr 0x20 and interrupt on tlmm 3, keyboard@3a with hid-descr-addr 0x01 and interrupt on tlmm 67. The block is copied from the T14s DTSI, which lists several candidate models in the same block, so these addresses are the author's choices.
- The Windows bus enumeration has no \_UID 0 bus device while the mainline file places both HID devices on i2c0. Earlier this mapping was unconfirmed; closed 2026-12-25 by the DSDT below: \_UID = global QUP SE index + 1 = mainline i2c label + 1, so I2C1 \(UID 1\) is mainline i2c0, which carries both HID devices.
- Catalog path \(F5\): the input capability is served by ShengHidInput with GeniI2c for the QUP I2C controller. The baseline records external USB HID working through prelinked AppleUSBXHCI and IOUSBHostHIDDevice once QcomDwc3 is active, with I2C-HID deferred to Stage 4, so an external keyboard is a usable interim input while this gate is open.
- DSDT closure \(2026-12-25, firmware-table parse\): evidence/acpi/DSDT.bin direct fetch. Both HID devices emit as TCPD \(QTEC0002 + \_CID PNP0C50 HID-over-I2C\) at I2C1 addr 0x2C and ECKB \(QTEC0001 + PNP0C50\) at I2C1 addr 0x3A, 400 kHz, each GpioInt Edge/ActiveLow/ExclusiveAndWake/PullUp to GIO0 \(TLMM 0xf100000\). Seven QCOM0C10 controllers carry \_STR naming the QUP SE \(QUP\_0\_SE\_0..7, QUP\_1\_SE\_0\) and MMIO 0xb80000+SE\*0x4000; GSIV=SPI+32 matches mainline x1e80100.dtsi v6.17 for all seven plus the two unpublished SE2/SE6 \(missing UID 3/7\). Full table in board/i2c-map.md.
- Remaining input sub-item: the GpioInt pin encoding \(0x0380 for the touchpad, 0x0180 for the keyboard\) does not reduce to a plain TLMM number \(tlmm 3 would be 0x300\); the group encoding used by the QCOM ACPI GPIO controller is undetermined. The DTS interrupt pins \(tlmm 3 / 67\) are community values, not this board's measurement. Both await first-device-round behaviour closure.

### Completion criteria {#input-completion}

- ACPI nodes and registry parameters recorded on the Windows side; bus assignment closed by DSDT \(firmware-table level\).

### Current limits {#input-limits}

- Bus assignment is now firmware-table level \(DSDT\), not on-device. GpioInt pin encoding and the DTS interrupt-pin attribution remain unresolved; descriptor addresses are reference values. Hardware: NOT RUN.

### Next action {#input-next_action}

- Bus, address, \_CID and 400 kHz are closed at firmware-table level \(DSDT\). Next: on the first device round, enumerate the I2C-HID devices under XNU GeniI2c, read the HID descriptor addresses, and resolve the GpioInt pin encoding behaviourally; update board/i2c-map.md and the DTS.

### Evidence {#input-evidence}

- `host`: [Two HID nodes, seven bus \_UID entries, common Device Parameters, empty Parent field.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/i2c_hid.csv)
  Command: <code>admin PowerShell round 2026-12-24: Get-PnpDevice + registry Device Parameters export</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `host`: [DSDT direct fetch 2026-12-25 closes F4: I2C controllers with \_STR/MMIO/GSIV; TCPD 0x2C and ECKB 0x3A both on I2C1 = mainline i2c0; \_UID = SE+1. Decode board/i2c-map.md and docs/ACPI\_TABLES.md section 6.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/acpi/DSDT.bin)
  Command: <code>powershell -File tools/dump_acpi_windows.ps1 (admin, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [i2c0..i2c23 labels with GIC\_SPI numbers; GSIV=SPI+32 aligns every published and unpublished SE with the DSDT. Snapshot evidence/upstream/x1e80100-v6.17.dtsi.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/upstream/x1e80100-v6.17.dtsi)
- `source`: [I2C-HID block identical to the T14s DTSI; 1405 of 1566 non-empty lines overlap \(89.7%\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/upstream/x1e78100-acer-sfa14-11.dts)

## Network {#network}

`host-verified`

### Hardware and dependencies {#network-inputs}

- Qualcomm FastConnect 7800 Wi-Fi 7 HBS \(WCN7850\) with Dual Bluetooth over UART; WLAN firmware blobs in two driver packages \(hmt and hsp\).

### Configuration {#network-configuration}

- Hard gate: network works. Baseline components are Ath12kWifi and QcaBluetooth with device ID 17cb:1107.

### Procedure {#network-procedure}

- Confirm the PCI device ID, the loaded firmware file name, the PCIe interrupt and the power domain on device.

### Development findings {#network-findings}

- Mainline reference file puts the module on &amp;pcie4\_port0 as wifi@0 with compatible pci17cb,1107, matching the baseline README device ID.
- Reference GPIO and supplies: reset GPIO 146, wake GPIO 148, wlan-enable GPIO 117, bt-enable GPIO 116, wcn7850-pmu supplies vreg\_wcn\_0p95 / vreg\_wcn\_1p9 / vreg\_wcn\_3p3.
- Bluetooth uses a UART transport on the Windows side; the XNU-side path is not defined yet.
- Shared prerequisite: the PCIe area of this record covers the host layer. The baseline proves that layer on pcie4 for this SoC family, on branch feat/yoga83ed-tlmm-dpu-smmu at 30d22317dbf32214f923440cdd8494c687544c38, with device-level MSI delivery \(run \#151, mask 31, MSI 98\) and 20 to 25 BSS scan results in later runs.
- The official capability table lists MHI in the Wi-Fi row, and pcie6a and pcie4 both expose an mhi register window, so the WCN7850 needs a PCIe MHI interface in addition to its MMIO BAR. This is heavier than the NVMe queue model and is the reason storage is attempted first.
- Firmware WLAN stack observed 2026-12-25 \(G1 round 4, UEFI Shell\): QCA UEFI WLAN Controller \(handle 0x162\) with device paths PcieRoot\(0x4\)/Pci\(0x0,0x0\)/Pci\(0x0,0x0\)/MAC\(00-D6-CB-XX-XX-XX\)/Wi-Fi\(\)/IPv4\(\)/IPv6\(\) and VenHw\(9FB1A1F3-...\) — the stock UEFI carries a Wi-Fi SNP stack, interlocking with MCFG seg4 and Wi-Fi SID 0x40100. Not used by the current route; kept as a debugging-time candidate \(theoretical prerequisite for shell tftp/http\). MAC redacted.

### Completion criteria {#network-completion}

- Module presence confirmed on the Windows side.

### Current limits {#network-limits}

- No association, no firmware load observed. Hardware: NOT RUN.

### Next action {#network-next_action}

- lspci -nn plus dmesg grep wifi on a bootable environment; record the actual firmware file name.

### Evidence {#network-evidence}

- `host`: [FastConnect 7800 adapter and Bluetooth UART transport driver present, single round.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/devices.csv)
  Command: <code>admin PowerShell round 2026-12-23: Get-PnpDevice + pnputil /enum-drivers</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [pci17cb,1107 on &amp;pcie4\_port0 with supplies and GPIO; source review only.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/upstream/x1e78100-acer-sfa14-11.dts)
- `host`: [G1 round 4 2026-12-25: QCA UEFI WLAN Controller handle 0x162; firmware Wi-Fi SNP paths under PcieRoot\(0x4\) with MAC\(00-D6-CB-XX-XX-XX redacted\)/Wi-Fi\(\)/IPv4/IPv6. Original carries the full MAC; digest evidence/g1/01\_run4\_findings.txt.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/g1/run4/02_devices.txt)
  Command: <code>UEFI Shell: devices (startup.nsh v4, run4, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.

## GPU {#gpu}

`host-verified`

Components: `Adreno740`, `AdrenoMetal`.

### Hardware and dependencies {#gpu-inputs}

- Adreno X1-85 reported by Windows; chip-id 0x43050c01 is the only GPU value confirmed on this device.

### Configuration {#gpu-configuration}

- Soft goal: GPU acceleration. If it cannot be brought up, accept a GOP desktop without acceleration.

### Procedure {#gpu-procedure}

- Read native-metal/README.md, native-metal/TODO\_TRACKER.md, native-metal/MACOS\_METAL\_BUNDLE\_CONTRACT.md and HYBRID\_PAGE\_TABLE\_AND\_SMMU before changing anything, then check the PM4 path on device.

### Development findings {#gpu-findings}

- The four GPU base addresses and sizes in board.toml match mainline hamoa.dtsi nodes \(gpu@3d00000, gmu@3d6a000, adreno\_smmu@3da0000, gpucc@3d90000\), gpu-spi 300 matches GIC\_SPI 300, and the three stream IDs 0/1/5 match the iommus entries. This is external source consistency, not a device pass on this board.
- hfi-spi 304 and gmu-spi 305 have no comparable values in mainline hamoa.dtsi, which gives only interrupt-names hfi and gmu.
- soc\_source sm8750 covers the reused shared resources only. That feed describes SM8750 \(Adreno 830, Gen8 GMU\) with chip-id 0x44050001 and an 8-core 2-cluster topology, while this board is A7xx with 12 cores in 3 clusters.
- The 19.2 MHz timer in the mainline bindings and baseline README conflicts with timebase-hz=24000000 in the baseline board.toml. The time base for this board is undecided.
- Page table contract \(F3\): NativeMetal documents two modes, 16 KiB CPU + 4 KiB GPU hybrid \(default on sheng\) and a 4 KiB CPU + 4 KiB GPU option. This board builds 4 KiB, so the option mode applies and no 16 KiB expansion is involved.
- Scope gap \(F3\): the NativeMetal driver page lists the target GPU as Adreno 740 \(chip\_id 0x43050a01, SM8550\), while the repository README says Adreno 740/750. This board is Adreno X1-85 \(0x43050c01\); the baseline records the A7xx target as Adreno740 and embeds gen70500 GMU and SQE firmware bytes. Chip-specific values recorded in the LLM-Docs hardware contract \(GMEM 3 MiB at 0x1000000, ubwc\_version 4, highest\_bank\_bit 16, ubwc\_swizzle 6, macrotile\_mode 1, linear alignment 256 B BGRA8 and 512 B RGBA16F, DPU 9.0\) are SM8550 measurements and must be re-derived for X1-85 before they can be used here.

### Completion criteria {#gpu-completion}

- Board values traced against mainline; no code written.

### Current limits {#gpu-limits}

- No SMMU, GMU or PM4 activity observed on this board. Hardware: NOT RUN.

### Next action {#gpu-next_action}

- Confirm the two SPI numbers and the hybrid page-table contract \(16 KiB CPU pages with 4 KiB SMMU pages\) against NativeMetal before any device attempt.

### Evidence {#gpu-evidence}

- `source`: [GPU, GMU, GPUCC and SMMU nodes and SPI 300; stream IDs 0, 1, 5 confirmed by iommus.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/upstream/hamoa.dtsi)
- `host`: [Adreno X1-85 present, single round.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/devices.csv)
  Command: <code>admin PowerShell round 2026-12-23: Get-PnpDevice + pnputil /enum-drivers</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.

## Power {#power}

`planned`

### Hardware and dependencies {#power-inputs}

- PMIC Apps, PMIC, GLink and Battery Miniclass devices on the Windows side.

### Configuration {#power-configuration}

- Soft goal: sleep. Baseline keeps sleep-disabled = 1 with no core sleep registration.

### Procedure {#power-procedure}

- Check whether this board can register core sleep on device.

### Development findings {#power-findings}

- Mainline reference file: lid switch on gpio92 with wakeup-source; charge limit through nvmem cells charge\_limit\_en, charge\_limit\_end, charge\_limit\_delta. Source review only.
- kern.maxvnodes in the baseline is computed from the Yoga owned window \(6 GiB / 64 KiB + 1024 = 99328\); this board's owned window is unknown, so the value cannot be copied.

### Completion criteria {#power-completion}

- Windows-side presence recorded.

### Current limits {#power-limits}

- Core sleep registration unknown. Hardware: NOT RUN.

### Next action {#power-next_action}

- Determine the owned memory window on device before setting any vnode or memory limits.

### Evidence {#power-evidence}

- `source`: [sleep-disabled = 1 and the maxvnodes derivation basis.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/board.toml)
- `source`: [Lid switch GPIO and charge-limit nvmem cells; source review only.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/upstream/x1e78100-acer-sfa14-11.dts)

## CPU and interrupts {#cpu}

`host-verified`

Components: `ArmCpu`.

### Hardware and dependencies {#cpu-inputs}

- PPTT/MADT/IORT ACPI tables exported from this board \(2026-12-25\)
- baseline device series hamoa-oryon-smp \(same SoC X1E-78-100\)

### Configuration {#cpu-configuration}

- device:patches/xnu/hamoa-series reuses sheng-platform-power + hamoa-oryon-smp \(MAX\_CPUS 12, 3 clusters per baseline source review\); ArmCpu sized to 12 slots per hamoa-12-cpu patch recorded in the configuration area.

### Procedure {#cpu-procedure}

- First kernel build replays hamoa-series on xnu-12377; XNU brings cores online cluster-aware; cntfrq\_el0 print on device pins the time base \(round-35+ of S2bStage\).

### Development findings {#cpu-findings}

- 12 Oryon cores in 3 clusters at firmware-table level \(PPTT, 2026-12-25\) - matches baseline SoC exactly, so the earlier 'sm8750 feed is 8c/2cc' concern does not apply to this board.
- GICv3 with ITS described by MADT/IORT \(firmware-table level\).
- Time base: GTDT CntFreqBase = 0xFFFFFFFF means the firmware specifies nothing; CNTFRQ\_EL0 reset value is authoritative. Baseline runs the same SoC at 24 MHz via boot-arg; keep 24000000 in kernel\_args until the on-device cntfrq print contradicts it.
- FEAT\_PAuth \(arm64e kernel mode\) available on X1E-78-100 per baseline device records \(source level\).

### Completion criteria {#cpu-completion}

- 12 cores online with cluster topology in XNU on this board \(R2/R3\).

### Current limits {#cpu-limits}

- No XNU run yet; SMP evidence is baseline-level \(same SoC\) plus this board's firmware tables.

### Next action {#cpu-next_action}

- On-device cntfrq\_el0 readout via S2bStage round-35+ \(device level\); first kernel SMP bring-up on the R2 board round.

### Evidence {#cpu-evidence}

- `host`: [PPTT parsed: 12 cores in 3 clusters \(docs/ACPI\_TABLES.md\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/acpi/PPTT.bin)
  Command: <code>powershell -File tools/dump_acpi_windows.ps1 (admin, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [MAX\_CPUS 12 / MAX\_CPU\_CLUSTERS 3 / HAS\_CLUSTER 1; same SoC as this board.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/patches/xnu/hamoa-oryon-smp.patch)

## Memory and DMA {#memory}

`host-verified`

Components: `RamBlock`.

### Hardware and dependencies {#memory-inputs}

- G1 UEFI Shell memmap/devtree export \(run4, 2026-12-25\)
- RamBlock component review \(847e7207\)
- S2b staging rounds \(R1-A/R1-B, 2026-12-27\)

### Configuration {#memory-configuration}

- Staging buffers allocated as EfiRuntimeServicesData \(survive ExitBootServices\); ADT /chosen/memory-map slots are 16-byte \(phys,len\) pairs placed at pack time and patched in place at boot \(adt\_slots.py + s2b\_proto/adt.c, offset-pinned against each other\).

### Procedure {#memory-procedure}

- Loader prints runtime blob phys/pages; kernel side will map via device tree memory-map property and re-hash \(D4 acceptance inside one boot\).

### Development findings {#memory-findings}

- UEFI memmap \(single round, run4 2026-12-25\): a 30 GiB contiguous free block and only \~445 MiB free below 4 GiB - allocation strategy for staging must not assume low memory.
- R1 rounds put the runtime blob at phys 0x2100000 \(33 MiB mark, 7217 pages\) and the channel-B window at 0xc2d3c000 - both below 4 GiB in practice; IoAlign=0x8 measured on the whole-disk handle.
- owned\_memory\_size kept at the baseline 6 GiB placeholder in board.toml: porting rule is to confirm the owned window on device before tuning vnode/memory limits.

### Completion criteria {#memory-completion}

- Kernel maps the RamBlock windows and re-hashes equal seed\_identity within one boot \(R2\).

### Current limits {#memory-limits}

- Kernel-side mapping not started \(build-s2b-staging.py wired as skeleton\).

### Next action {#memory-next_action}

- Wire build-s2b-staging.py \(O1 service matching, O2 liveness gate, O3 window-return exclusion, O4 read-only\); R2 board round compares seeds in-boot.

### Evidence {#memory-evidence}

- `host`: [30 GiB contiguous block recorded; \~445 MiB below 4 GiB.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/g1/run4/11_memmap.txt)
  Command: <code>UEFI Shell: memmap + devtree (startup.nsh v4, run4, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `device`: [EfiRuntimeServicesData staging proven on board; phys/pages printed and cross-checked.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/s2b/R1A_CROSSCHECK.md)
  Command: <code>docs/S2B_RUNBOOK.md R1-A/R1-B (round-33/34, 2026-12-27)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `host`: [ADT walker parity \(C vs python, 16B-only in-place patch\) + pack/validate/seed suites ALL PASS.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/s2b_proto/test/run.sh)
  Command: <code>bash s2b_proto/test/run.sh</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.

## Audio {#audio}

`planned`

### Hardware and dependencies {#audio-inputs}

- Windows-side device presence round 2026-12-23 \(evidence/devices.csv\)

### Configuration {#audio-configuration}

- Nothing configured yet; audio is a soft target.

### Procedure {#audio-procedure}

- Later round: enumerate LPASS/Q6 buses and pin the control path \(Slimbus vs SoundWire unresolved, item C3/M10\).

### Development findings {#audio-findings}

- LPASS pinctrl clock and control bus unknown; no firmware-table-level audio node parsed yet.

### Completion criteria {#audio-completion}

- Audio output device visible and working in XNU \(soft target\).

### Current limits {#audio-limits}

- Not started.

### Next action {#audio-next_action}

- Add audio enumeration to a later device round checklist \(docs/TODO\_EVIDENCE.md C3/M10\).

### Evidence {#audio-evidence}

- `source`: [Audio block lists only Windows-side driver presence.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/docs/HARDWARE_FACTS.md)

## Image assembly {#packaging}

`host-verified`

Components: `XnuPrelink`, `DarwinBoot`.

### Hardware and dependencies {#packaging-inputs}

- os profile macos-27.3-26C5035r \(IPSW embedded; HEAD 200, 27,206,093,542 bytes\)
- baseline pack chain \(pack-stage1-esp.py semantics\)

### Configuration {#packaging-configuration}

- ADT slot pre-placement + pairing assertions live in tools/s2b\_pack/adt\_slots.py \(fdt2adt/place/check/fill\); defconfig force\_load names aligned to this board's stubs archive; boot-args sealed by the kit package step \(seal-source-crypto-kernel\).

### Procedure {#packaging-procedure}

- Future: kit package run assembles ESP image; S2B manifest generated per round via tools/gen-s2b-manifest.py; slot check runs pack-time, patch runs boot-time.

### Development findings {#packaging-findings}

- Kernelcache comes from the profile IPSW with prelink sha256 pin \(d1003b51...\); XnuPrelink is the tooling component.
- ADT is never resized by DarwinBoot: slots must exist pack-time with exact 16B payloads \(source review, contract pinned round 18\).
- Reproducibility note from edk2 module builds: fixed SOURCE\_DATE\_EPOCH still yields differing PE debug-directory entropy; archive as-built hashes per build.

### Completion criteria {#packaging-completion}

- A bootable ESP image for this board built by the kit package step end-to-end.

### Current limits {#packaging-limits}

- No kit package run on this board yet; pack-stage1-esp equivalent not forked into tools/ yet.

### Next action {#packaging-next_action}

- After first kernel build: wire the board pack \(DTB from board/dts + placed slots + manifest generator\) and run the kit package step once on the chosen host.

### Evidence {#packaging-evidence}

- `host`: [Slot place/check/fill round-trip green; negative assertions \(missing/mis-placed slots\) rejected.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/tools/s2b_pack/adt_slots.py)
  Command: <code>python3 tools/s2b_pack/adt_slots.py selftest &amp;&amp; python3 tools/s2b_pack/adt_slots.py check (2026-12-25/26)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [IPSW URL + fetch list + prelink pin read during the R2 assessment \(docs/R2\_XNU\_BUILD.md\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/docs/R2_XNU_BUILD.md)

## Diagnostics {#diagnostics}

`host-verified`

Components: `GopFramebuffer`.

### Hardware and dependencies {#diagnostics-inputs}

- SPCR/DBG2 console descriptions in ACPI \(first device \\\_SB.UARD, 7 debug devices total\)
- UEFI GOP text console \(working display path on this board\)

### Configuration {#diagnostics-configuration}

- Device rounds run via F12 boot-menu on USB ESP \(G1 shell + relay startup.nsh v6 as fallback\); console output is photographed when the screen is the only evidence channel.

### Procedure {#diagnostics-procedure}

- Each round: runbook ladder, photo of key lines, transfer artifacts back to the Mac, hash+parse record under evidence/, negative results logged with target/method/observation/boundary/retest.

### Development findings {#diagnostics-findings}

- Console forensics lesson \(rounds 25-37\): a firmware 'boot failed' dialog can be the application's own error return, and it redraws the screen - breadcrumbs invisible. Shell-relay launch preserves the scene; direct boot works once the app returns cleanly.
- IoAlign/CNTFRQ facts printed by the loader itself \(whole-disk media line; cntfrq planned round-35\) beat OCR from photos: one lesson recorded - a behavior change is not a confirmed hypothesis \(the 0xFFF guess was wrong; measured 0x8\).
- Photo-chain evidence archived with sha256 per round \(evidence/raw/S2B\_\*.jpg\); transfer artifacts \(staged\*.dbr, handoff.bin\) never enter the repo, only hashes and probe output.

### Completion criteria {#diagnostics-completion}

- A repeatable one-boot diagnostic ladder with in-boot two-side hash closure.

### Current limits {#diagnostics-limits}

- Serial console \(QUP SE / DBG2 path\) never tested under our control; GOP text is the current console.

### Next action {#diagnostics-next_action}

- Round-35: add cntfrq\_el0 print to S2bStage and confirm time base; consider serial/DBG2 console experiments at first XNU round.

### Evidence {#diagnostics-evidence}

- `device`: [Full success ladder photographed and hashed; seeds read back and matched host computation.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/evidence/raw/S2B_R1A_success_2026-12-27.jpg)
  Command: <code>docs/S2B_RUNBOOK.md (rounds 25-37 photo chain)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [17 negative-result entries in target/method/observation/boundary/retest format, incl. shell-dialect and tooling traps.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/docs/NEGATIVE_RESULTS.md)
- `host`: [photo -&gt; transfer -&gt; hash -&gt; independent parse pipeline exercised every round; seeds matched cross-side.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/dbf162cda425532a08ad872e1894bbb65bf7d7bb/docs/S2B_RUNBOOK.md)
  Command: <code>shasum -a 256 evidence/raw/S2B_*.jpg &amp;&amp; probe validate/identity/handoff on returned artifacts (2026-12-26/27 rounds)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.

</div>
