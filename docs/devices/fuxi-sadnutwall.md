# Xiaomi 13 \(SadNutWall\)

[SadNutWall/UniXNU-fuxi](https://github.com/SadNutWall/UniXNU-fuxi)

<div v-pre>

Xiaomi 13 \(fuxi, SM8550\) running iOS 27.0.1 \(24A446, V57AP\) arm64e with 16 KiB CPU / 4 KiB GPU hybrid paging, NativeMetal, locked 120 Hz DPU 9.0 UBWC 4.0 scanout, pure-kernel audio/haptics/camera/sensors/baseband, QcomIris decode+encode, and AppleAuthStore.

Source record: [porting.toml](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/porting.toml), `16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1`.

This page is generated from the device record.

| Area | Status |
| --- | --- |
| [Configuration](#configuration) | `implemented` |
| [Firmware and boot](#firmware) | `implemented` |
| [CPU and interrupts](#cpu) | `implemented` |
| [Memory and DMA](#memory) | `implemented` |
| [Storage and root](#storage) | `implemented` |
| [Display](#display) | `implemented` |
| [Input](#input) | `implemented` |
| [GPU](#gpu) | `implemented` |
| [Network](#network) | `implemented` |
| [Audio](#audio) | `implemented` |
| [Power](#power) | `implemented` |
| [Image assembly](#packaging) | `implemented` |
| [Diagnostics](#diagnostics) | `implemented` |
| [camera](#camera) | `implemented` |
| [sensors](#sensors) | `implemented` |
| [baseband](#baseband) | `implemented` |

## Configuration {#configuration}

`implemented`

Components: `ArmDTPlatform`, `ArmCpu`, `SoftwareAES`, `XnuPrelink`, `DarwinBoot`.

### Hardware and dependencies {#configuration-inputs}

- SM8550 SoC feed pinned to UniXNU/UniXNU-sm8550-common, V57AP iOS 27.0.1 \(24A446\) OS profile, and 16 pinned UniXNU/\* driver submodules.

### Configuration {#configuration-configuration}

- schema\_version = 2; \[arch\] page\_size = 16384; CONFIG\_XNU\_ARM64\_16K\_PAGES=y; CONFIG\_XNU\_NATIVE\_CS\_HASH\_CACHE=n; \[payload.runtime\] gpu\_backend = 'native', data\_gib = 195, skip\_setup = true.

### Procedure {#configuration-procedure}

- Run python3 scripts/pre-push-check.py to validate configs, boot-args length \(&lt;1000 B\), manifests, scripts, DTS, and host tests.
- Run .github/workflows/package.yml on macos-26 to build kernel, UEFI, payload, and boot.img.

### Development findings {#configuration-findings}

- Migrated board.toml, configs/fuxi\_defconfig, os-profiles/ios-27.0.1-24A446-v57ap/profile.toml, feeds.toml, .gitmodules, and .github/workflows/&\#123;package,symbolicate&\#125;.yml to 100% UniXNU/\* repositories, 16 KiB CPU + 4 KiB GPU hybrid paging, NativeMetal, locked 120 Hz display, pure-kernel drivers, and OOBE-skipping persistent Data.
- Moved always-on SM8550 parity switches \(board-clock=7, sheng-video=1, thermal=1, cpufreq-boost=1, platform-sleep=1, gpu-owned-coherent=1, vmm-hide, disable-jobs\) into package/BootWatchdogPolicy.c PE\_builtin\_boot\_args\[\] while keeping board.toml kernel\_args under 1000 bytes.
- Restored the missing pexpert/gen/bootargs.c PE\_builtin\_boot\_args fallback hunk in fuxi-ios27-bringup.patch and added fuxi-owner-skip-launch-constraints.patch \(no-lc=1\) to patches/xnu/series; verified full iOS 27.0.1 SpringBoard Home Screen, Liquid Glass, TSENS thermal \(47-80 C\), GPU DCVS \(680 MHz, 6192 jobs\), touch, and OLED dimming on Xiaomi 13 hardware.
- Configured V57AP ADT properties for /chosen, /product/audio \(acoustic-id=8023\), /product/haptics \(closed-loop=1\), /product/camera, and /baseband \(mav23\).
- Updated .github/workflows/package.yml to pin uefi-fuxi@979056a2c273549ba3bb467cf479e942b99b6055 and run on the self-hosted unixnu-32g runner with 128-thread resilient IPSW prefetch, persistent local caches \(/Users/unixnu/unixnu-cache/&\#123;out,ipsw,firmware,apple-auth-deps,nativemetal-target,uefi-build,ath12k-deps,iris-deps&\#125;\), one-time firmware/data-seed bootstrap, and CA bundle export.

### Completion criteria {#configuration-completion}

- All UniXNU/\* source pins resolve, kernel\_args &lt; 1000 B, pre-push checks pass, and macos-26 CI run 51335587900 passed.

### Current limits {#configuration-limits}

- Device-specific unique\_chip\_id defaults to 00000001 with aks-data-identity=2; override via UNIXNU\_UNIQUE\_CHIP\_ID for custom MAC addresses.

### Next action {#configuration-next_action}

- Run full macos-26 CI build and verify on Xiaomi 13 12+256GB hardware.

### Evidence {#configuration-evidence}

- `source`: [16K/4K hybrid, NativeMetal, locked 120 Hz, LUN 0 userdata, and zero-config HyperOS firmware extraction configured in board.toml.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/board.toml)

## Firmware and boot {#firmware}

`implemented`

Components: `Sm8550Platform`.

### Hardware and dependencies {#firmware-inputs}

- Official Xiaomi 13 HyperOS fastboot archive OS3.0.310.0.WMCCNXM \(8,392,539,293 B\) and UniXNU/uefi-fuxi \(FUXI\_RAM\_GB=12, Android boot header v4\).

### Configuration {#firmware-configuration}

- \[firmware.image\] declares official ROM URL and byte size; \[firmware\] preflight runs download-fuxi-firmware.py, extract-fuxi-firmware.py --delete-archive, and build-fuxi-dtb.py.

### Procedure {#firmware-procedure}

- Run scripts/download-fuxi-firmware.py and scripts/extract-fuxi-firmware.py --delete-archive to extract a740\_zap.mbn, a740\_sqe.fw, gmu\_gen70200.bin, vpu30\_4v.mbn, WCN7850 Wi-Fi/BT firmware, and sensors-pack.bin.
- Run scripts/build-fuxi-dtb.py to compile dts/fuxi.dts with sm8550.dtsi.

### Development findings {#firmware-findings}

- Implemented zero-config HyperOS OS3.0.310.0.WMCCNXM streaming extraction \(scripts/download-fuxi-firmware.py and scripts/extract-fuxi-firmware.py\) with SHA-256 verification and automatic cleanup of the .tgz and super.img after extracting &lt;25 MiB of required blobs.
- Pinned UniXNU/uefi-fuxi@979056a2c273549ba3bb467cf479e942b99b6055 with BootShim/InPlace.S \(text\_off=0, flags=0xa, FD\_CHECKSUM, append\_dtb=false\) and embedded UEFI-chunked ramdisk within the 192 MiB boot.img budget \(max\_image\_bytes = 201326592\).
- Updated scripts/download-fuxi-firmware.py to use progress-based stall timeouts \(45 s stall / 300 s range cap, 8 retries\) for reliable slow-link range downloads.

### Completion criteria {#firmware-completion}

- All firmware manifests validate, dts/fuxi.dts compiles cleanly with dtc, and UEFI boot.img fits within 192 MiB.

### Current limits {#firmware-limits}

- First CI run downloads the official HyperOS ROM once before caching the small extracted firmware directory.

### Next action {#firmware-next_action}

- Verify firmware extraction and cache reuse in macos-26 CI.

### Evidence {#firmware-evidence}

- `source`: [Zero-config HyperOS OS3.0.310.0.WMCCNXM firmware and sensor-pack extractor implemented.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/scripts/extract-fuxi-firmware.py)

## CPU and interrupts {#cpu}

`implemented`

### Hardware and dependencies {#cpu-inputs}

- SM8550 8-core EPSS three-domain DVFS, L3/LPDDR5X BCM scaling, Edge scheduler, and 24 MHz virtual timebase.

### Configuration {#cpu-configuration}

- smp=1, armcpu-spi-ipi=1, armcpu-self-ipi=1, armcpu-edge=1, cpufreq=4, cpufreq-boost=1, timebase-hz=24000000, timebase-user=1.

### Procedure {#cpu-procedure}

- Compile CpuFreqProbe.cpp + CpuFreqSnapshot.h with MiCode kalama-thermal.dtsi / SM8550 ThermalPolicy.h \(95 C boost ceiling\) and validate CPU/GPU/DDR/xo-therm curves with thermal\_policy\_host and thermallevel\_host.

### Development findings {#cpu-findings}

- Aligned CPU frequency scaling, Edge cluster scheduling, CCIDX cache geometry, and PSCI idle hooks \(fuxi-cpu-sched-ccidx.patch, fuxi-psci-idle.patch\) with SM8550 16 KiB kernel parity.
- Added a 200 ms bounded timeout in reclaimMemBcmInFlight\(\) \(CpuFreqProbe.cpp\) so a stalled memBcm TCS transaction releases sm8550\_apps\_smmu\_lock instead of deadlocking AudioProbe, ModemProbe, BluetoothProbe, and VideoProbe; logged memT timeouts/in-flight state.
- Synced CpuFreqProbe.cpp and CpuFreqSnapshot.h with UniXNU-sheng \(gMemBcmLock, ACV=8 only at tier&gt;=2, dynamic L3, sheng\_sched\_low\_power, render/game-knee/anti-LMh, quiesceForSleep\), pinned drivers/ArmCpu@cec5600, preserved fuxi 200 ms TCS timeout reclaim and fuxi\_cpufreq\_display\_power/wake, defaulted cpufreq-panel-off-park=0 on iOS, and aligned ThermalPolicy/ThermalLevel/ThermalProbe strictly to MiCode kalama-thermal.dtsi \(DDR 90/5 C unconditional BCM cap, stateful xo-therm 78/8 &amp; 80/10 C folded into ThermalLevel, removed modem CPU/GPU clamp, restored SM8550 silicon trips, GpuDcvsPolicy.h 95/5 C single source of truth; PR \#10\).

### Completion criteria {#cpu-completion}

- All 8 cores boot under SMP with dynamic EPSS DVFS, 24 MHz virtual timebase, and MiCode-aligned CPU/GPU/DDR thermal policy.

### Current limits {#cpu-limits}

- Panel-off PSCI core parking defaults off \(cpufreq-panel-off-park=0\) on iOS until on-device standby wake is qualified.

### Next action {#cpu-next_action}

- Benchmark sustained 120 Hz UI and multi-core thermal behavior on device.

### Evidence {#cpu-evidence}

- `source`: [SM8550 3-domain EPSS DVFS and L3/LPDDR5X BCM scaling wired with fuxi handheld thermal policy.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/package/CpuFreqProbe.cpp)

## Memory and DMA {#memory}

`implemented`

Components: `ArmSmmu4K`.

### Hardware and dependencies {#memory-inputs}

- 12 GiB LPDDR5X DRAM window \(8 GiB owned\_memory\_size = 0x200000000\), 16 KiB CPU page tables, 4 KiB Adreno GPU SMMU stage-1 tables, and Apps SMMU bypass/contexts.

### Configuration {#memory-configuration}

- \[arch\] page\_size = 16384, owned\_memory\_excluded\_ranges = 64, owned\_memory\_outside\_ranges = 64, owned\_memory\_outside\_reserved = \['0xd0000000:0x70000'\], loader\_inputs = true, vm\_compression\_limit = 163840, kernel\_stack\_pages = 2.

### Procedure {#memory-procedure}

- Compile dts/fuxi.dts against UniXNU-sm8550-common/dts/sm8550.dtsi and verify ArmSmmu4K + GPU SMMU tables in prelink.

### Development findings {#memory-findings}

- Migrated fuxi to 16 KiB CPU + 4 KiB GPU hybrid paging with 64 excluded/outside memory slots and loader\_inputs=true matching SM8550 parity, removing obsolete 4K-only bootstrap-table hacks.
- Preserved 8 GiB arm64 shared region sizing \(fuxi-shared-region-size.patch\) for V57AP 24A446 dyld\_shared\_cache\_arm64e.
- Synced AppsSmmuLock.h to UniXNU-sheng weak\_import null-guarded parity.

### Completion criteria {#memory-completion}

- 16K CPU kernel and 4K GPU SMMU page tables coexist cleanly with full 8+ GiB memory adoption.

### Current limits {#memory-limits}

- GPU SMMU continues to use 4 KiB stage-1 mappings for Adreno 740 hardware compatibility.

### Next action {#memory-next_action}

- Verify live 16K/4K hybrid boot and memory pressure metrics on 12 GB Xiaomi 13.

### Evidence {#memory-evidence}

- `source`: [Xiaomi 13 SM8550 board device tree with memory map, SMMU streams, and peripheral bindings.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/dts/fuxi.dts)

## Storage and root {#storage}

`implemented`

Components: `ShengUfs`, `RamBlock`, `VerifiedRoot`, `VirtioMmioBlock`.

### Hardware and dependencies {#storage-inputs}

- SM8550 UFSHC \(0x1d84000\) LUN 0 userdata partition on 12+256GB Xiaomi 13 \(LBA 3110976..62165000, 4096 B/LBA\).

### Configuration {#storage-configuration}

- drivers/ShengUfs pinned to UniXNU/ShengUfs@d9cdb02c; native-source-storage=1, native-ufs-root=1, data-persist=2, owner-staged-apps=1, owner-dataprotect=1; 195 GiB persistent APFS Data with skip\_setup=true.

### Procedure {#storage-procedure}

- Generate userdata-root-sparse.img for LUN 0 userdata and packed 195 GiB --skip-setup data.dbr seed.

### Development findings {#storage-findings}

- Switched storage to upstream UniXNU/ShengUfs targeting 12+256GB LUN 0 userdata directly \(removed custom partition-name fork\) and enabled OOBE-skipping 195 GiB persistent APFS Data.

### Completion criteria {#storage-completion}

- Verified OS/SystemOS root mount and persistent 195 GiB Data volume resume cleanly across reboots with OOBE skipped.

### Current limits {#storage-limits}

- Flashing userdata-root-sparse.img replaces Android userdata on LUN 0 unless dual-boot partitioned.

### Next action {#storage-next_action}

- Confirm first-boot OOBE skip and persistent Data resume on 12+256GB hardware.

### Evidence {#storage-evidence}

- `source`: [LUN 0 userdata geometry \(3110976..62165000\) and upstream ShengUfs wired.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/board.toml)

## Display {#display}

`implemented`

Components: `GopFramebuffer`, `AppleKeyStoreState`.

### Hardware and dependencies {#display-inputs}

- Samsung E6 1080x2400 single-DSI DSC command-mode OLED panel, SM8550 DPU 9.0 \(4-layer SmartDMA v2.5 + VIG0 QSEED4 + UBWC 4.0 + HW TE VBlank\), V57AP IOMobileFramebufferLegacy ABI, and AppleKeyStoreState.

### Configuration {#display-configuration}

- vsync=120, vsync-fixed=1, dpu-scanout=2, dpu-ubwc=2, dpu-vblank=1, dpu-layers=4 \(driver default\), ca-triple-buffer=1, fb-gpu=1, fb-bgra=1, fb-half=2, backlight=1, aks=1, aks-sls=3, aks-data-identity=2, aks-keybag=1.

### Procedure {#display-procedure}

- Build NativeLegacyDisplay via drivers/GopFramebuffer and register QcomDsiDcsDisplay locked-120Hz 4-layer DPU 9.0 backend in build-fuxi-touch-hid-27.py.

### Development findings {#display-findings}

- Integrated pure-kernel UniXNU/QcomDsiDcsDisplay for locked 120 Hz Samsung E6 OLED scanout \(ProMotion disabled, zero 60 Hz fallback\), DPU 9.0 UBWC 4.0 + QSEED4 scaling, hardware TE VBlank, and OLED brightness control.
- Removed legacy 550-line GopFramebuffer source patching in build-fuxi-legacy-display-27.py, synced KeyStoreProbe.cpp + AksDiagExport.h to full AKS SLS/data-identity/keybag parity, and switched LegacyDisplayProbe.cpp to extern native\_legacy\_panel\_off matching NativeLegacyDisplay.late.o.
- Deferred INTF\_1 TEAR\_CHECK reprogramming until vblank arm and preserved UEFI cont\_splash TEAR\_CHECK registers when already enabled \(UniXNU/QcomDsiDcsDisplay\#1, fe579183\), eliminating CTL\_0 flush latch stalls \(2013/2013 latches, avg 5.18 ms, late=0\).
- Added backboardd to PE\_builtin\_boot\_args vmm-hide so QuartzCore emits 8-bit BGRA instead of half-float RGhA for zero-copy DPU 9.0 direct scanout, and exported read-only hw.unixnu\_dpu\_ubwc\_scanout in BootDiagExport.c \(+ kern\_newsysctl.c allowlist\) for NativeMetal UBWC 4.0.
- Updated fuxiDisplayDiagThread and native\_hid\_input\_requested to count native\_legacy\_direct\[0\] alongside native\_legacy\_transfer\_calls so DPU9 zero-copy direct scanout does not trigger the t=45s text-console takeover or stall HID auto-home gating; hardware fx\_t3 verified UBWC 4.0 zero-copy \(4465/4492 frames, 0 errors, avg latch 5.34 ms, late=0\).
- Added startAudioPd sub-stage/status and modem/GNSS/xigua/sdx70 boot telemetry to fuxiStallDiagThread in LegacyDisplayProbe.cpp and bumped drivers/QcomDsiDcsDisplay to 117e1ed \(UniXNU/QcomDsiDcsDisplay\#2 default-enabled dpu-vblank/scanout/ubwc/backlight\).
- Synced GeniI2c.c/.h to full UniXNU-sheng buffered FIFO watermark transfer parity.
- Pinned drivers/GopFramebuffer@37ef1e2f \(GopFramebuffer\#23: 4-layer DPU frontend with MaxNumLayers=4, IOMFBDisableFlip=true, 64 MiB directPages, ValidatedPlan\[32\], hard -2 UBWC reject, 8-bpp RGhA bounds fix, cursor fast-path, NativeSandboxGrantProcess, v1 zero-regression\) and bumped drivers/QcomDsiDcsDisplay@fa7025fb \(QcomDsiDcsDisplay\#3: SM8550 DPU 9.0 SmartDMA v2.5 REC1, CTL\_LAYER\_EXT4 0x00b8, LM\_0 stages 3..10, VIG0 QoS, CSC10, QSEED4/SW\_PIX\_EXT, removed-pipe cleanup, UBWC 0x12c+0x138 W1C, 3-stage scanout-busy handoff, MiCode m3\_panel\_common.dtsi 8-cmd off &amp; smooth dimming, default 4-layer fuxi\) in PR \#13.

### Completion criteria {#display-completion}

- Locked 120 Hz DPU 9.0 UBWC 4.0 scanout, HW VBlank, OLED dimming, and AKS keybag initialize cleanly.

### Current limits {#display-limits}

- Panel runs strictly at locked 120 Hz without dynamic VRR/ProMotion switching.

### Next action {#display-next_action}

- Measure locked 120 Hz VBlank cadence and zero-tearing frame pacing on hardware.

### Evidence {#display-evidence}

- `source`: [16K-aligned V57AP LegacyDisplay, SoftwareAES, and AKS builder aligned with upstream GopFramebuffer.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/scripts/build-fuxi-legacy-display-27.py)

## Input {#input}

`implemented`

Components: `QcomGeniSpi`, `ShengHidInput`, `ShengNovatekTouch`.

### Hardware and dependencies {#input-inputs}

- ST FingerTip FTM5 SPI touchscreen \(QUP1 SE4\), PM8550/PM8550B power/volume buttons, and PM8550B HAP525\_HV LRA haptics wired to NativeIOA2ActuatorOps.

### Configuration {#input-configuration}

- offline-hid-input=1, offline-hid-home=1, fuxi-touch=4, touch-hid=1, buttons=1, haptics=1.

### Procedure {#input-procedure}

- Build ShengHidInput, FuxiFtsTouch, FuxiHidButtons, and QcomPmicHaptics inside build-fuxi-touch-hid-27.py with V57AP PAC vtable verification.

### Development findings {#input-findings}

- Migrated touch and haptics to dedicated UniXNU/FuxiFtsTouch and UniXNU/QcomPmicHaptics submodules, wiring PM8550B LRA directly to NativeIOA2Audio actuator callbacks and deleting legacy in-tree touch/haptics copies.
- Verified V57AP IOHIDDevice and IOHIDEventService PAC bindings including ambientLightSensorEvent \(0xfffffe000a0e53d8\).
- Updated native\_hid\_input\_requested in HidInputProbe.cpp to count native\_legacy\_direct\[0\] alongside native\_legacy\_transfer\_calls so DPU9 zero-copy direct scanout satisfies the &gt;= 2 frame HID readiness gate.
- Bumped drivers/FuxiFtsTouch to f79e121 \(UniXNU/FuxiFtsTouch\#1 default-enabled fuxi-touch=4 with boot-arg opt-out\).

### Completion criteria {#input-completion}

- 10-finger touch, tap-to-wake, hardware buttons, and closed-loop LRA haptics operate cleanly in kernel space.

### Current limits {#input-limits}

- ShengNovatekTouch is carried only as a catalog dependency of ShengHidInput; fuxi runs FuxiFtsTouch.

### Next action {#input-next_action}

- Verify FTM5 touch wake recovery and IOAudio2 closed-loop haptics on device.

### Evidence {#input-evidence}

- `source`: [Pure-kernel touch, HID buttons, and PM8550B LRA haptics integrated with V57AP PAC verification.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/scripts/build-fuxi-touch-hid-27.py)

## GPU {#gpu}

`implemented`

Components: `Adreno740`, `AdrenoFirmware`, `AdrenoPM4`, `NativeMetal`, `QcomIris`.

### Hardware and dependencies {#gpu-inputs}

- Adreno 740 GPU + GMU + Xiaomi production SecureBoot-signed a740\_zap.mbn, UniXNU/NativeMetal, and SM8550 VPU30 \(UniXNU/QcomIris\).

### Configuration {#gpu-configuration}

- gpu-power=9, gpu-metal=1, gpu-dcvs=1, gpu-addon=1, sheng-video=1 \(gpu-owned-coherent, gpu-ifpc, gpu-acd default ON in driver/probe\); QcomIris built with -DQCOM\_IRIS\_ENABLE\_ENCODER=1 -DQCOM\_IRIS\_HEAP\_TABLES=1.

### Procedure {#gpu-procedure}

- Build Adreno740 kits and V57AP AGXAccelerator; build NativeAdrenoMetal.bundle via UniXNU/NativeMetal \(--target ios27 --pagesize 16384\); build QcomIris with encoder and heap-table flags.

### Development findings {#gpu-findings}

- Deprecated and deleted legacy Vulkan-translation GPU scripts/patches, migrating 100% to UniXNU/NativeMetal with 16 KiB signing and opt-in --ios-air-cache.
- Upgraded GpuPowerProbe.cpp to full SM8550 DCVS, IFPC, and LLCC v4.1 parity \(GpuDcvsPolicy.h, GpuIfpc.h, GpuLlcc.h\).
- Pinned UniXNU/QcomIris@b42b99fd with hardware AV1/VP9/H.264/HEVC decode, H.264/HEVC encode, and heap tables enabled \(-DQCOM\_IRIS\_ENABLE\_ENCODER=1 -DQCOM\_IRIS\_HEAP\_TABLES=1\).
- Added sheng\_scm\_lock/unlock serialization around TrustZone SCM calls in VideoProbe.cpp and synced QcomScm.h with UniXNU-sheng \(QCOM\_SCM\_OWNER\_SIP, QCOM\_SCM\_OWNER\_TRUSTED\_OS, qcom\_scm\_fn\_call, qcom\_scm\_args4\).
- Restored non-coherent VPU3 cleanToPoc\(\) calls in VideoProbe.cpp \(\#6\), added AppsSmmuLock::ready\(\) + bounded RSC TCS IRQ polling in vote\(\), and added boot/periodic \[fuxi-video\] telemetry across VideoProbe, VideoToolboxProbe, and LegacyDisplayProbe.
- Pinned UniXNU/Adreno740@f7bcadd \(Adreno740\#41 default native\_adreno\_owned\_coherent=1\), fixed sticky 0x23b13 IFPC checks in GpuIfpc.h \(+ gpu\_ifpc\_host ASan+UBSan test\), wired early-boot serialized AOSS QMP &\#123;class: gpu, res: acd, val: 1&\#125; in AdspProbe.cpp/GpuPowerProbe.cpp with fail-closed ACD gate, defaulted gpu-ifpc/gpu-acd/gpu-owned-coherent ON, and enabled single-file packed NativeAdrenoMetal.bundle/air-cache.nmpack by default in build-fuxi-runtime.py and package.yml \(\#9\).

### Completion criteria {#gpu-completion}

- NativeMetal renders SpringBoard and apps on Adreno 740 with DCVS/IFPC/LLCC and QcomIris hardware decode+encode.

### Current limits {#gpu-limits}

- Offline iOS AIR shader precompilation \(air-cache.nmpack\) is cached across CI runs via native-metal-air-seed-ios27.

### Next action {#gpu-next_action}

- Validate NativeMetal rendering and QcomIris decode+encode pipelines on hardware.

### Evidence {#gpu-evidence}

- `source`: [QcomIris compiled with -DQCOM\_IRIS\_ENABLE\_ENCODER=1 -DQCOM\_IRIS\_HEAP\_TABLES=1 and verified with host ASan+UBSan tests.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/scripts/build-qcom-iris.py)

## Network {#network}

`implemented`

Components: `Ath12kWifi`, `QcaBluetooth`.

### Hardware and dependencies {#network-inputs}

- Qualcomm WCN7850 Wi-Fi 7 \(PCIe0 / MHI\) and QCA Bluetooth HCI \(QUP2 SE6 UART14\).

### Configuration {#network-configuration}

- wifi=5, awdl=1, bluetooth=1; 16 KiB signed Wi-Fi/BT userspace helpers and merged launchd cache.

### Procedure {#network-procedure}

- Compile Ath12kWifi \(-Oz\) and QcaBluetooth via build-fuxi-touch-hid-27.py and stage firmware/userspace via build-fuxi-runtime.py.

### Development findings {#network-findings}

- Pinned UniXNU/Ath12kWifi@aa9a1b02 and UniXNU/QcaBluetooth@2e10ce0c as git submodules and updated userspace builders to 16 KiB page signing.
- Synced WifiProbe.cpp with UniXNU-sheng MSI-wait pSleep\(\) and PCIe ASPM L1 control \(ShengPowerBus.h, wifi-aspm, native\_wifi\_aspm\), and implemented BluetoothProbe.cpp sleepQuiesceOnWorker/sleepResumeOnWorker/sheng\_bt\_sleep\_quiesce UART14 DMA quiesce.
- Verified wifi\_protocol\_host \(213 checks\), wifi\_state\_machine\_host \(205 checks\), and wifi\_awdl\_host \(42 checks\) under ASan+UBSan.

### Completion criteria {#network-completion}

- WCN7850 Wi-Fi, AWDL/AirDrop, and Bluetooth audio/HID pass host tests and stage into runtime addon.

### Current limits {#network-limits}

- Requires WCN7850 firmware blobs extracted from the official HyperOS ROM.

### Next action {#network-next_action}

- Verify Wi-Fi 5/6 GHz, AWDL, and Bluetooth audio stability on 16K kernel.

### Evidence {#network-evidence}

- `source`: [Ath12kWifi kernel compilation and Wi-Fi/AWDL host test suites pass.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/scripts/build-ath12k-wifi.py)

## Audio {#audio}

`implemented`

### Hardware and dependencies {#audio-inputs}

- SM8550 ADSP AudioReach, dual Cirrus Logic CS35L41 stereo amplifiers, WCD9385 codec/microphones, and V57AP IOAudio2Family ABI.

### Configuration {#audio-configuration}

- adsp=2, audio=12; NativeIOA2Audio compiled with --abi ios27-24A446-v57ap; QcomCs35l41Audio wired to ADSP/I2C/TDM and voice-call callbacks.

### Procedure {#audio-procedure}

- Compile NativeIOA2Audio, QcomCs35l41Audio, AdspProbe, and AudioProbe in build-fuxi-touch-hid-27.py with zero userspace CoreAudio HAL.

### Development findings {#audio-findings}

- Replaced legacy userspace CoreAudio HAL \(deleted hal/, build-audio-hal.py, fuxi-audio-hal-mount.patch, ShengAudioService.cpp\) with 100% pure-kernel UniXNU/NativeIOA2Audio + UniXNU/QcomCs35l41Audio.
- Wired QcomPmicHaptics into NativeIOA2ActuatorOps and synced QcomGlink with reconnect support shared by ADSP and MPSS.
- Pinned UniXNU/NativeIOA2Audio@5660b0ac with COLLECTION\_SLIDE \(0xfff0\) applied to V57AP IOAudio2Bindings thunks and vtable VA; hardware-verified Speaker startIO and LRA Actuator startIO on iOS 27.0.1.
- Added startAudioPd\(\) sub-stage tracking \(native\_audio\_stats\[10\]\), 30s bounded gRpcUp wait, and IOLog breadcrumbs after fx\_t3 showed AudioProbe stalled at stage=50 while fastrpcglink-apps-dsp was already up.
- Pinned UniXNU/QcomCs35l41Audio@8af0d9e \(QcomCs35l41Audio\#1\) verified against live Xiaomi 13 Tutu\_acdb\_cal.acdb / resourcemanager\_kalama\_mtp.xml / DTBO \(GPIO 68 earpiece switch, TDM-LPAIF-RX-SECONDARY 0x0700100E handset 0xB000016A/0x4120 &amp; speakerphone 0xB0000002/0x4433, CODEC\_DMA TX3 0x07001024, I2S&lt;-&gt;TDM 4x32 24b DAI switching, lock-protected cross-thread voice queue\) and wired thin AudioProbe.cpp glue \(PR \#8\).

### Completion criteria {#audio-completion}

- Pure-kernel IOAudio2Device playback, capture, voice routing, and closed-loop haptics operate without any userspace HAL.

### Current limits {#audio-limits}

- ADSP firmware is loaded from device UFS modem partition at runtime.

### Next action {#audio-next_action}

- Verify pure-kernel IOAudio2 speaker playback, mic capture, and voice call audio on Xiaomi 13.

### Evidence {#audio-evidence}

- `source`: [Pure-kernel NativeIOA2Audio + QcomCs35l41Audio + QcomPmicHaptics wiring complete.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/package/AudioProbe.cpp)

## Power {#power}

`implemented`

### Hardware and dependencies {#power-inputs}

- SM8550 TSENS v2, PMK8550 hardware RTC, PMK8550/PM8550/PM8550B ADC5 Gen3 10-channel board thermistors, ADSP PMIC GLINK single-cell battery telemetry, 67W MiPPS / 50W Qi wireless charging, and PSCI sleep/idle.

### Configuration {#power-configuration}

- thermal=1, thermal-ms=100, thermal-level=1, board-clock=7, platform-sleep=1.

### Procedure {#power-procedure}

- Compile BoardClock, ShengPowerPolicy, ShengScm, ShengBattery, ShengBattmgr, ThermalProbe, and FuxiSleep; run thermal\_policy\_host, thermallevel\_host, and battery\_snapshot\_host under ASan+UBSan.

### Development findings {#power-findings}

- Added full SM8550 parity: PMK8550 hardware RTC \(BoardClock\), unified PowerPolicy + ChargeThermal with all 10 Xiaomi 13 OS3.0.310.0 ADC5 Gen3 thermistors \(FuxiAdc5Therm.h\) and MiCode thermal limits \(3150 mV shutdown, 95 C SM8550 boost/GPU ceiling, 78/80 C xo-therm with 8/10 C hyst, 90/85 C DDR, 102/105 C modem-only, 108/110 C Gold, 110/112 C Silver\), and PSCI sleep/wake display standby restore \(FuxiSleep.cpp\).
- Paired sheng\_bt\_sleep\_resume\(\) on wake/cancel-sleep in FuxiSleep.cpp with sheng\_bt\_sleep\_quiesce\(\).
- Synced QcomScm.h with UniXNU-sheng QCOM\_SCM\_OWNER\_SIP/TRUSTED\_OS, qcom\_scm\_fn\_call, and qcom\_scm\_args4 helpers.
- Aligned ThermalPolicy.h, ThermalLevel.h/.cpp, and ThermalProbe.cpp strictly to MiCode kalama-thermal.dtsi / sm8550.dtsi \(PR \#10\): removed invented handheld CPU/GPU curves and duplicate GPU policy helpers, folded stateful pmk8550\_xo\_therm tier into ThermalLevel for both CPU and GPU, and verified thermal\_policy\_host and thermallevel\_host under ASan+UBSan.
- Aligned single-cell BP4G battery, 67W MiPPS, 50W Qi wireless, USB host guard, and ADC5 xo-therm strictly to live Xiaomi 13 OS3.0.310.0 qti\_battery\_charger.ko and MiCode \(PR \#12\): bumped QcomDwc3@7a21e1b4 \(USB host latch guard on SET\_UOR\) and QcomQshSensors@88f29fdc, fixed 50% SoC halving \(removed BmGauge2\* 0xa6/0xa7, BmSlaveAuthentic 0xa5, and 0xe4 dock collision\), fixed BmCharge mAh unit and prop 11 thermal\_fcc\_ua ceiling, removed sdp\_net\_discharge suppression on Mac USB SDP charging, added BC\_WLS\_STATUS\_GET \(0x34\) + XM\_PROP\_WLSCHARGE\_CONTROL\_LIMIT \(0x47\), fixed XM\_PROP\_PPS\_PTF \(0xde\) and PPS-gated ChargeHostRole, split 0x044 xo-therm from 0x146 cpu-therm with continuous awake polling + sleep/fault clear, and added charge\_auth\_host + fuxi\_adc5\_host ASan+UBSan suites.

### Completion criteria {#power-completion}

- RTC sync, ADC5 thermal telemetry, battery/charging policy, and PSCI sleep/wake pass host tests and build cleanly.

### Current limits {#power-limits}

- 67W wired and 50W Qi wireless charging envelopes throttle conservatively to preserve compact handheld thermals.

### Next action {#power-next_action}

- Validate sleep/wake power draw and ADC5 thermistor readings under charging load on device.

### Evidence {#power-evidence}

- `source`: [Xiaomi 13 10-channel ADC5 Gen3 thermistor table and MiCode thermal ceilings verified by host tests.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/package/FuxiAdc5Therm.h)

## Image assembly {#packaging}

`implemented`

### Hardware and dependencies {#packaging-inputs}

- Unified NGPUADD2 runtime addon \(NativeMetal, AppleAuthStore, QcomCellularAgent, Wi-Fi/BT userspace, AppSync, video/sensor firmware\), 16 KiB owner trust cache, 29 device XNU patches, and 195 GiB --skip-setup APFS Data seed.

### Configuration {#packaging-configuration}

- appsync=1, ios-auth-compat=1, ios-store-compat=1, unixnu-fp-pager=1; 16 KiB page signing throughout.

### Procedure {#packaging-procedure}

- Run scripts/package.sh --os ios-27.0.1-24A446-v57ap --uefi ../uefi-fuxi --edk2 ../uefi-fuxi/Mu\_Basecore.

### Development findings {#packaging-findings}

- Replaced ad-hoc Apple ID/HAL packaging scripts with unified scripts/build-fuxi-runtime.py powered by UniXNU/NativeMetal, UniXNU/AppleAuthStore \(including kernel FairPlayPager\), and UniXNU/QcomSdx70Baseband QcomCellularAgent.
- Verified all 126 XNU patches across arch \(90\), soc \(2\), os \(5\), and device \(29\) layers apply cleanly via git apply onto xnu-12377.121.6 with zero conflicts or duplicates.
- Added input-fingerprint runtime bundle caching \(runtime-cache.json\) to scripts/build-fuxi-runtime.py and verified first real Xiaomi 13 hardware boot reaches XNU 16 KiB hand-off \(TGran16=1, usable 0x272CFC000, pages=0x9c174\) using BootShim/InPlace.S \(scripts/repack-fuxi-inplace-boot.py, append\_dtb=false\).
- Excluded \!com.apple.iokit.IOAccessoryManager and \!com.apple.iokit.IOSerialFamily in profile.toml \(matching sheng exclusion pattern\) and removed their 6 baseline entries from prelink-regression.json after hardware boot hit IOSerialBSDClient unmapped stub 0xfffffff00a2b6c48.
- Wired PE\_builtin\_boot\_args fallback in pexpert/gen/bootargs.c and read-only hw.unixnu\_dpu\_ubwc\_scanout allowlist in kern\_newsysctl.c \(fuxi-ios27-bringup.patch\), removed duplicate fuxi-owner-skip-launch-constraints.patch \(already provided by UniXNU zzyc-owner-skip-launch-constraints.patch\), and gated AppSync SpringBoard overlay behind appsync-sb=1 \(default 0\) in fuxi-appsync-runtime.patch while keeping installd/helper/dylib active.
- Removed the one-shot /private/var/ngpu/ls-store-v3 marker skip in fuxi-staged-apps-union.patch \(\#5\) so com.apple.LaunchServices-\* is cleanly rebuilt on every boot \(matching UniXNU-sheng 506711b; ls-keep=1 opt-out\), permanently fixing Boot \#2+ staged app loss without recreating Data.
- Pinned UniXNU/AppleAuthStore@63e655a \(\#1: RW\_FPDEC\_BACKEND\_AUTO, disabled.plist-aware fairplayd XPC interpose, Music/MobileStore/Podcasts/atc/videosubscriptionsd/askpermissiond/Passwords roles\) and UniXNU/AppleKeyStoreState@2051df3 \(\#12: iOS 27 selectors 105 &amp; 57\), consolidated the 768 B vmm-hide default directly in fuxi-vmm-present-proc-filter.patch, re-enabled nearbyd/backupd/searchpartyd/maild/financed, and set /product/udid-version=2 \(\#7\).

### Completion criteria {#packaging-completion}

- Single NGPUADD2 addon, 16K owner trust cache, 195 GiB OOBE-skipped Data seed, payload.img, kernel.macho, and flashable 51.98 MiB boot-12gb.img built and verified green in CI run 51335587900.

### Current limits {#packaging-limits}

- Full arm64e kernel/prelink/APFS packaging requires a macOS host with Xcode and iPhoneOS SDK; on-device boot verification awaits hardware.

### Next action {#packaging-next_action}

- Flash boot-12gb.img and userdata-fuxi-256gb-ios27.0.1-sparse.img to Xiaomi 13 12+256GB hardware.

### Evidence {#packaging-evidence}

- `source`: [Unified 16K runtime addon builder with input-fingerprint cache for NativeMetal, AppleAuthStore, QcomCellularAgent, Wi-Fi/BT, AppSync, and firmware.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/scripts/build-fuxi-runtime.py)
- `host`: [Green macos-26 package CI \(b03fd85\): artifact images-ios-27.0.1-24A446-v57ap-16k-12gb \(183,328,409 B\), boot-12gb.img 54,501,376 B \(&lt;= 201,326,592 B\).](https://github.com/UniXNU/UniXNU-fuxi/actions/runs/51335587900)
  Command: <code>gh workflow run package.yml -R UniXNU/UniXNU-fuxi -f use_github_hosted=true -f ram=12gb -f init_data=true</code>. Revision: `b03fd856135d3cf05f6d5005af87ba1e35a71169`.

## Diagnostics {#diagnostics}

`implemented`

Components: `QcomDwc3`.

### Hardware and dependencies {#diagnostics-inputs}

- Qualcomm DWC3 USB Device + Host \(UniXNU/QcomDwc3\), BootWatchdogPolicy, fuxi-logdump, and host ASan+UBSan test suite.

### Configuration {#diagnostics-configuration}

- usb=1; pre-push-check.py enforces config, patch, script, DTS, host test, hygiene, and porting-record gates.

### Procedure {#diagnostics-procedure}

- Run python3 scripts/pre-push-check.py and inspect build-fuxi-usb-27.py --stage-only output.

### Development findings {#diagnostics-findings}

- Pinned UniXNU/QcomDwc3@61dec8a7 as a submodule, updated build-fuxi-usb-27.py staging anchors \(verified pass with --stage-only\), and removed legacy COM3 USB debug glue.
- Updated BootWatchdogPolicy.c with full SM8550 built-in switches including log=1, acm\_fastsim=1, exec-env=iconservicesagent:CI\_ENABLE\_MPS=0, ci-mps=0, and vmm-hide=...,backboardd while keeping cameracaptured, CommCenter, locationd, apsd, passd, and identityservicesd active; gated sheng macOS-only switches \(armcpu-edge, platform-sleep, thermal-level, board-clock\) under XNU\_TARGET\_OS\_OSX after overriding them to 0 resolved the \~27s Apple logo hang on fuxi iOS 27.
- Replaced stub package/BootLog.c with a persistent 1 MiB FXUFSLOG v2 UFS boot logger \(native\_ufs\_log\_open/write/sync, IOMallocAligned 64 KiB streaming chunks, IOLock serialization, IOSleep 2s loop, BASEPRI\_KERNEL priority, DPU/UBWC/format/AppSync/Wi-Fi telemetry header; verified rounds=49, errs=0 on hardware\) and added an immutable early-boot msgbuf snapshot at rel=256 plus direct\_flips, transfer\_calls, and diag\_heartbeat\[4\] header fields.
- Added startAudioPd\(\) sub-stage diagnostics \(native\_audio\_stats\[10\]\), CpuFreqProbe memBcm TCS 200 ms timeout telemetry, and fuxi-modem/GNSS/xigua periodic status output in LegacyDisplayProbe.cpp.
- Updated AdspProbe.cpp fuxiAdspLog\(\) to print gGlink.unknown\_names and per-client GLINK states unconditionally so sensor\_process crash text does not mask PMIC\_RTR\_ADSP\_APPS bring-up diagnostics.
- Added pre-push regression guards for PE\_builtin\_boot\_args, no duplicate fuxi-owner-skip-launch-constraints.patch, log=1/acm\_fastsim=1/CI\_ENABLE\_MPS=0/ci-mps=0/no-lc=1/gpu-owned-coherent=1, BootLog.c FXUFSLOG, vmm-hide backboardd, and hw.unixnu\_dpu\_ubwc\_scanout.
- Verified all 7 package/tests/ ASan+UBSan suites and bindfs\_id\_host \(245 checks\).

### Completion criteria {#diagnostics-completion}

- Pre-push checks, USB stage-only validation, and all host tests pass with zero warnings.

### Current limits {#diagnostics-limits}

- USB device/host runtime interoperability requires live hardware validation.

### Next action {#diagnostics-next_action}

- Confirm Finder/lockdownd USB pairing and OTG host enumeration on Xiaomi 13.

### Evidence {#diagnostics-evidence}

- `source`: [Automated 7-stage local pre-push verification gate passing cleanly.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/scripts/pre-push-check.py)

## camera {#camera}

`implemented`

### Hardware and dependencies {#camera-inputs}

- SM8550 Titan 780 CAMSS \(IMX800 rear wide, OV13B10 rear ultrawide, S5K3K1 rear 3.2x tele, OV32C front\), AK7314 VCM AF/MF, BU24721/BU24618 OIS, factory EEPROM AF/AWB/LSC, Chromatix 5-CCT CCM + 257-knot gamma ISP, IOUSBHostFamily pure-kernel Virtual UVC 1.1 \(V57AP PAC-verified\), and PM8550 4-channel MVFLASH/Torch.

### Configuration {#camera-configuration}

- cam=1, flash=1 \(optional cam-uvc-ports=4\); pure-kernel FuxiCamera + FuxiVirtualUvc + QcomPmicFlash \(IOService/UserClient + sysctl\).

### Procedure {#camera-procedure}

- Build FuxiCamera via build-fuxi-camera.py, PAC-verified FuxiVirtualUvc via build-fuxi-uvc.py with scripts/usb-uvc-24A446-v57ap.json, and QcomPmicFlashService/Sysctl in build-fuxi-touch-hid-27.py; verify with fuxi\_uvc\_proto\_host.

### Development findings {#camera-findings}

- Deleted legacy userspace camera HAL and 795 KB static fake image \(camera/, build-camera-hal.py, fuxi-camera-hal-mount.patch\), replacing them with pure-kernel UniXNU/FuxiCamera + FuxiVirtualUvc + UniXNU/QcomPmicFlash.
- Passed all 6 FuxiCamera host ASan+UBSan suites and arm64e section-placement verification.
- Called port-&gt;IOService::registerService\(0\) directly in FuxiVirtualUvcController::HC\_CREATE\_PORTS\(\) to avoid the AppleUSBHostPort::registerService\(\) IOUSBHostFamily \_\_DATA\_CONST fault at 0xfffffff009f6e004 \(far=0x0010000000ec1218\) captured on hardware in IMG\_6888.
- Pinned drivers/FuxiCamera@777bfe81 \(FuxiCamera\#1: all 4 Xiaomi 13 sensors IMX800/OV13B10/S5K3K1/OV32C aligned 1:1 to MiCode &amp; OS3.0.310.0.WMCCNXM sensormodule/Chromatix/EEPROM binaries, AK7314 VCM AF/MF + CDAF, BU24721/BU24618 safe OIS centering, 5-CCT CCM + 257-knot gamma + BT.601/BT.709 ISP, 30/60 fps AE + 50/60Hz anti-banding, QcomPmicFlash sync hooks\) and drivers/QcomPmicFlash@a192e58e \(QcomPmicFlash\#1: PM8550 MVFLASH 2000 mA combined cap, LMH 0x65 mitigation, OTST1/OTST2 derating &amp; restore, dual-LED CCT split, 4-step iOS Torch, QcomPmicFlash IOService/UserClient + sysctl\), upgraded FuxiUvcProto.h &amp; FuxiVirtualUvc.cpp to full UVC 1.1 CT/PU/Method-2 still/60fps/rear optical zoom switching \(+ fuxi\_uvc\_proto\_host ASan+UBSan\), published IODeviceTree:/arm-io/isp camera-rear/camera-front and /product/camera flash=1 + 60 fps in V57AP profile.toml, and wired sleep/display-power hooks and telemetry in PR \#14.

### Completion criteria {#camera-completion}

- Pure-kernel 4-camera MiCode/Chromatix DMA streaming, Virtual UVC 1.1 CT/PU/still/60fps, and PM8550 MVFLASH/Torch compile cleanly and pass all host ASan+UBSan suites.

### Current limits {#camera-limits}

- On-device viewfinder FPS, AF/MF sweep, lens switching, Chromatix color accuracy, and MVFLASH/Torch hardware verification await live boot testing.

### Next action {#camera-next_action}

- Verify all 4 sensors probe, Virtual UVC enumeration, viewfinder FPS/color, AF/MF, flash strobe, and torch on Xiaomi 13 hardware.

### Evidence {#camera-evidence}

- `source`: [Pure-kernel Virtual UVC 1.1 builder with PAC-verified V57AP IOUSBHostFamily bindings.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/scripts/build-fuxi-uvc.py)

## sensors {#sensors}

`implemented`

### Hardware and dependencies {#sensors-inputs}

- SM8550 ADSP/SSC QSH sensors \(accelerometer, gyroscope, magnetometer, proximity, ambient light\) with SSCPACK1 sensor config auto-built from HyperOS odm/etc/sensors/config/\*.json.

### Configuration {#sensors-configuration}

- sensors=1; pure-kernel QcomQshSensorDevice \(IOHIDDevice\) and QcomQshAlsHidService \(IOHIDEventService\) with Placement=1 and NeedsHostState=false.

### Procedure {#sensors-procedure}

- Compile UniXNU/QcomQshSensors in build-fuxi-touch-hid-27.py and stage sensors-pack.bin via build-fuxi-runtime.py.

### Development findings {#sensors-findings}

- Replaced legacy userspace sensor daemon and duplicated package sensor files with 100% pure-kernel UniXNU/QcomQshSensors.
- Verified multi-vtable V57AP PAC bindings for QcomQshSensorDevice and QcomQshAlsHidService including IOHIDEvent::ambientLightSensorEvent.
- Root-caused intermittent battery loss in fx\_t4.bin: when audio recovered and QcomQshSensors RPC activated, missing /sys/devices/soc0/hw\_platform caused sensor\_process \(sns\_registry\_sensor\) to crash and drop PMIC\_RTR\_ADSP\_APPS\(2/0/0/0\). Fixed in UniXNU/QcomQshSensors\#1 \(12b0308\) by seeding read-only SM8550 /sys/devices/soc0 defaults when absent from pack.bin.
- Bumped drivers/QcomQshSensors to 88f29fdc \(\#2: persist registry dir seeding + forget\_session re-seed, 2 MiB overlay, 24 MHz orient\_stamp, FUXI\_SENSOR\_DEVMOTION, and NativeSandboxGrantProcess='\*' on FUXI\_SENSOR\_ORIENT\) in PR \#12.

### Completion criteria {#sensors-completion}

- Pure-kernel 6-axis IMU, compass, proximity, raise-to-wake, and ALS auto-brightness run without userspace sensor daemons.

### Current limits {#sensors-limits}

- Sensor calibration registry requires sensors-pack.bin generated from official HyperOS config JSONs.

### Next action {#sensors-next_action}

- Validate orientation, compass, proximity screen-blanking, and ALS auto-brightness on hardware.

### Evidence {#sensors-evidence}

- `source`: [V57AP IOHIDEventService PAC fixture extended with verified ambientLightSensorEvent binding.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/scripts/hid-event-service-24A446-v57ap.json)

## baseband {#baseband}

`implemented`

### Hardware and dependencies {#baseband-inputs}

- SM8550 SDX70 MPSS, IPA v5.5, UFS modemst1/2/fsc/fsg RMTFS \(0x9c900000, up to 8 MiB/partition\), modem\_a/b FAT TFTP + 8x1 MiB RAM overlay, Mav25 \(0x001F30E1\) CommCenter transport, and QMI LOC GNSS.

### Configuration {#baseband-configuration}

- modem=1; /baseband ADT node \(mav25, chip-id 0x001F30E1, class 3, pcie, num-sim-slots=2\); /chosen/boot-manifest-hash; QcomCellularAgent \(fuxi-cellular\) with streaming Mav25.Release.bbfw + live IM4M DER preboot stager; com.apple.CommCenter kept enabled in BootWatchdogPolicy.c.

### Procedure {#baseband-procedure}

- Compile UniXNU/QcomSdx70Baseband \(-DCBS\_CHIP\_ID=0x001F30E1u, stripped late OSMetaClass init\) + ModemProbe.cpp in build-fuxi-touch-hid-27.py and stage QcomCellularAgent \(-lz\) + bbfw fallback manifest/apticket in build-fuxi-runtime.py.

### Development findings {#baseband-findings}

- Replaced legacy package/gnss/\* duplicates with unified pure-kernel UniXNU/QcomSdx70Baseband wired through thin package/ModemProbe.cpp adapter covering UFS RMTFS/TFTP, AppsSmmuLock, QcomCs35l41Audio voice callbacks, and GNSS LOC \(0x10\).
- Root-caused fx\_t4.bin gnss=0/0/0/0, xigua=0/0/0, and Settings -&gt; Cellular trap=-36 hang: QcomSdx70Mpss.cpp mpssWorkerMain\(\) had skipped the SM8550 MPSS cold-boot sequence and QRTR initial HELLO/announce. Fixed in UniXNU/QcomSdx70Baseband\#1 \(3293fe7\) with full DSM/2-owner RMTFS MP\_ASSIGN, RPMh/BCM votes, SMP2P/IPCC, split MDT loading \(modem\_dtb PAS 0x26, modem PAS 4, ipa\_fws PAS 0x0f\), AOSS QMP load\_state, GSI\_STATUS gate, initial QRTR HELLO + hello\_reply\_owed guard + host service announce + lookup, and native\_sdx70\_boot\_stats\[16\]. Updated package/ModemProbe.cpp with modem\_a/modem\_b image/modem.mdt probing and streaming fw stat\_file/read\_range hooks.
- Pinned UniXNU/QcomSdx70Baseband@e0799e84 \(\#2-\#4: SM8550 IPA v5.5/GSI 3.0 registers/tables &amp; SMEM 497 alloc, 3-service synchronized bootstage 0&lt;-&gt;3, QRTR 128 servers + radioPeers + MarbleSimSlots/MarbleCellularService, No-SIM CARD\_STATE\_ABSENT -&gt; No Service &amp; non-blocking Cellular settings, Mav25 ChipId 0x001F30E1 + unfused 48-byte OEMPkHash + Sahara image 21, atomic streaming Mav25.Release.bbfw + live-ECID IM4M DER preboot stager with first-boot CommCenter sync\) and integrated Mav25 ADT, 8 MiB RMTFS preload, Qualcomm TFTP prefix normalization + 8x1 MiB RAM /readwrite/ overlay, and IPA/radio diagnostics in PR \#11.

### Completion criteria {#baseband-completion}

- SDX70 MPSS, IPA v5.5 PDP data plane, Mav25 CommCenter, No-SIM clean No Service, voice callbacks, and GNSS LOC build and stage cleanly.

### Current limits {#baseband-limits}

- Carrier IMS/VoLTE provisioning and SIM lock state depend on device modem EFS partitions.

### Next action {#baseband-next_action}

- Test MPSS boot, SIM registration, cellular data, voice call routing, and GNSS lock on hardware.

### Evidence {#baseband-evidence}

- `source`: [Thin fuxi board adapter wiring UniXNU/QcomSdx70Baseband to UFS GPT/FAT, AppsSmmuLock, CS35L41 voice, and GNSS.](https://github.com/SadNutWall/UniXNU-fuxi/blob/16bdaf1fa3c9bb8807759ae10ca6c5caaa676df1/package/ModemProbe.cpp)

</div>
