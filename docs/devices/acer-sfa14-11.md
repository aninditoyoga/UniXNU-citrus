# Acer Swift Go Pro AI SFA14-11 \(Snapdragon X Elite X1E-78-100, Adreno X1-85\): native EL1 4 KiB macOS 27.3 bring-up via stock ARM64 UEFI

[Megumi-Kato-Luo/UniXNU-acer-sfa14-11](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11)

<div v-pre>

Acer Swift Go Pro AI SFA14-11-QWU1 \(X1E-78-100, Adreno X1-85 0x43050c01\): macOS 27.3 native EL1 4 KiB bring-up via stock ARM64 UEFI. Facts from a single Windows-side round \(2026-12-23\) plus Mac-side source review \(2026-12-24\). No XNU on-device run.

Source record: [porting.toml](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/porting.toml), `d17f326a934db5907aa2ccbb3fb8645e6b093be2`.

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
| [Image assembly](#packaging) | `device-verified` |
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
- Patch series check \(F2 closed\): device:patches/xnu/hamoa-series applies sheng-platform-power.patch then the SMP patch, which adds HAS\_CLUSTER 1 and NO\_CPU\_OVRD 1 and maps MPIDR\_CPU\_ID from Aff1 and MPIDR\_CLUSTER\_ID from Aff2. This matches the baseline DTS topology of 3 clusters of 4, so the earlier '8 cores in 2 clusters' concern about the reused sm8750 feed does not apply to this board. Rebased 2026-12-27: the baseline hamoa-oryon-smp.patch collided with the kit arch series \(arm64-aff2-mpidr-and-16cpus.patch already sets MAX\_CPUS 16 and an AFF2-aware ml\_get\_cpu\_number\), so this board carries acer-oryon-smp.patch instead - three hunks: MAX\_CPU\_CLUSTERS 2 to 3, HAS\_CLUSTER/NO\_CPU\_OVRD in BCM2837.h, MPIDR\_CPU\_ID/MPIDR\_CLUSTER\_ID macros to Aff1/Aff2. Lesson: patches reused across repos must be reconciled against the current kit HEAD, not the kit HEAD at capture time.
- patches/armcpu/hamoa-12-cpu.patch sizes the pinned ArmCpu driver to 12 slots \(replacing ARMCPU\_SMP\_SLOTS 8\) and keeps the full MPIDR affinity mask 0xff00ffffff for the GIC SGI1R target write.
- Time base \(F1\): the DTS value 19200000 and the default in tools/pack-stage1-esp.py are the same setting. The baseline added timebase-hz=24000000 with timebase-user=1 as a measured performance choice on its own board \(device evidence run 49096094217, revision 320457474ec3e05fa4b016c1a49d9119ea3407e0: launchd to WindowServer 143 s to 24.0 s\). These are two different paths, not one contradiction. This board keeps 19.2 MHz as the hardware value and reproduces the 24 MHz override only as a controlled A/B test.
- R2 XNU build path assessed 2026-12-26 \(host-validation level; docs/R2\_XNU\_BUILD.md\): main checkout UniXNU/UniXNU @ ef97191f9624513d043f72de91f778d8e3f4f3d3 carries the macos-27.3-26C5035r OS profile \(arm64e, target=macosx, ios\_version 27.0, optional 4 KiB page mode\). XNU source = apple-oss-distributions/xnu tag xnu-12377.121.6 \(commit ac9718fb1af618d5ce8678d0dc6e8a58f252216f\); Darwin 26 source unpublished, the patch series bridges macOS syscalls/KPIs \(Apple's own kernel for this build is xnu-13432.60.57; other boards boot 26C5035r on this exact profile per main-repo device records\). kernelcache comes from the profile-embedded macOS 27.3 IPSW URL \(HEAD 200, 27,206,093,542 bytes\) with prelink sha256 pin. Kit ran for real against the pinned baseline snapshot: defconfig + status resolved 16 components and the four patch-series layers; scripts/porting-record.py check passed 14 areas. Embedded components compile via anchor-based archive scripts \(build-yoga-usb-storage.py pattern\) - our channel-B adapter lands the same way via a board build-s2b-staging.py. Host decision open: A local Xcode 26.x \(only gap on this machine, ≈40 GB\) / B GitHub macOS runner \(Xcode 26.6 preinstalled but build-check only - artifact step is ours\) / C Linux toolchain \(no Xcode; no container on this machine\).
- Build host decided 2026-12-27 \(Plan A, local\): Xcode 26.5 \(Build 17F42\) with iPhoneOS26.5 SDK at /Applications/Xcode.app; python 3.13.12; unifdef present. Homebrew 6.0.22 remains broken for this Intel host \(manifest\_sha256 bottle API bug; Homebrew dropped macOS Intel support\), so cmake 3.31.6 \(universal\) and ninja 1.12.1 were installed as official upstream binaries under WorkBuddy/tools-bin and put on PATH for kit runs \(neg entry 17 extended\). dtc/mtools deferred until the step that actually needs them; --clang-bin exists if the kernel step demands an upstream LLVM/lld.
- Build-chain decisions 2026-12-27 \(round 46, host\): the whole OWNER\_\* family is set n for the first board kernel smoke - closure rules make it all-or-nothing \(ROOT\_AUDIT pulls a verified-root probe that needs the full 27 GiB IPSW image verified; ROOT\_TRUST pulls AUDIT; CACHE\_MOUNT pulls CACHE\_STARTUP pulls BOOT\_MANIFEST pulls DATA\_MOUNT\) and R2 has no real APFS owner volume to audit. CONFIG\_XNU\_OWNER\_DATA\_VOLUME\_UUID stays as the board contract value \(pack-side and kernel-side must match; independent of the owner switches\). Revival route is an open decision: provide a source-storage provider or run the full verified probe. A stale baseline leftover CONFIG\_XNU\_UNION\_SYSTEMOS=y in our own defconfig was also removed \(lesson: check your own config history before chasing a closure error\).
- Prelinked-crypto archive chain wired: board archives now include build-corecrypto-14.py, build-corecrypto-14.py --namespace and build-libpthread-kernel.py \(required by CRYPTO\_BOOTSTRAP=prelinked per build-xnu-4k-baseline.sh semantics\). Corecrypto noasm pass compiled 529 sources with 0 failures on the first real run.
- kit bootstrap/link.filelist deadlock \(root-caused 2026-12-27\): the XNU\_BOOTSTRAP=1 completion gate only checks osfmk/DEVELOPMENT/startup.o.json plus Kernel.framework headers. The one bootstrap run that reached make died in the syscall generator \(environment issue, see docs/NEGATIVE\_RESULTS.md entry 16\), yet later runs saw the leftover records+headers and skipped bootstrap, so link.filelist \(needed by scripts/xnu\_symbols.py kernel\_names for the namespaced corecrypto archive\) was never written. Fix: delete the startup.o.json trigger record to force an incremental bootstrap re-run - and delete the .o too: make considers a fresh startup.o up to date and would not regenerate the record.
- kit prelinked-crypto define asymmetry \(found at the first real kernel link 2026-12-27, matches the kit's own vermeer-qusno1 device record\): the arch patch native-security-init.patch guards OSKext.cpp calls of source\_corecrypto14\_original/\_start\_once with XNU\_SOURCE\_CORECRYPTO14 \(defined globally for all objects, build-xnu-4k-baseline.sh:626\) while prng\_random.o - the only in-tree definition site - is compiled with -U of that define in prelinked mode \(:193-196\), so no linked object defines them and the link breaks. The vermeer board avoided it by choosing source mode; this board must stay prelinked \(NativeAES closure precondition :201\), so the board stubs archive provides the glue: original\(\) returns NULL, the OSKext comparison never matches, and the original corecrypto component initializes through the real startfunc - exactly what prelinked mode documents. If device rounds later show early crypto/prng anomalies, the recorded A/B fallback is source mode plus a board source-storage provider.
- Display flag default from the baseline defconfig bit: NATIVE\_LEGACY\_DISPLAY=1 forces build/native-legacy-display/libNativeLegacyDisplay.late.a \(build-xnu-4k-baseline.sh:703-717\) whose provider is a baseline-board-specific display archive script \(fork task R2b: the screen stays the only evidence channel on this board, so kernel-side console output must be restored before the first kernel board round\). For the first link smoke the flag is n and the legacy display probe references compile out.

### Completion criteria {#configuration-completion}

- Device repo stood up at the workspace root \(board.toml/feeds.toml/configs/dts/patches/tools all at repo root; Format 2\). Kit defconfig + status resolve cleanly for this board \(2026-12-27\): 186 patches across four series layers, all refs pinned \(xnu ac9718fb1af6, edk2 cfb93724a06f, sm8750 feaa135df476\). F1/F2 resolved at source-review level; time base re-opened then narrowed by GTDT CntFreqBase=0xFFFFFFFF \(unspecified; CNTFRQ\_EL0 is the source of truth\).

### Current limits {#configuration-limits}

- Kernel build CLOSED at host level: native-only 5b470c3a... AND full prelink 29fae512... \(sectcreate resolution, evidence/build/kernel-macho-2026-12-27.md addendum\). Device rounds v2/v3 panicked at one decoded site: PE\_init\_iokit -&gt; OSMetaClass::postModLoad+0x350, ESR 0x96000006 \(level-2 permission fault\), far = the kit fallback bindings' pinned IOAESAccelerator::gMetaClass + 0x10 - a foreign-layout absolute address dangling in our source-merged fileset \(frame VALID; 'corrupt frame' was an OCR artifact, negative result archived\). The binding fix is DEVICE-PROVEN: v4 \(86af8ff0...\) passed the meta-list walk and reached 59.85 s - zone init complete, 'VM bootstrap done' 0/382/12, scheduler quantum/cluster lines, i.e. merged-fileset class registration and root-kext bootstrap progressed into the start\(\) phase. v4's NEW panic \(ESR 0x96000005, far 0, pc IODTGetICellCounts+0x34 ldr x16,\[x0\] with x0=0\) was root-caused to our DTS giving the intc controller node a Linux-style interrupts property \(ADDENDUM 3\) - fixed board-side. v5 \(2026-12-28, device\) PROVED that fix: PE\_init\_iokit fully passed and bsd\_init was REACHED \(label 04 MAC policy init; ADDENDUM 4\) - third site: image4r panic 'non-sensical crypto hash method:' due to the missing ADT /chosen property, fixed board-side \(crypto-hash-method=sha2-384\), bundle v6 packed \(same kernel\). v6 \(2026-12-28, device\) PROVED that fix too: crossed 04, first reach of label 09 BSD entry \(ADDENDUM 5\) - fourth site: NativeAES::MetaClass::alloc bl into a swallowed linker veneer inside \_\_LINKEDIT \(esr 0x8600000f\), fixed board-side \(binder jump thunks\), bundle v7 relinked \(kernel 36e7c6a7...\). v7 plain round \(2026-12-28, device, ADDENDUM 6\): FOURTH fix device-proven - NO panic; boot runs deep into bsd and ends in the expected mountroot wait storm \(runtime IOStorageFamily bootstrap collides with classes already embedded in kext \_\_kernel\_\_, cascade kills apfs/IOUSBHost/IOUSBMassStorage loading, root match 'Waiting on &lt;dict IOMedia/Apple\_HFS&gt;' - \[plain\] without PackedRAMDisk = expected terminal state\). bsd\_init completion past the root wait and launchd remain unevidenced until the seed round.

### Next action {#configuration-next_action}

- Configuration CLOSED. Crash diagnosis CLOSED six times - all fixes device-proven by v11. A2/D4 CLOSED \(v8\). Storage cascade CLOSED \(v9\). R2 STORAGE/MEDIA MILESTONE \(v11\) AND ROOT-PATH END-TO-END PROOF \(v12, rd=disk0: root resolved through our stack, mount rejected by FAT32 content errno 22/2/19, init-failure terminal as designed; owner option A closed\). R2 kernel-on-board objectives are COMPLETE. Next candidates \(owner decision\): AES binder same-family vtable-slot item, R2b display fork, S2a USB \(QcomDwc3\), then S2c real-root era; upstream reports stay R3.

### Evidence {#configuration-evidence}

- `source`: [Full file read \(1154 bytes\); 24 symbols, board-specific values identified.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/baseline/yoga_slim7x_macos_defconfig)
- `source`: [Format 2 sections and adt blocks read \(4405 bytes\); field semantics matched to board/board.toml.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/board.toml)
- `source`: [Current device series: arch:../../../patches/xnu/sheng-platform-power.patch + acer-oryon-smp.patch \(rebased 2026-12-27\); the baseline pair \(sheng-platform-power + hamoa-oryon-smp\) is preserved at evidence/baseline/repo/patches/xnu/.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/patches/xnu/hamoa-series)
- `source`: [Rebased device SMP patch: MAX\_CPU\_CLUSTERS 2 to 3, HAS\_CLUSTER 1 + NO\_CPU\_OVRD 1 in BCM2837.h, CPU\_ID from Aff1 and CLUSTER\_ID from Aff2; MAX\_CPUS/ml\_get\_cpu\_number hunks dropped as the kit arch series already covers them \(round-trip verified on a frozen worktree\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/patches/xnu/acer-oryon-smp.patch)
- `host`: [Negative result: the native-only-without-AES discriminator cannot be configured - kernel.py first rejects the components/archives mismatch, then build-xnu-4k-baseline.sh:223-226 forces XNU\_NATIVE\_AES=1 for RamBlock x non-source-storage \(qualified original storage/AES prelink closure\). Reverted to y; the fix moved to the bindings themselves.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/configs/acer_sfa14_11_macos_defconfig)
  Command: <code>./unixnu build kernel --skip-prelink -D ../Macos with CONFIG_XNU_NATIVE_AES=n (kit @ ef97191f, 2026-12-27)</code>. Revision: `c1fadda25c5eca64a8eea7477b8b6f018836ad92`.
- `source`: [ArmCpu sized to 12 slots, ARMCPU\_SMP\_SLOTS 8 removed, affinity mask 0xff00ffffff, SPI IPI range check kIpiSpiBase + 12 &lt;= 1020.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/baseline/repo/patches/armcpu/hamoa-12-cpu.patch)
- `source`: [Default kernel\_args carry timebase-hz=19200000; board.toml overrides with 24000000.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/baseline/repo/tools/pack-stage1-esp.py)
- `host`: [defconfig emitted .config; status resolved the full module/patch matrix \(186 patches incl. device series; all refs pinned\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/configs/acer_sfa14_11_macos_defconfig)
  Command: <code>./unixnu defconfig acer_sfa14_11_macos_defconfig -D ../Macos &amp;&amp; ./unixnu status -D ../Macos (kit UniXNU @ ef97191f9624513d043f72de91f778d8e3f4f3d3, 2026-12-27)</code>. Revision: `ef97191f9624513d043f72de91f778d8e3f4f3d3`.
- `source`: [Record schema read: 13 required areas; host/device evidence needs command + 40-hex commit revision; component closure checked against components.toml.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/docs/R2_XNU_BUILD.md)
- `host`: [14 structured areas checked - PASS; all host/device evidence bound to real commits and in-repo files.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/porting.toml)
  Command: <code>python3 scripts/porting-record.py check --device ../Macos (kit @ ef97191f9624513d043f72de91f778d8e3f4f3d3, 2026-12-27)</code>. Revision: `ef97191f9624513d043f72de91f778d8e3f4f3d3`.
- `host`: [Archive chain advanced: board stubs lib + five-object libRamBlock.a \(adapter compiles against real XNU headers, not instantiated\) + components built; kit build-corecrypto-14.py compiled 529 sources 0 failures. Namespaced corecrypto pass initially blocked by the stale bootstrap completion record \(link.filelist never written\) - root-caused; re-run in progress.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/configs/acer_sfa14_11_macos_defconfig)
  Command: <code>./unixnu build kernel -D ../Macos archive phases (kit @ ef97191f, 2026-12-27)</code>. Revision: `5d2121fe1c94ad53655fef8ec75236ed4da11471`.
- `device`: [AES binding fix DEVICE-PROVEN: the v2/v3 postModLoad site \(far=pinned gMetaClass+0x10, ESR 0x96000006\) is gone; boot reached 59.85 s \(zone\_init map/metadata, VM bootstrap done 0/382/12, timeslicing/background quantum, Scheduler: Default of cluster\). New panic decoded on host: pc IODTGetICellCounts+0x34 ldr x16,\[x0\] with x0=0, lr PAC-stripped into inlined IODTMapOneInterrupt inside IODTMapInterruptsSharing+0x3f8, ESR 0x96000005 far 0, frame valid. Root cause = our DTS intc node's Linux-convention interrupts property \(fixed board-side\). Photo cc3ee827ca217e03ad9f08bec11bc7057591e475a735d788dad7d85fc65ce2d1.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>F12 one-time boot-menu -&gt; USB -&gt; xnu [plain] entry (bundle v4, kernel 86af8ff0, 2026-12-27)</code>. Revision: `86ebf03458c10e50852280b04ab348fac48566d8`.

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

- `host`: [Firmware version, device presence and the ADSP/Slimbus path recorded on a single round \(2026-12-23\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/devices.csv)
  Command: <code>admin PowerShell round 2026-12-23: Get-PnpDevice + pnputil /enum-drivers</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [18 blobs with file name, source package, size and SHA-256.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/docs/FIRMWARE_MANIFEST.md)
- `host`: [2026-12-25: 15 ACPI firmware tables exported through kernel32 GetSystemFirmwareTable and archived with hashes \(IORT/APIC/MCFG/GTDT/PPTT/SPCR/DBG2/SDEV/TPM2/UEFI/FACP/CSRT/BGRT/FPDT/DSDT\). MSDM excluded as a credential \(both copies deleted unread\). Decode in docs/ACPI\_TABLES.md.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/provenance.csv)
  Command: <code>powershell -File tools/dump_acpi_windows.ps1 (admin, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [Component review 2026-12-25 closes the handoff gap: start\(\) consumes /chosen/memory-map PackedRAMDisk \(16B phys+len slot; DBRDISK1 blob &lt;=256 MiB, extents &lt;=65536, logical &lt;=2^40, big-seed path above 2 GiB\) or RAMDisk; kernel exports native\_ram\_block\_seed\_sha256; boot-args data-fua/data-reset/boot-payload-release. Catalog pin in evidence/upstream/components-unixnu-main.toml. Snapshot evidence/baseline/ramblock/.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/baseline/ramblock/NativeRamBlock.cpp)
- `source`: [Stage-1 chain review 2026-12-25: DarwinBoot is a UEFI\_DRIVER producing gUniXNULoaderProtocolGuid; its AdtNode\(\) fills /chosen/memory-map slots \(RAMDisk xor PackedRAMDisk, TrustCache, GpuAddon, RootPolicies, darwinboot-memory-size/floor/excluded, darwinboot-loader-inputs\) and RamdiskLayout\(\) validates DBRDISK1 with the same constraints as the kernel side. KeepPacked passes the blob straight to NativeRamBlock. Snapshot evidence/baseline/darwinboot/.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/baseline/darwinboot/DarwinBoot.c)
- `source`: [First-stage review 2026-12-25: BOOTAA64.EFI=UniXNU.efi reads unixnu.toml; initrd is boot-volume-file only; \[\[block\_slice\]\] publishes read-only firmware BlockIo views \(writable defaults false\) but copies nothing. Board-side first-stage extension is therefore required for internal-NVMe window staging \(D4 S2b\). Data-seed channel already exists \(initrd=Payloads/scratch-data.img + macos-data-seed.yml recipe\). Snapshot evidence/baseline/unixnu-app/.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/baseline/README.md)
- `host`: [G1 round 4 2026-12-25: firmware self-reports UEFI 2.90 \(INSYDE Corp., 0x00000000\) — the BIOS house behind the QCOM/8380 identifier, first direct confirmation.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/g1/run4/00_ver.txt)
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
- Storage semantics CLOSED at host level 2026-12-28 \(ADDENDUM 8, no board round\): the v7/v8 cascade codes decode exactly with err\_sub\(x\)=x&lt;&lt;14 - 0xdc00400a=kOSMetaClassDuplicateClass, 0xdc008015=kOSKextReturnDependencyLoadFailed, 0xdc008017=kOSKextReturnStartStopFailed. The duplicate is OURS: build-s2b-staging.py compiles refer/IOStorageFamily/IOBlockStorageDevice.cpp into libRamBlock.a, baseline.sh:759 force\_loads it into \_\_kernel\_\_, while the booted image PRELINK\_INFO also maps the original IOStorageFamily \(vm 0xfffffff007b34120, Local-Root\). OSMetaClass.cpp:895-911 on XNU\_TARGET\_OS\_OSX logs the duplicate and ROLLS BACK the whole kext class list \(no panic\), so IOStorage/IOMedia/IOBlockStorageDriver/schemes/IOMediaBSDClient never register; dependents die 0x8015/0x8017; no IOMedia is ever published; the root-wait \(IOMedia+Content=Apple\_HFS\) can never match; the 60 s timeout runs IOSetRecoveryBoot \(nvram write, ADDENDUM 7\). NativeRamBlock itself survives \(\_\_kernel\_\_-owned\) - A2 printed while root stayed unsatisfiable. IOStorageFamily personalities from PRELINK\_INFO are complete \(IOBlockStorageDriver on IOBlockStorageDevice, GPT/Apple/FDisk schemes, IOMediaBSDClient 30000\): if the kext starts, the whole chain to /dev nodes exists. Canonical fix = scripts/build-virtio-mmio-bindings.py --component RamBlock \(kit accepts RamBlock natively\): NativeRamBlock.o keeps storage imports undefined, original-bindings.S absolute pins satisfy the link, no embedded family copy; dizi-rchen14b proves the route \(KDK-free bindings, seed served, launchd\). Blocker: the address table \(build/storage-abi/interface-audit.json\) does not exist for macos-27.3-26C5035r - the kit audit chain pins the 24A446 candidate plus gdb-stop snapshots \(R3\). Board route = structure scan of our own image for the vtable shape \(190 slots per Darwin-23 refer source\) plus code-identity for the few direct imports; NEGATIVE\_RESULTS 19 rules out per-kext LC\_SYMTAB in merged bundles. Seed blob content fact \(W\): scratch-data.img DBRDISK1 logical 32 MiB is a FAT32 superfloppy holding a Windows boot-manager ESP copy \(S2b staged window from the internal disk\) - identity material only, it can never satisfy Content=Apple\_HFS; the R2 RamBlock-root decision \(root-appropriate seed vs declaring root an NVMe-era item\) is an owner decision.

### Completion criteria {#storage-completion}

- Geometry recorded from a read-only Windows round. Catalog search for a PCIe NVMe implementation returned no entry. Storage gate split into S2a/S2b/S2c with acceptance signals.

### Current limits {#storage-limits}

- S2b mechanism rounds R1-A/R1-B are device-closed \(structure + determinism within one boot\). Kernel-side still: no mount, no read-back, no cross-reboot persistence; the R2 \[plain\] boot ran without initrd, so the RamBlock driver path has NOT RUN on device yet.

### Next action {#storage-next_action}

- R2 storage/root mission COMPLETE device-side: v11 chain alive + media published \(identity stable, released=0\), v12 rd=disk0 root path proven end-to-end \(root device resolved through NativeRamBlock/IOBlockStorageDriver/media; HFS errno 22, APFS errno 2, cannot mount root errno 19 = the designed FAT32 rejection; init-failure terminal as designed\). Remaining same-family latent item: AES binder .set pins referenced from NativeAES vtable slots \(fix = kernel-local thunks + vtable audit gate\) when the owner schedules it; real APFS/NVMe root belongs to S2c.

### Evidence {#storage-evidence}

- `device`: [ADDENDUM 15 - regression-clean: the thunked AES binder changes nothing observable. \[seed\] repeats the v12 root-attempt cycle identically \(Waiting BSD\_Name=disk0 -&gt; Got boot device = IOService:/IOResources/NativeRamBlock/IOBlockStorageDriver/Native Owned RAM block storage Media -&gt; hfs error 22 + apfs error 2 + cannot mount root errno 19 + mount\(8..11\) failed\), NRB identity line byte-stable every pass \(released=0\), zero XNU PANIC on the captured loop screen; \[plain\] identical to v11/v12. Host gates both PASS on v13: check-aes-vtable.py \(13 slots aligned, no raw vtable qwords - baseline FAILS correctly on v12\) and check-nrb-vtable.py \(50 slots\). Both same-family landmines \(storage v9-style raw pins in NativeAES vtable\) now defused with permanent gates. Photos hashed first: R2\_V13\_SEED\_ROOTLOOP\_2026-12-29.jpg sha b887b6fa58ab799c15f49b37d682c7ba3da7b6e774f8a3511bf0894db4a5f0c0, R2\_V13\_PLAIN\_END\_2026-12-29.jpg sha e8578126c5da16018ee912f7bb5257f06018a79e351b4b38532913b6c86375c2. Two v12-render VFS: lines had no image members and are recorded as render misreads, not quoted.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>F12 -&gt; USB -&gt; seed then plain (bundle v13 esp-2026-12-29d, kernel 2c5cd0527ccb4590468adecfe68135961d1187ddde999659d08e28620d5e6a76, AES function pins fully thunked, toml identical to v12, USB on-disk 8/8 manifest-verified; 2026-12-29)</code>. Revision: `0134edcf06d98a91cf6686d4abc30d14b7a74e98`.
- `device`: [ADDENDUM 13 - ROOT PATH END-TO-END PROVEN ON DEVICE \(owner option A closed\). \[seed\]: the wait-dict printout becomes IOService/BSD\_Name=disk0; the kernel resolves its root THROUGH OUR STACK: Got boot device = IOService:/IOResources/NativeRamBlock/IOBlockStorageDriver/Native Owned RAM block storage Media; BSD root: disk0, major 1, minor 0; explicit mount attempts follow: hfs\_ValidateHFSPlusVolumeHeader unknown Volume Signature 0 / hfs\_mount error=22, apfs\_vfsop\_mountroot called, container\_rootmount Can't find AppleAPFSMedia for devvp 0xfffffff6eeadb8c0, apfs mountroot failed error 2, cannot mount root errno = 19, mount\(8/9/10\) failed; container\_remap unable to remap IOBlockStorageDriver@0/1 to disk0 \(already mapped with UUID\); the NRB identity line re-prints every pass unchanged \(7028d78a... bytes=33554432 sparse=1 resident=29556736 released=0\). Chat-render tail of the same round \(low-res, membership-audited\): initproc\_exec failures on /sbin/launchd and /sbin/mount\_apfs \(error 2\), init: preinit failed, kernel trap 12 with interrupts disabled, arm\_init crashed - reboot + saved Panic log \(1\) box - the designed terminal state when no mountable filesystem exists. \[plain\]: regression-clean, identical to v11 \(zero panic\). Photos hashed first: R2\_V12\_PLAIN\_END\_2026-12-29.jpg sha 3d17907051c587617e90e6e2c76710b06bb9a91c6eb20fd997a692befccdf24c, R2\_V12\_SEED\_ROOTATTEMPT\_2026-12-29.jpg sha 9a80fa01dc6f2a444d80d18f8090b550f571ee56ceb6fc47f36d8ba3a343a251 \(4096x3072; the archived seed photo stops at BSD root: disk0 - the later init/panic lines are quoted only from the chat render and marked as such\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>F12 -&gt; USB -&gt; seed then plain (bundle v12 esp-2026-12-29c, kernel 8b4f26ef UNCHANGED, seed entry boot-args + rd=disk0, USB on-disk 8/8 manifest-verified; 2026-12-29)</code>. Revision: `d4fe779697642bf0d864f5af755b6076db275db2`.
- `device`: [ADDENDUM 12 - R2 storage/media milestone DEVICE-PROVEN \(owner option A\). Both rounds show ZERO XNU PANIC lines: the binary-ABI-qualified vtable authenticates every kext-side virtual dispatch, IOBlockStorageDriver attaches AND starts on NativeRamBlock \(handleStart passed\), and \[seed\] prints the full NRB publication line with the host-known identity: seed\_sha256=7028d78a01fcd65ac4b7d22e18313136be67d2d2914ef3e7f7565ed6e9dd43ab bytes=33554432 sparse=1 resident=29556736 released=0 \(template at image file 2998745; the released=%u fix now displays clean 0\), plus the root-wait dict printout providerClass=IOMedia Content=Apple\_HFS. Boot is deeper than ever \(ASP policy loaded, apfs\_module\_start v3200.60.7 2026-10-30, ACM KEI started, CoreAnalyticsHub completed, dli\_init Proceeding\). Every transcribed line host-audited as a member of the booted 8b4f26ef image; five low-res misreads retracted and corrected \(No \_nvramController, serializeVariables ret=0xe00002d8, ASP: No recovery key set, skip attaching fsw to lo0 legacy TX, getSEPEndpoint\). Photos hashed before analysis: R2\_V11\_SEED\_END\_2026-12-29.jpg sha 0b339f244e30f3354f05ecfdb844ba296c0f1cf895b3625d74290ecdbbdbb091, R2\_V11\_PLAIN\_END\_2026-12-29.jpg sha 4195cd2ec32ddc18da397eff79933e4b78bbda1f3aab0d0817930f265c082dc3 \(4096x3072\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>F12 -&gt; USB -&gt; xnu [plain] then seed (bundle v11 esp-2026-12-29b, kernel 8b4f26ef, USB on-disk 8/8 manifest-verified; 2026-12-29)</code>. Revision: `9ebfd838ed3a307118fb1c6e9d38371716dae4b6`.
- `device`: [ADDENDUM 11. Root cause 5 DEVICE-PROVEN FIXED: \[plain\] has NO panic - deepest boot yet \(CredentialManager KEI true, CoreAnalyticsHub start completed, ktriage, mbinit 96 MB, aio workqueue, dli\_init; IOKit got to ATTACH AND START IOBlockStorageDriver on NativeRamBlock\). New root cause 6 \(seed, two identical panics\): PAC failure with IA key branching to x8 at pc 0xfffffff00aeb9808 = IOBlockStorageDriver::handleStart+0x180 \(lr = +0x15c with IA residue 0xad9aa630: the getProvider\(\) blraa at +0x158 authenticated and returned\), esr 0x72000000/0x72000800, x8 0x71b915f80c32ce48 whose base 0xc32ce48 is EXACTLY NativeRamBlock::setWriteCacheState. capstone disassembly + feed source \(IOBlockStorageDriver.cpp:1301 getProvider\(\)-&gt;reportRemovability\(&amp;\_removable\), x1=this+0x118\) map the failing site to vtable slot vptr+0x8f8 \(binary \_\_ZTV20IOBlockStorageDevice+0x908 = reportRemovability slot\). Host slot-for-slot audit: our compiled class lacks the four \#if TARGET\_OS\_OSX virtuals of the feed IOBlockStorageDevice.h \(lines 230/293/324/412: doLockUnlockMedia, reportLockability, reportPollRequirements, doDiscard\) because the kernel recipe compiles consumers with an iOS triple \(TARGET\_OS\_OSX=0\) while the pinned 27.3 IOStorageFamily binary is a macOS build - vtable drift -1..-4 from 0x8a8; the kext read our drifted slot whose pointer was signed for another slot/type -&gt; PAC BPI. Fix shipped as bundle v11 \(esp-2026-12-29b, kernel 8b4f26ef4ca12ce30ef07feb7501c17e5fcab8a40fe181c7340c2152859d4d27\): kit prepare-storage-headers.py forces the four gates open \(headers re-hashed, qualification recorded; kit commit 9ebfd838ed3a307118fb1c6e9d38371716dae4b6\), bindings now 47 pins/45 thunks/2 data pins, and the permanent host gate scripts/check-nrb-vtable.py \(Macos commit c9d59e6c1127a7e0fb96a4b928dd663b74f49001\) PASSES: \_\_ZTV14NativeRamBlock matches the binary across vptr+0x890..0xa18. Photos hashed before analysis: R2\_V10\_PLAIN\_END\_2026-12-29.jpg sha 3646b9329708ad555bdd506e248f6b84c098b032d41aa028e58eb23fdd8227b3, R2\_V10\_SEED\_PANIC\_2026-12-29.jpg sha f34c4506e2e0306d62ccd8567f99435172b3cd070394ed56c84663654824dffc \(4096x3072\). Retracted low-res reads: x8=0xfffffff0a9d42408, x9=7 and the esr thumbnail variants were crop misalignment artifacts, corrected at full resolution.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>F12 -&gt; USB -&gt; xnu [plain] then seed (bundle v10 esp-2026-12-29, kernel 0fc57a29, USB on-disk 8/8 manifest-verified; 2026-12-29)</code>. Revision: `90959e9a78ba910f633453fbc1f0a5acf09b0afd`.
- `device`: [ADDENDUM 10. Device-proven: the duplicate-class cascade is GONE \(AppleARMPlatform start\(\) built its PM tree, AppleCredentialManager EEI32 true, CoreAnalyticsHub start completed, dli\_init proceeding; zero duplicate/did-not-start/0x8015/0x8017 lines - in v7 those kexts all died\). Boot now reaches IOKit probing our NativeRamBlock and both rounds end at the identical NEW panic \(root cause 5\): PAC failure from kernel with IA key while branching to x8 at pc 0xfffffff00c213e98 = IOService::probeCandidates+0xaa0 \(symbolized via symbolize-fileset.py on the booted image\), x8 0xfffffff00aeb5d60 = EXACTLY the init pin from storage-bindings.json, x9 modifier 0x80000001, esr 0x0000000072000000 \(EC 0x1C; thumbnail esr readings were misreads again\), spsr 0x60400204. Host mechanism: 35 reloc slots inside \_\_ZTV14NativeRamBlock reference pin symbols directly; extern-absolute .set fills vtable \_\_DATA\_CONST slots with UNSIGNED kext addresses and arm64e virtual dispatch authenticates \(extends the root-cause-4 rule: no branch targets AND no vtable slots from raw absolutes\). Fix shipped in v10 \(kernel 0fc57a29, bundle esp-2026-12-29\): all 41 function pins become kernel-local movz/movk+br thunks \(ld64 emits AUTH entries; the AES thunks authenticated fine on v7/v8\), only gMetaClass/\_\_ZTV stay .set. Photos hashed before analysis: evidence/raw/R2\_V9\_PLAIN\_PANIC\_2026-12-29.jpg sha 12c15b5a3bf4d96e05c982b279d67be246fd1406a542de11d46decf32d3184e7, evidence/raw/R2\_V9\_SEED\_PANIC\_2026-12-29.jpg sha f365a1473dad0fddce03854004bb124063f1f9c13c7ac7f986f366723109fe52 \(4096x3072 originals\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>F12 -&gt; USB -&gt; xnu [plain] then seed (bundle v9 esp-2026-12-28d, kernel 2fd54a5a, USB on-disk 8/8 manifest-verified; 2026-12-29)</code>. Revision: `806b9217d0b5f26dd0fc1a814c5b5a52c02cb05c`.
- `host`: [ADDENDUM 9. Route history recorded honestly: bundle per-kext symtab garbage \(NEGATIVE\_RESULTS 19\), vtable structural scan defeated by in-place chained fixups \(rebase/auth encodings; vm=fo+0xfffffff007004000\), Darwin-23 code identity 1/43 \(Apple 27.3 moved on\) - resolved by the mac17j full kext symbol tables inside the ORIGINAL fileset kernelcache \(kc\_image.py; exactly what emit\_prelink uses\). 43/43 pins incl gMetaClass 0xfffffff00cc75220 and \_\_ZTV 0xfffffff00891cb70; 2 thunks \(C2/D2\). Instrumentation %u fix host-confirmed in the new image. Device proof \(cascade lines gone\) = next board round.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>storage bindings implementation round (provider rewrite + kernel rebuild): resolve-original-storage-bindings.py derivation, scripts/build-s2b-staging.py step 3 = pin generation (original kc fileset symtab, sha-pin d1003b51..., rebase 0x1f000000000, 64B byte-identity per function pin, BRANCH26 pins -&gt; movz/movk+br thunks, archive without IOBlockStorageDevice.o); ./unixnu build kernel -D ../Macos -&gt; kernel.macho 2fd54a5ac6cd6a4e50bc426462122d86463f773e026f2e61f1c8c4f7085acc69; bundle v9 esp-2026-12-28d host-verified (blob/toml unchanged: seed identity 7028d78a...9dd43ab still the screen expectation)</code>. Revision: `806b9217d0b5f26dd0fc1a814c5b5a52c02cb05c`.
- `host`: [ADDENDUM 8. Cascade closed at source level: IOStorageFamily IS prelinked \(vm 0xfffffff007b34120\) and its start FAILS with 0xdc00400a=kOSMetaClassDuplicateClass because our provider force-loads an embedded IOBlockStorageDevice.o \(refer/ Darwin-23\) into \_\_kernel\_\_; OSMetaClass rolls back the kext class list on OSX targets \(no panic\) so no IOMedia ever publishes and the root-wait can never match \(0x8015/0x8017 dependents follow\). Catalog personalities are complete; canonical fix = kit build-virtio-mmio-bindings.py --component RamBlock \(import pins to original class, dizi precedent\). Address table must come from a 26C5035r structure scan \(audit chain is 24A446-pinned, R3; bundle per-kext symtabs are garbage\). Seed blob fact: logical 32 MiB = FAT32 Windows-ESP copy \(identity material, never a root\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>storage-semantics audit against the booted bundle v8 image (kernel.macho ada63a90 built at e306d90): PRELINK_INFO plist parse (file 0x8368000), OSReturn/err_libkern.sub decode, libRamBlock.a member/undef scan, refer-compile extraction, per-kext LC_SYMTAB probe (NEGATIVE_RESULTS 19), DBRDISK1 expand of scratch-data.img</code>. Revision: `e306d905ecbe79b04b644e9ce71e4c40ab6bb10e`.
- `host`: [4 partitions with size, offset and hidden flags \(single round, 2026-12-23\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/partitions.csv)
  Command: <code>admin PowerShell round 2026-12-23: Get-Disk and partition enumeration</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [NVMe on &amp;pcie6a with regulator and reset/wake GPIO; community derivative file, not a measurement of this board.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/upstream/x1e78100-acer-sfa14-11.dts)
- `source`: [Storage and root capability lists ShengUfs, RamBlock, VirtioMmioBlock, VerifiedRoot; no PCIe NVMe entry. Snapshot evidence/upstream/site-porting-drivers.txt.](https://unixnu.com/porting/drivers)
- `source`: [ShengUfs scope is SM8550 UFS host, PHY, clocks and SMMU resources; runtime class NativeUfs; up to 32 concurrent commands, hybrid polling 200 us then sleep, zero-copy DMA up to 1 MiB per command. Snapshot evidence/upstream/site-drivers-sheng-ufs.txt.](https://unixnu.com/drivers/sheng-ufs)
- `source`: [IORT study: Wi-Fi SID 0x40100 and storage SID 0x60100 on one SMMUv3; coherency does not establish identity DMA; default 32-bit DMA mask; require bounded map\_phys.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/baseline/branch-pcie/yoga-wifi-pci.md)
- `host`: [G7 round 2026-12-24 \(single device round, Windows side, serials redacted\): controller 2646:501b dev0 fn0 under root port 17cb:0111 under ACPI PNP0A08 instance 6; Wi-Fi 17cb:1107 under the second root port; DEVPKEY\_Device\_PhysicalDeviceLocation returned Empty.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/pci_topology.csv)
  Command: <code>G7 admin PowerShell round 2026-12-24: PnP tree with PCI instance paths</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `host`: [ACPI export 2026-12-25: IORT closes G8 — SID=\(segment&lt;&lt;16\)\|RID to pcie\_smmu 0x15400000 \(named component\); storage SID 0x60100 under bus-1/RID-0x100 assumption. Full decode in docs/ACPI\_TABLES.md.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/acpi/IORT.bin)
  Command: <code>powershell -File tools/dump_acpi_windows.ps1 (admin, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `host`: [G1 four runs 2026-12-25, fully closed \(single rounds; originals evidence/g1/run4/ carry EUI64/serial/MAC, redacted digest evidence/g1/01\_run4\_findings.txt\): the stock UEFI carries NvmExpressDxe; whole-disk handle with BlockIo2/DiskIO2/DiskInfo/StorageSecurityCommand \(erase-class, red-lined\) and DiskInfo string '&lt;serial redacted&gt;-KINGSTON OM8PGP41024Q-A0'; path PcieRoot\(0x6\)/Pci\(0x0,0x0\)/Pci\(0x0,0x0\)/NVMe\(0x1,...\) with HD1..HD4 all published, NSID 1, six LBA fields byte-exact with partitions.csv, text-version partition GUIDs in the digest; SimpleFileSystem only on HD2/ESP; BLKx aliases unstable across boots; memmap: 30 GiB contiguous block at 0x880000000 plus \~445 MiB below 4 GiB. Also observed: QCA UEFI WLAN Controller with a firmware Wi-Fi SNP stack under PcieRoot\(0x4\), and a VenHw\(7CCE9C94-...\) virtual block family \(identity unresolved, excluded by matching rules\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/g1/00_screen_transcription_2026-12-25.txt)
  Command: <code>UEFI Shell startup.nsh v4 probe set (G1 runs 1-4, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `device`: [R1-A PASSED: staged ESP 32 MiB -&gt; DBRDISK1 29556912 B; on-screen seed\_identity equals host probe identity character-for-character.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/s2b/R1A_CROSSCHECK.md)
  Command: <code>docs/S2B_RUNBOOK.md R1-A ladder (round-34, direct BOOTAA64.EFI boot, 2026-12-27)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `device`: [R1-B PASSED: URB1 handoff 144 B structurally VALID, desc fields match GPT; byte-level diff named the per-boot ESP writer \(PersistentInfo.bin\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/s2b/R1B_CROSSCHECK.md)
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

- `source`: [pcie6a reg and ranges, clocks, resets, GDSC, phy, msi-map with gic\_its at 0x17040000, doorbell and legacy SPI numbers, status disabled; pcie\_smmu at 0x15400000 marked reserved and unreferenced.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/upstream/hamoa.dtsi)
- `source`: [Firmware owns reset, rails and clocks; ATU region walk \(0x200 stride, bit31 enable, type in low 5 bits, config bus address 0x01000000\); DBI 0x80 bit29 link check; 256-byte config snapshot; BAR in-window check; command register OR 6; iMSI at DBI 0x820/0x824/0x828/0x82c/0x830 with msi &lt;= 0xfffff000.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/baseline/branch-pcie/YogaWifiPcie.inc)
- `source`: [Run \#151 records mask 31 and MSI 98; runs 152-160 record 20 to 25 BSS scan results, so the PCIe chain reached device level for pcie4.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/baseline/branch-pcie/porting.toml)
- `host`: [PCI topology from a read-only Windows round \(2026-12-24\): exactly two root ports, both 17cb:0111; NVMe 2646:501b at dev0 fn0 under root complex instance 6; Wi-Fi 17cb:1107 under the other.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/pci_topology.csv)
  Command: <code>G7 admin PowerShell round 2026-12-24: PnP tree with PCI instance paths</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `host`: [ACPI export round 2026-12-25 via kernel32 GetSystemFirmwareTable: IORT/MCFG/MADT/GTDT/PPTT parsed per docs/ACPI\_TABLES.md; MSDM copy deleted unread.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/provenance.csv)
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
- Kernel-side console dependency found at the first link \(2026-12-27\): with NATIVE\_LEGACY\_DISPLAY=1 the kit requires build/native-legacy-display/libNativeLegacyDisplay.late.a \(build-xnu-4k-baseline.sh:703-717\); the component GopFramebuffer in the kit has no standalone build recipe \(components.toml build = \[\], build\_stage embedded\), so the provider must be a board archive script \(baseline equivalent: evidence/baseline/repo/scripts/build-yoga-display.py\). For the first smoke link the flag is n; before the first kernel board round the display archive fork is a hard prerequisite because the screen is the only evidence channel on this board.

### Completion criteria {#display-completion}

- Panel identity and physical size confirmed on the Windows side.

### Current limits {#display-limits}

- No frame, no brightness control, no 120 Hz cadence observed. Hardware: NOT RUN.

### Next action {#display-next_action}

- R2b \(before the first kernel board round\): fork a board display archive script producing build/native-legacy-display/libNativeLegacyDisplay.late.a from the kit GopFramebuffer sources and flip CONFIG\_XNU\_NATIVE\_LEGACY\_DISPLAY back to y. Then read the EDID as administrator, and confirm the DPU path and the PWM controller and channel on device.

### Evidence {#display-evidence}

- `host`: [WMI WmiMonitorID and WmiMonitorBasicDisplayParams readings, single round.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/docs/HARDWARE_FACTS.md)
  Command: <code>admin PowerShell: Get-CimInstance -Namespace root/wmi WmiMonitorID and WmiMonitorBasicDisplayParams</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [Display link and backlight reference values; source review only.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/upstream/x1e78100-acer-sfa14-11.dts)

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

- `host`: [Two HID nodes, seven bus \_UID entries, common Device Parameters, empty Parent field.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/i2c_hid.csv)
  Command: <code>admin PowerShell round 2026-12-24: Get-PnpDevice + registry Device Parameters export</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `host`: [DSDT direct fetch 2026-12-25 closes F4: I2C controllers with \_STR/MMIO/GSIV; TCPD 0x2C and ECKB 0x3A both on I2C1 = mainline i2c0; \_UID = SE+1. Decode board/i2c-map.md and docs/ACPI\_TABLES.md section 6.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/acpi/DSDT.bin)
  Command: <code>powershell -File tools/dump_acpi_windows.ps1 (admin, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [i2c0..i2c23 labels with GIC\_SPI numbers; GSIV=SPI+32 aligns every published and unpublished SE with the DSDT. Snapshot evidence/upstream/x1e80100-v6.17.dtsi.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/upstream/x1e80100-v6.17.dtsi)
- `source`: [I2C-HID block identical to the T14s DTSI; 1405 of 1566 non-empty lines overlap \(89.7%\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/upstream/x1e78100-acer-sfa14-11.dts)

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

- `host`: [FastConnect 7800 adapter and Bluetooth UART transport driver present, single round.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/devices.csv)
  Command: <code>admin PowerShell round 2026-12-23: Get-PnpDevice + pnputil /enum-drivers</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [pci17cb,1107 on &amp;pcie4\_port0 with supplies and GPIO; source review only.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/upstream/x1e78100-acer-sfa14-11.dts)
- `host`: [G1 round 4 2026-12-25: QCA UEFI WLAN Controller handle 0x162; firmware Wi-Fi SNP paths under PcieRoot\(0x4\) with MAC\(00-D6-CB-XX-XX-XX redacted\)/Wi-Fi\(\)/IPv4/IPv6. Original carries the full MAC; digest evidence/g1/01\_run4\_findings.txt.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/g1/run4/02_devices.txt)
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

- `source`: [GPU, GMU, GPUCC and SMMU nodes and SPI 300; stream IDs 0, 1, 5 confirmed by iommus.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/upstream/hamoa.dtsi)
- `host`: [Adreno X1-85 present, single round.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/devices.csv)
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

- `source`: [sleep-disabled = 1 and the maxvnodes derivation basis.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/board.toml)
- `source`: [Lid switch GPIO and charge-limit nvmem cells; source review only.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/upstream/x1e78100-acer-sfa14-11.dts)

## CPU and interrupts {#cpu}

`host-verified`

Components: `ArmCpu`.

### Hardware and dependencies {#cpu-inputs}

- PPTT/MADT/IORT ACPI tables exported from this board \(2026-12-25\)
- baseline device series \(same SoC X1E-78-100\), rebased this round to acer-oryon-smp.patch

### Configuration {#cpu-configuration}

- device:patches/xnu/hamoa-series = sheng-platform-power + acer-oryon-smp \(rebased 2026-12-27: 3 clusters / HAS\_CLUSTER / NO\_CPU\_OVRD / Aff1-Aff2 mapping; MAX\_CPUS is now owned by the kit arch series at 16 slots\). ArmCpu sized to 12 slots per hamoa-12-cpu patch recorded in the configuration area.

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

- XNU ran on-device to the PE\_init\_iokit window \(2026-12-27, evidence/build/r2-plain-panic-analysis-2026-12-27.md\) but secondary-core SMP bring-up is not yet observed; SMP evidence remains baseline-level \(same SoC\) plus this board's firmware tables.

### Next action {#cpu-next_action}

- On-device cntfrq\_el0 readout via S2bStage round-35+ \(device level\); first kernel SMP bring-up on the R2 board round.

### Evidence {#cpu-evidence}

- `host`: [PPTT parsed: 12 cores in 3 clusters \(docs/ACPI\_TABLES.md\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/acpi/PPTT.bin)
  Command: <code>powershell -File tools/dump_acpi_windows.ps1 (admin, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [Board SMP patch as applied: MAX\_CPU\_CLUSTERS 3, HAS\_CLUSTER 1, NO\_CPU\_OVRD 1, MPIDR CPU/cluster ids from Aff1/Aff2; MAX\_CPUS handled by the kit arch series.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/patches/xnu/acer-oryon-smp.patch)
- `host`: [All four patch-series layers \(186 patches incl. device arch/os/hamoa series\) applied cleanly onto xnu-12377.121.6; the rebased acer-oryon-smp.patch was round-trip verified on a frozen worktree before landing \(git add -A freeze, edit, unstaged diff = pure device patch\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/patches/xnu/acer-oryon-smp.patch)
  Command: <code>./unixnu build kernel -D ../Macos patch phase (kit @ ef97191f, python 3.13.12, Xcode 26.5; 2026-12-27)</code>. Revision: `5d2121fe1c94ad53655fef8ec75236ed4da11471`.

## Memory and DMA {#memory}

`host-verified`

Components: `RamBlock`.

### Hardware and dependencies {#memory-inputs}

- G1 UEFI Shell memmap/devtree export \(run4, 2026-12-25\)
- RamBlock component review \(847e7207\)
- S2b staging rounds \(R1-A/R1-B, 2026-12-27\)

### Configuration {#memory-configuration}

- Staging buffers allocated as EfiRuntimeServicesData \(survive ExitBootServices\); ADT /chosen/memory-map slots are 16-byte \(phys,len\) pairs placed at pack time and patched in place at boot \(adt\_slots.py + s2b\_proto/adt.c, offset-pinned against each other\). The D4 acceptance needs no kernel-side hashing: the NativeRamBlock seed identity is a COPY of the loader-provided seed hash \(drivers/RamBlock/NativeRamBlock.cpp:446, verified 2026-12-27\), so the in-boot closure compares two printouts of the same 32 bytes.

### Procedure {#memory-procedure}

- Loader prints runtime blob phys/pages and the seed\_identity; kernel side maps the window via the memory-map property and exposes native\_ram\_block\_seed\_sha256 for the in-boot two-side identity comparison \(R2\).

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

- `host`: [30 GiB contiguous block recorded; \~445 MiB below 4 GiB.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/g1/run4/11_memmap.txt)
  Command: <code>UEFI Shell: memmap + devtree (startup.nsh v4, run4, 2026-12-25)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `device`: [EfiRuntimeServicesData staging proven on board; phys/pages printed and cross-checked.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/s2b/R1A_CROSSCHECK.md)
  Command: <code>docs/S2B_RUNBOOK.md R1-A/R1-B (round-33/34, 2026-12-27)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `host`: [ADT walker parity \(C vs python, 16B-only in-place patch\) + pack/validate/seed suites ALL PASS.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/s2b_proto/test/run.sh)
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

- `source`: [Audio block lists only Windows-side driver presence.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/docs/HARDWARE_FACTS.md)

## Image assembly {#packaging}

`device-verified`

Components: `XnuPrelink`, `DarwinBoot`.

### Hardware and dependencies {#packaging-inputs}

- os profile macos-27.3-26C5035r \(IPSW embedded; HEAD 200, 27,206,093,542 bytes\)
- baseline pack chain \(pack-stage1-esp.py semantics\)

### Configuration {#packaging-configuration}

- ADT slot pre-placement + pairing assertions live in tools/s2b\_pack/adt\_slots.py \(fdt2adt/place/check/fill\); defconfig force\_load names aligned to this board's stubs archive; the native image reserves its 32-byte POST HMAC field at link time \(-Wl,-sectcreate,\_\_DATA,\_\_fips\_hmacs over scripts/data/fips-post-field.bin\) because nothing in prelinked mode creates it.

### Procedure {#packaging-procedure}

- scripts/build-acer-sfa14-11-esp.py: dtc -&gt; kit devicetree.generate\(data=True, loader\_inputs\) -&gt; adt\_slots place\(RamBlockWindows\)+check -&gt; esp/ tree \(BOOTAA64=UniXNU.efi, Payloads/DarwinBoot.efi+kernel.macho+kernel.macho.adt\[, seed-entry initrd\]\) -&gt; manifest+zip with per-file sha256 re-verification. UniXNU.efi/DarwinBoot.efi are built by board/edk2/Stage1Apps.dsc in the S2b edk2 workspace \(kit sources untouched; NULL-class intrinsics shim + GCC13 flag policy board-side\).

### Development findings {#packaging-findings}

- Kernelcache comes from the profile IPSW with prelink sha256 pin \(d1003b51...\); XnuPrelink is the tooling component.
- ADT is never resized by DarwinBoot: slots must exist pack-time with exact 16B payloads \(source review, contract pinned round 18\).
- Reproducibility note from edk2 module builds: fixed SOURCE\_DATE\_EPOCH still yields differing PE debug-directory entropy; archive as-built hashes per build.
- First board kernel built and linked green 2026-12-27: kernel.macho sha256 5b470c3acdbb0dfb6056ba7b68d8365f3e6d96ffc71c45c2aa450c74316e6a12 \(24,730,424 B arm64e MH\_EXECUTE at 0xfffffff007004000, 4 KiB pages\), staged in the kit's documented native-only mode \(build kernel --skip-prelink\). Full archive hash table and the symbol-family closure trail in evidence/build/kernel-macho-2026-12-27.md.
- Prelink \_\_fips\_hmacs blocker, root-caused and solved same day \(2026-12-27\): the profile-pinned emitter \(kits/XnuPrelink fileset\_segmented patch\_entry\_header\) requires the native image to carry exactly one 32-byte \_\_fips\_hmacs section, and nothing in this kit revision + xnu-12377 prelinked mode creates it \(Apple's own builds get it from hmacfiletool; the kit's other macOS boards run source crypto mode, whose seal step only FILLS an existing field\). Board fix: reserve the field at link time with -Wl,-sectcreate,\_\_DATA,\_\_fips\_hmacs over scripts/data/fips-post-field.bin \(32 zero bytes\) via CONFIG\_XNU\_EXTRA\_LD\_ARCHIVES; the emitter then fills the real HMAC-SHA256 at merge. Result: first full-prelink kernel.macho for this board - MH\_FILESET 142,655,488 bytes, profile-pinned kernelcache d1003b51..., 0 unresolved closure references, 0 stubbed functions, corecrypto\_hmac\_sha256 eaa77e461755653d5dd218e3208b00959ad5801eb5b548f9b6310e6c0b92e333. Worth reporting upstream as a kit gap for prelinked-mode boards.
- Kernel console without display kexts or archives: XNU natively supports vc-text=1 \(pe\_init.c:569, already in our kernel\_args\) - text console drawn on the boot framebuffer handed over by DarwinBoot and mirrored to serial. Screen-observable R2 kernel rounds therefore do NOT wait for the GOP display archive fork; that fork \(R2b\) stays on the schedule for IOSurface/display-stack work only.
- Bundle v2 first device boot 2026-12-27 \(device evidence\): UniXNU menu -&gt; DarwinBoot \(window-base matched the round-35 blob; command line byte-for-byte\) -&gt; kernel banner + vc-text boot lines on the Acer panel -&gt; PANIC context 01 IOKit init \(yoga\_boot\_stage at startup.c:851 = PE\_init\_iokit, the prelinked root-kext bootstrap window\). Exception frame was corrupt \(saved-state pointer in text; pc on a bl-veneer inside \_skmem\_buflet\_tests' branch island - skmem tests provably never run at boot\), register dump truncated after the x16-x19 line. Full analysis and two negative results in evidence/build/r2-plain-panic-analysis-2026-12-27.md.
- Observability gap closed device-side: panic printing on this board dies mid-format \(x20..esr/far lines never reach the screen\), so behavior-neutral patch native-panic-live-esr.patch re-reads ESR\_EL1/FAR\_EL1/SPSR\_EL1/SP live inside panic\_with\_thread\_kernel\_state and prints them on the abort message itself \(proven-to-reach head of screen\). Bundle v3 \(out/acer-sfa14-11/esp-2026-12-27b\) carries it: kernel 0052d3ecc81eb3ef36fe18ba28c3b8fd979afcbd610aac73480596d39dc0747f, ADT pair 7b2775a7.../ad30dd4c..., EFI/blob/toml unchanged.
- Binding fix round \(2026-12-27, host\): v3 decode closed the crash root cause \(ADDENDUM 1/2 in the evidence file\). Board binder scripts/build-acer-sfa14-11-software-aes-bindings.py replaces the kit fallback binder in the archives plan: it re-derives all 22 IOAESAccelerator bindings from the profile-locked original kernelcache \(sha d1003b51... verified\) AES fileset-entry LC\_SYMTAB, cross-checked against the last prelinked image \(AES \_\_TEXT\_EXEC fragment byte-identical, uniform fragment vm delta 0x1f000000000, symtab agreement, mapped-extent containment\); any check failure aborts the build. Negative results archived: NATIVE\_AES=n discriminator blocked by baseline.sh:223-226 \(RamBlock x non-source-storage forces the AES closure\); the working-note delta 0x11000000000 was an arithmetic slip, corrected to 0x1f000000000 by computation \(no repo text carried it\). Bundle v4 \(out/acer-sfa14-11/esp-2026-12-27c\): kernel 86af8ff0378f8bbf672073334b12629e76f115be03ebbde6ad31a408413c448f \(same size as v3\), ADT pair 7050eb42.../2a6fe43e..., EFI/blob/toml unchanged; host scan: 0 stale pinned u64s, new pins present, 11/11 required symbols resolve in the image's own AES symtab, 0 unresolved closure references.
- v5 DTS fix round \(2026-12-27, device+host\): the v4 device round PROVED the binding fix \(old postModLoad site gone; boot to 59.85 s\) and surfaced a second, board-data crash: intc node carried the Linux-convention interrupts=&lt;1 9 0x4&gt;; XNU IODTFindInterruptParent returns NULL for a self-controller node and IODTMapOneInterrupt calls IODTGetICellCounts\(NULL\) -&gt; ldr x16,\[x0\] at far=0 \(ESR 0x96000005\). Property removed from dts/acer\_sfa14-11.dts \(baseline parity: yoga\_slim7x.dts intc has none\). Kit fdt2adt note \(devicetree.py:240-252\): interrupt-provider resolution keys off the interrupts property and injects interrupt-parent into consuming nodes - with no interrupts anywhere, both property names vanish from the ADT \(expected, matches baseline\). Repack without rebuild: bundle v5 \(esp-2026-12-27d\) kernel unchanged 86af8ff0..., ADT pair 252613ff.../49c025ea... \(16,640-&gt;16,552 B packed; string diff removes exactly interrupts + interrupt-parent\).
- Cross-pack ADT determinism limit \(2026-12-28, host\): kit ADT generation writes /chosen/random-seed = os.urandom\(256\) \(kit scripts/unixnu/devicetree.py:343\), so ADT sha256 changes on EVERY pack even with identical inputs - bundle anchors must compare sizes + non-ADT file hashes and localize diffs with cmp -l \(only the 256 B seed block expected; proven on esp-2026-12-27d: both ADTs differ only at 0x0180-0x027f, everything else byte-identical\). Migration facts: the 2026-12-28 host is Intel x86\_64 \(tools-bin dtc/ninja/cmake run natively\); system python3 3.9.6 lacks tomllib, fixed via brew python@3.12 with libexec/bin first in PATH \(\~/.zprofile/\~/.zshrc\); HANDOVER §4 now requires &gt;=3.11.
- v5 device round 2026-12-28 \(device+host, ADDENDUM 4\): root cause ② PROVEN gone on device - PE\_init\_iokit fully passed, first entry into bsd\_init: label 04 MAC policy init, OSLog/bank/telemetry/firehose init, serial KDP, IONVRAM \(our CHRP nvram-proxy parses: bankSize 0x2000\), vm threads, MAC policy loop reaches AppleImage4 \(mpo\_policy\_init + 'Security policy loaded: AppleImage4 hooks'\); A1 FULLY ACHIEVED. New site root cause ③ \(board data\): in-image image4r \(string 'panic: non-sensical crypto hash method: %s' at file 5161886, same string neighborhood as crypto-hash-method/sha1/sha2-384\) requires the ADT /chosen property crypto-hash-method; missing \(empty %s\) =&gt; DIRECT panic\(\) \(no abort frame; the live-ESR row only prints for exception panics - runbook updated\). The 'magazine\[clr\|cptrx1\|pdmg\]: failed to read nonce slot data: 2' lines are ENOENT warnings from image4r nonce magazines over our volatile NVRAM proxy, not the trigger. Fix: board.toml \[adt.chosen.string\] crypto-hash-method = sha2-384 \(value+encoding from the kit's own macOS boot fixtures: qemu-entry/make-dt.py --crypto-hash-method, used by \~10 probe scripts; baseline-carried\). Bundle v6 = esp-2026-12-28: kernel unchanged 86af8ff0 both variants, EFI/blob/toml unchanged, ADT pair a24a3b3e.../a53b3d55... \(16,600/16,508 B, +48 B = the inserted property\). Transcription negative result archived \(docs/NEGATIVE\_RESULTS.md entry 18: first pass confabulated an APFS line whose strings are not in the image; zoom+membership audit caught B4-&gt;04, 0.097-&gt;16.609, 100-&gt;108, BNW-&gt;BANK too\).
- v6 device round 2026-12-28 \(device+host, ADDENDUM 5\): root cause ③ DEVICE-PROVEN gone - boot crossed stage 04 and reached yoga label 09 BSD entry \(first bsd\_init body reach\); new site root cause ④: Kernel instruction fetch abort at pc 0xfffffff00f14c024 \(ESR 0x8600000f = instruction abort level-3 PERMISSION fault, far=pc\) at NativeAES::MetaClass::alloc+0x34 - the page is INSIDE the outer \_\_LINKEDIT \(initprot r only\). Host closure: the call is a BRANCH26 relocation to the binder's extern-absolute .set pin \(IOAESAccelerator C2 = 0xfffffff00a9d4024\); ld64 routed it through a branch veneer in a stub island and the kit prelink merge grew \_\_LINKEDIT over that island \(the u64 0xfffffff00f14c024 occurs 0 times in the whole file - the address exists only as a branch immediate\). Whole-image scan \(every B/BL in \_\_TEXT\_EXEC with target outside executable segments\): 13 sites - 6 NativeAES \(C2x5/D2x1\) + 7 com.apple.kec.Libm \(original-fragment veneer islands, also swallowed; latent, not on the path so far; upstream material\). Fix \(board binder\): the generated .S now emits self-contained jump thunks \(movz/movk x16 + br x16 in \_\_TEXT\_EXEC,\_\_text\) for every pin NativeAES.o references via ARM64\_RELOC\_BRANCH26 \(derived from llvm-objdump -r at build time\); address-only pins \(gMetaClass etc.\) stay .set absolute. Kernel relinked: bundle v7 esp-2026-12-28b kernel 36e7c6a7e65157781fdbf29fa6c62859110c1e549a6eefb66f56a78f574aa5ca; host verify: NativeAES dangling sites 0, the 6 call sites now bl to in-image thunks 0xc3282e0/0xc3282f4 whose decoded targets are exactly 0xfffffff00a9d4024/0xfffffff00a9d4094.

### Completion criteria {#packaging-completion}

- A bootable ESP image for this board built by the kit package step end-to-end.

### Current limits {#packaging-limits}

- Pack chain device-verified: the bundle boots the board and hands over to our kernel \(menu/DarwinBoot/vc-text all observed; v5 reached bsd\_init label 04, v6 reached label 09 BSD entry, v7 \[plain\] NO panic = the expected mountroot wait storm with runtime-storage-kext duplicate-class cascade, v8 \[seed\] A2/D4 identity CLOSED on screen\). All four panic sites root-caused and DEVICE-PROVEN fixed \(binding pins, intc interrupts property, missing crypto-hash-method, linker-veneer swallow\). Seed disk proven ALIVE in-kernel \(start completed with the packed seed\). Open: root mount \(media publication above the seed device collides with the embedded-class cascade\) and launchd.

### Next action {#packaging-next_action}

- A2 DONE \(v8 seed round, ADDENDUM 7\). Next per queue: host-side source closure of the storage semantics \(why runtime IOStorageFamily/IOBlockStorageDriver bootstrap runs despite prelinked roots; which personality satisfies the root-wait dict IOMedia/Content=Apple\_HFS; suppress-runtime-reload vs wire-O1-O4-channel-B\), then adapter wiring \(scripts/build-s2b-staging.py\) and the next device round. Kit full AES qualification chain \(KDK + gdb-stop live snapshot\) and the upstream reports \(wrong fallback bindings; prelinked OSKext define asymmetry; \_\_fips\_hmacs gap; \_\_LINKEDIT-over-veneer-islands\) stay R3 items.

### Evidence {#packaging-evidence}

- `host`: [Slot place/check/fill round-trip green; negative assertions \(missing/mis-placed slots\) rejected.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/tools/s2b_pack/adt_slots.py)
  Command: <code>python3 tools/s2b_pack/adt_slots.py selftest &amp;&amp; python3 tools/s2b_pack/adt_slots.py check (2026-12-25/26)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `host`: [First board kernel linked green and staged: kernel.macho sha256 5b470c3acdbb0dfb6056ba7b68d8365f3e6d96ffc71c45c2aa450c74316e6a12 \(arm64e MH\_EXECUTE, 4 KiB pages\); all seven link archives hashed in the evidence file; the full-prelink attempt stops at the documented open \_\_fips\_hmacs question.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/kernel-macho-2026-12-27.md)
  Command: <code>./unixnu build kernel --skip-prelink -D ../Macos (kit @ ef97191f, Xcode 26.5, 2026-12-27)</code>. Revision: `62bc9e02695fd89755920b11d94d99402fad74fc`.
- `host`: [First FULL prelink for the board: MH\_FILESET 142,655,488 bytes, 0 unresolved closure references, 0 stubbed functions, corecrypto\_hmac\_sha256 eaa77e461755653d5dd218e3208b00959ad5801eb5b548f9b6310e6c0b92e333; the \_\_fips\_hmacs reservation via -sectcreate resolved the same-day blocker \(addendum in the evidence file\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/kernel-macho-2026-12-27.md)
  Command: <code>./unixnu build kernel -D ../Macos with the sectcreate field reserved (kit @ ef97191f, 2026-12-27)</code>. Revision: `50f3c37df29932e6050a79208f03052733aeee7f`.
- `host`: [UniXNU.efi \(126,976 B sha 1d52560f...\) and DarwinBoot.efi \(61,440 B sha d6149308..., built from DarwinBoot @ 28bf7ae\) compile clean with the NULL intrinsics shim; the ESP bundle \(kernel + ADT with PackedRAMDisk/RamBlockWindows zero slots + unixnu.toml\) verified 5 files with per-file sha256 and zip re-check.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/docs/R2_KERNEL_RUNBOOK.md)
  Command: <code>edk2 build -p edk2/Stage1Apps.dsc -t GCCNOLTO (workspace edk2 ad79787 + Arm GNU 13.2) &amp;&amp; python3 scripts/build-acer-sfa14-11-esp.py ... (2026-12-27)</code>. Revision: `83ee5f0973d372016b392d4431fcb8d692fc45d0`.
- `device`: [First kernel text on this board: menu screen \(sha e673596c...\), DarwinBoot handoff matched the round-35 window \(blob phys 0xc2100000\) and command line, vc-text boot lines to 23.110622 Scheduler, then PANIC context 01 IOKit init with corrupt frame \(pc 0xfffffff00c10c1c8 on a bl veneer, dump cut after x19\). Photos hashed bfcf4a8a/c9758635/7393f732.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>F12 one-time boot-menu -&gt; USB -&gt; UniXNU menu -&gt; xnu [plain] entry (bundle v2, 2026-12-27)</code>. Revision: `0a55ec5726d81ff39e4e041e79832aeceeefa827`.
- `host`: [Bundle v3: kernel 0052d3ecc81eb3ef36fe18ba28c3b8fd979afcbd610aac73480596d39dc0747f \(142,655,488 B, 0 unresolved/0 stubbed, hmac 5e61ccbc...\), paired ADTs 7b2775a7/ad30dd4c, patch string verified in the image; manifest + zip per-file re-check green.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>./unixnu build kernel -D ../Macos with native-panic-live-esr.patch, then scripts/build-acer-sfa14-11-esp.py --initrd .../scratch-data.img --output-dir .../esp-2026-12-27b (2026-12-27)</code>. Revision: `0a55ec5726d81ff39e4e041e79832aeceeefa827`.
- `host`: [Binder PASS: 22 bindings re-derived \(original kc sha d1003b51 verified, AES \_\_TEXT\_EXEC byte-identical, uniform vm delta 0x1f000000000, symtab cross-check clean\); build green 74 s, 0 unresolved/0 stubbed; kernel 86af8ff0378f8bbf672073334b12629e76f115be03ebbde6ad31a408413c448f \(same 142,655,488 B size as v3\), ADT pair 7050eb42/2a6fe43e, EFI/blob/toml unchanged, manifest + zip re-check green. Host scans on the new image: stale pinned u64s \(0x6ae52d0/0x4a80038\) = 0 occurrences; new pins present \(gMetaClass x4, methods x3\); 11/11 NativeAES-required symbols resolve in the image's own AES symtab at the bound addresses; live-ESR and yoga-boot-diagnostics strings still in place.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/docs/R2_KERNEL_RUNBOOK.md)
  Command: <code>./unixnu build kernel -D ../Macos (archive-09 = scripts/build-acer-sfa14-11-software-aes-bindings.py), then scripts/build-acer-sfa14-11-esp.py --initrd .../esp-2026-12-27b/.../scratch-data.img --output-dir .../esp-2026-12-27c (2026-12-27; python run with env -u PYTHONPATH after the sandbox sitecustomize hijack broke tree.assemble)</code>. Revision: `c1fadda25c5eca64a8eea7477b8b6f018836ad92`.
- `source`: [IPSW URL + fetch list + prelink pin read during the R2 assessment \(docs/R2\_XNU\_BUILD.md\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/docs/R2_XNU_BUILD.md)
- `host`: [Bundle v5 repacked WITHOUT rebuilding the kernel: kernel.macho unchanged 86af8ff0... \(both variants\), new ADT pair 252613ff9ae9b545efe2455a09bce74afc46a5458983e27cbaa95ac44e725432 / 49c025ea71a5dd3d6f94b914a751d53411994a3dbe9d572df38a9f1fb1977e16 \(packed ADT 16,640-&gt;16,552 B\); ADT string diff removes exactly 'interrupts' and 'interrupt-parent' \(kit fdt2adt provider resolution keys off the interrupts property, devicetree.py:240-252\); manifest + zip re-check green.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/docs/R2_KERNEL_RUNBOOK.md)
  Command: <code>python3 scripts/build-acer-sfa14-11-esp.py --kernel .../kernel.macho --initrd .../esp-2026-12-27c/.../scratch-data.img --output-dir .../esp-2026-12-27d (2026-12-27, after removing interrupts=&lt;1 9 0x4&gt; from dts intc)</code>. Revision: `86ebf03458c10e50852280b04ab348fac48566d8`.
- `host`: [Anchors: device HEAD 64345cd6... \(=origin/main\), kit ef97191f clean, kernelcache.decompressed sha d1003b51... \(124,518,400 B\) verified, v5 bundle esp-2026-12-27d 8/8 files sha256+size match manifest AND runbook hash column. runbook §0 plain-ADT size cell 16,548 DISPROVED as doc typo: physical file, manifest and deterministic reproduction all say 16,460 \(cell corrected\). Reproduction: 6/6 non-ADT files byte-identical; both ADTs identical in size, differ ONLY in a 256 B block at 0x0180-0x027f = /chosen/random-seed \(kit devicetree.py:343 injects os.urandom\(256\) per generation =&gt; ADT sha256 never reproducible across packs; reproduction pair 05dd52aa.../80164b98...\). Environment gap found+fixed: system python3 3.9.6 lacks tomllib \(porting-record + kit chain unusable\), brew python@3.12.16 installed, 14-area check green afterwards.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/.workbuddy/memory/2026-12-28.md)
  Command: <code>machine-migration anchor audit @ 64345cd + brew install python@3.12 (PATH) + deterministic reproduction pack python3 scripts/build-acer-sfa14-11-esp.py --kernel .../kernel.macho --initrd .../esp-2026-12-27d/.../scratch-data.img --output-dir .../esp-recheck-tmp --dtc tools-bin/dtc, then cmp -l / shasum -a 256 comparisons (2026-12-28, python 3.12.16, clean env)</code>. Revision: `64345cd68249311c1d5dacabf6a288bf6f6bceb6`.
- `device`: [ADDENDUM 4. Root cause ② device-proven GONE: whole PE\_init\_iokit window passed, first entry into bsd\_init at label 04 MAC policy init: OSLog stream/log queues \(108x32768=3538944\)/firehose, &\#123;trap\_telemetry&\#125;, BANK subsystem, mig\_table\_max\_displ=90 mach\_kobj\_count=381, serial KDP, IONVRAM CHRP parse \(bankSize 0x2000/bankCount 1\), vm swap threads, then 'calling mpo\_policy\_init for AppleImage4' + 'Security policy loaded: AppleImage4 hooks' + 'AppleImage4: no legacy blob present' + 'magazine\[pdmg\]: failed to read nonce slot data: 2' \(last saved log line\); DIRECT panic 'non-sensical crypto hash method:' with EMPTY %s = the /chosen property is absent \(no abort/esr row: live-ESR second line prints only for exception panics\). A1 fully achieved. Photo evidence/raw/R2\_V5\_PLAIN\_PANIC\_2026-12-28.jpeg sha 0e95e2eaf2651ff6b693b9ee7063f585b9700a677dd66b995920c3b906db41ea; every interpreted line string-audited against the booted image; first-pass transcription errors archived as NEGATIVE\_RESULTS entry 18.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>F12 one-time boot-menu -&gt; USB -&gt; UniXNU menu -&gt; xnu [plain] entry (bundle v5 esp-2026-12-27d, 2026-12-28, first board session on the migrated host; USB on-disk files verified 8/8 vs manifest before boot)</code>. Revision: `86ebf03458c10e50852280b04ab348fac48566d8`.
- `device`: [ADDENDUM 5. Root cause ③ device-proven GONE: stage 04 crossed, first reach of yoga label 09 BSD entry \(bsd\_init body; Kext-load dependency/duplicate-class lines for IOSkywalkFamily/IOStorageFamily on screen = modern-XNU built-in reality, not a new fault\). New panic = Kernel instruction fetch abort, pc=far=0xfffffff00f14c024, esr 0x8600000f \(instruction abort EL1, level-3 permission\), lr 0xfffffff00c3260d8 = NativeAES::MetaClass::alloc+0x34, x1=NativeAES::gMetaClass exact; root cause ④ closed host-side \(ld64 branch veneer for the extern-absolute C2 pin, island swallowed by \_\_LINKEDIT growth in the prelink merge; u64 appears 0 times in the file\); binder switched to jump thunks for branch-referenced pins; bundle v7 \(kernel 36e7c6a7...\) packed and host-verified \(0 NativeAES dangling sites\). Photo evidence/raw/R2\_V6\_PLAIN\_PANIC\_2026-12-28.jpeg sha 359cd8ed4989b358473801c1801a8b04bc8c73fb00dfa1f65025f71d9080f5d8 \(left+right overlapping crops for the hex tails; line-level membership audit clean\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>F12 -&gt; USB -&gt; UniXNU menu -&gt; xnu [plain] (bundle v6 esp-2026-12-28, 2026-12-28; USB on-disk 8/8 manifest-verified before boot)</code>. Revision: `878bbe4088b8472fab07185ceda2b88860c7644f`.
- `host`: [Bundle v7: kernel 36e7c6a7e65157781fdbf29fa6c62859110c1e549a6eefb66f56a78f574aa5ca \(both variants, binder thunks in\), ADT pair 5cefa163/3669a66d \(crypto-hash-method kept; random-seed rotated by design\), EFI/blob/toml unchanged. Whole-image B/BL hazard scan re-run: NativeAES dangling sites 0 \(was 6\); the 6 call sites bl to thunks 0xc3282e0/0xc3282f4 whose movz/movk chain decodes to exactly 0xfffffff00a9d4024/0xfffffff00a9d4094; nm shows both the thunk S symbols and the fragment T symbols. Remaining known: 7 com.apple.kec.Libm swallowed-veneer sites inside Apple fragments \(latent, upstream\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/docs/R2_KERNEL_RUNBOOK.md)
  Command: <code>./unixnu build kernel -D ../Macos (PATH incl. tools-bin; binder now emits BRANCH26-pin jump thunks), then scripts/build-acer-sfa14-11-esp.py --kernel .../kernel.macho --initrd .../esp-2026-12-28/.../scratch-data.img --output-dir .../esp-2026-12-28b --dtc tools-bin/dtc (2026-12-28, python 3.12.16 clean env)</code>. Revision: `dc1eabeb3e75345349a8272f6847925656219392`.
- `device`: [ADDENDUM 6. Root cause ④ device-proven GONE: NO panic at all on this round; boot ran deep into bsd \(IOReport tick stamps \~8.5e8\) and terminated in the EXPECTED mountroot wait storm: OSMetaClass duplicate-class collision \(IOBlockStorageDevice vs embedded kext \_\_kernel\_\_, return 0xdc00400a\) cascading apfs/AppleARMPlatform/IOUSBHostFamily/IOUSBMassStorageDriver load failures \(0xdc000017/0xdc000015\), then 'Waiting on &lt;dict IOProviderClass=IOMedia, Content=Apple\_HFS...&gt;' root-match wait \(\[plain\] has no PackedRAMDisk = expected pre-A2 terminal state\). Every screen line template-audited against the booted 36e7c6a7 image; v6 code-family misread \(0x8e...\) corrected in the addendum. Photo evidence/raw/R2\_V7\_PLAIN\_END\_2026-12-28.jpeg sha 51ad8bcf7610d49fecd7597db93bc9c4e42bc34e7683dec348a88159f91d8d22 \(7 full-width crops\).](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>F12 -&gt; USB -&gt; xnu [plain] (bundle v7 esp-2026-12-28b, 2026-12-28; USB on-disk 8/8 manifest-verified before boot)</code>. Revision: `dc1eabeb3e75345349a8272f6847925656219392`.
- `device`: [ADDENDUM 7: A2/D4 CLOSED ON DEVICE. Screen line \(full-width bands + 2x left/right zoom with overlap seam\): NRB seed\_sha256=7028d78a01fcd65ac4b7d22e18313136be67d2d2914ef3e7f7565ed6e9dd43ab bytes=33554432 sparse=1 resident=29556736 released=&lt;garbage&gt; == host value computed from the bundle's scratch-data.img, 64/64 chars \(bytes=32 MiB logical; resident=7216 pages, S2b page-count family\). released garbage = instrumentation patch varargs bug \(uint32\_t global printed via %llu; true value 0\) - fixed on disk \(uint32 + %u, dry-run clean\), effective next build, identity fields unaffected. New facts: nvram write boot-picker-bringup-reason size 18 proves the IOSetRecoveryBoot\(BSD\_BOOTFAIL\_MEDIA\_MISSING\) branch at the 60 s root timeout; full-res final code family 0xdc00400a/0xdc008015/0xdc008017/0xdc000015; three thumbnail-only misreads invalidated by the band audit \(0x8e... prefix, a nonexistent second Apple\_EXT2 Waiting line, resident=229376\). Interpretation: NativeRamBlock start\(\) COMPLETED with the packed seed; root still unmounted because media publication above it \(IOBlockStorageDriver/IOMedia runtime bootstrap\) collides with embedded classes - O1-O4 question reframed: the seed disk is ALIVE in-kernel, what is missing is the storage-stack layer above it. Photos evidence/raw/R2\_V8\_SEED\_END\_2026-12-28.jpg sha 131bfa07d0a3d14c583381b04882df427e0c53ee981b077bbb83071c26b5ba01 \(8192x6144, hashed BEFORE analysis\) + evidence/raw/R2\_V7\_SEED\_MENU\_2026-12-28.jpg sha 340cf5c7b93101a0374392bc72b20d0a3a4f4a81fa9856c67cafdbec51756db3.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>F12 -&gt; USB -&gt; UniXNU menu -&gt; seed entry (bundle v8 esp-2026-12-28c, kernel ada63a90, toml ceac3981 with nrb-identity=1 on seed only; USB on-disk 8/8 manifest-verified before boot)</code>. Revision: `e306d905ecbe79b04b644e9ce71e4c40ab6bb10e`.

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
- R2 kernel-screen channel \(device, 2026-12-27\): vc-text renders \~30 rows and the panic dump reliably reaches the header + first register lines but DIES mid-format \(after the x16-x19 line, \~3 rows free at the bottom\) - no backtrace, no esr/far from the memory copy. Countermeasure shipped: native-panic-live-esr.patch prints live-MRS ESR\_EL1/FAR\_EL1/SPSR\_EL1/SP inside the abort message itself. Photo lesson extended: two adjacent zone\_init range columns were mis-transcribed as a '17-entry panic call stack' - always crop/zoom on the host and cross-check strings against the image before interpreting a screen.
- String membership of every photographed line against the 142 MB image \(host grep\) is the discriminator for screen attribution: 'BANK subsystem is initialized' \(not AMFI/ATM\), 'Unable to find vm tag %s for btlog', 'Serial requested, consistent debug disabled...' are ours; 'ApplePMGR/coreready/ASID pool' OCR phantoms are not - and P1/P2 still belong to the SAME boot \(line continuity P2-tail = panic-screen head\).
- Live-ESR instrument paid off on its first device round \(v3\): the abort line's second row gave ESR 0x96000006 \(level-2 permission fault\), far 0xfffffff006ae52e0, sp with saved-state = sp+0x360 \(frame VALID\). Host attribution then closed the whole chain: pc = OSMetaClass::postModLoad+0x350 \(bytes 0xf9400b9c = ldr x28,\[x28,\#0x10\]\); far = pinned gMetaClass+0x10; the pinned u64 occurs exactly 3x in the image and its A-symbol is the ONLY file symbol below the vm=fileoff+0x7004000 floor. Recurrence warning for photo transcription: 0/8 and IO/01 confusions produced three wrong readings in two rounds \(skmem island, corrupt frame, 17-frame stack\) - every hex run must be host-verified against image bytes before interpretation.
- Original-kernelcache symtab forensics recipe \(host\): both the Apple kc and the kit fileset embed per-kext stub Mach-Os at the LC\_FILESET\_ENTRY offset \(Apple stores a vm there, the kit a file offset - entry\_id position differs too: cmd+32 vs cmd+24\); the AES stub's LC\_SYMTAB points into the shared \_\_LINKEDIT with 524 nlist entries defining every IOAESAccelerator method \(n\_type 0xf/0xe - filter only undefined/stab out, do not require N\_SECT\). This made the 22 bindings directly derivable and gave the uniform fragment vm delta 0x1f000000000.
- Fileset symbolization recipe \(host, scripts/symbolize-fileset.py\): collect nlists from EVERY fileset-entry LC\_SYMTAB \(outer header has none\), map entry fields vm-&gt;file \(kit entries store vm addresses too: subtract image base 0xfffffff007004000\), sort once, bisect. v4 decode: pc 0xfffffff00c1fd84c = IODTGetICellCounts+0x34, lr \(PAC-stripped: only low bits trustworthy, e.g. 0xb489bd300c1faea8 -&gt; 0xfffffff00c1faea8\) = IODTMapInterruptsSharing+0x3f8 \(static IODTMapOneInterrupt inlined\); capstone over bytes carved at vm-0x7004000 confirmed the fault insn ldr x16,\[x0\] with x0=NULL and matched dump x8=adrp target gIODTInterruptCellKey page. Dump-register cross-check \(x0/x8\) closes attribution without guessing.
- OCR phantom discipline extended \(v4 photo\): 'IOKit: root domain: 0 map 382 entries and 12 nodes left' is actually 'VM bootstrap done: %d maps, %d entries and %d nodes left' \(the template's own numbers 0/382/12 match\); 'clockspeed/batching quantum' = 'timeslicing/background quantum'. Three photographed lines \('IO8234: IOInit done', 'IOKit: 3300 addpower-wlth timers', 'AM bootstrap time init'\) have NO template in the image -&gt; recorded as unresolved phantoms and excluded from boot facts. Number-collision between template format args and photographed values is a strong attribution signal.

### Completion criteria {#diagnostics-completion}

- A repeatable one-boot diagnostic ladder with in-boot two-side hash closure.

### Current limits {#diagnostics-limits}

- Serial console \(QUP SE / DBG2 path\) never tested under our control; GOP text is the current console. Kernel panic output is truncated after \~13 lines past the abort header; the instrumented two-line header is proven to reach the screen.

### Next action {#diagnostics-next_action}

- v4 device round: confirm the postModLoad site is passed \(that itself is the binding fix's device proof\); consider serial/DBG2 console experiments once PE\_init\_iokit is behind us.

### Evidence {#diagnostics-evidence}

- `device`: [Full success ladder photographed and hashed; seeds read back and matched host computation.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/raw/S2B_R1A_success_2026-12-27.jpg)
  Command: <code>docs/S2B_RUNBOOK.md (rounds 25-37 photo chain)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `source`: [17 negative-result entries in target/method/observation/boundary/retest format, incl. shell-dialect and tooling traps.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/docs/NEGATIVE_RESULTS.md)
- `host`: [photo -&gt; transfer -&gt; hash -&gt; independent parse pipeline exercised every round; seeds matched cross-side.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/docs/S2B_RUNBOOK.md)
  Command: <code>shasum -a 256 evidence/raw/S2B_*.jpg &amp;&amp; probe validate/identity/handoff on returned artifacts (2026-12-26/27 rounds)</code>. Revision: `f7b4c8f4e20d0f6ca98afa613b1539d83c951e4d`.
- `device`: [Kernel screens join the photo ladder; boot window pinned to PE\_init\_iokit by boot-stage string + bsd\_init ordering; two false models \(skmem trigger, foreign-image\) recorded as negative results with retest paths.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>R2 [plain] boot photo chain (menu/P1/P2/panic) + per-line string-membership audit against the booted image (2026-12-27)</code>. Revision: `0a55ec5726d81ff39e4e041e79832aeceeefa827`.
- `host`: [Fileset forensics recipe established: Apple kc vs kit fileset differ in entry layout \(vm-valued entry field + entry\_id at cmd+32 vs file offset + cmd+24\); the AES stub LC\_SYMTAB \(524 nlist in the shared \_\_LINKEDIT\) defines all 22 bound names \(n\_type 0xf/0xe, filter must keep them\); AES \_\_TEXT\_EXEC fragment byte-identical between original kc and our fileset; uniform fragment vm delta 0x1f000000000 \(corrects the 0x11000000000 arithmetic slip from working notes\); gMetaClass orig 0xfffffe000cc205c0 + delta = the independently host-found S symbol.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>python3 scripts/analyze-aes-fileset-symbols.py + scripts/compare-aes-fragments.py on out/ipsw/26C5035r/kernelcache.decompressed and the bundle v3 image (2026-12-27)</code>. Revision: `c1fadda25c5eca64a8eea7477b8b6f018836ad92`.
- `host`: [v4 site fully attributed without guessing: 215,908 fileset symbols collected \(entry fields are vm even in the kit layout\); pc=IODTGetICellCounts+0x34 fault insn ldr x16,\[x0\] \(x0=NULL this\), preceded by adrp x8=0xfffffff00c98a000 + ldr x1,\[x8,\#0x310\]=gIODTInterruptCellKey - dump x0/x8 match; lr PAC-stripped = caller IODTMapInterruptsSharing+0x3f8 \(static IODTMapOneInterrupt inlined\); photo number-collision re-attributed 'IOKit: root domain 0/382/12' to the real template 'VM bootstrap done: %d maps, %d entries and %d nodes left'; three unmatched photographed lines recorded as phantoms.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/d17f326a934db5907aa2ccbb3fb8645e6b093be2/evidence/build/r2-plain-panic-analysis-2026-12-27.md)
  Command: <code>python3 scripts/symbolize-fileset.py &lt;bundle v4 image&gt; &lt;pc/lr/x12&gt; + carve(bytes at vm-0x7004000)+capstone decode + sips crop re-read of the v4 photo (2026-12-27)</code>. Revision: `86ebf03458c10e50852280b04ab348fac48566d8`.

</div>
