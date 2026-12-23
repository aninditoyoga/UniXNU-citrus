# Xiaomi 13 \(SadNutWall\)

[SadNutWall/UniXNU-fuxi](https://github.com/SadNutWall/UniXNU-fuxi)

<div v-pre>

Xiaomi 13 \(fuxi, SM8550\) running iOS 27.0.1 \(24A446, V57AP\) arm64e with 16 KiB CPU / 4 KiB GPU hybrid paging, NativeMetal, locked 120 Hz DPU 9.0 UBWC 4.0 scanout, pure-kernel audio/haptics/camera/sensors/baseband, QcomIris decode+encode, and AppleAuthStore.

Source record: [porting.toml](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/porting.toml), `6569007ac968cd002d746005df722c4c1f8c8a2a`.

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
- Configured V57AP ADT properties for /chosen, /product/audio \(acoustic-id=8023\), /product/haptics \(closed-loop=1\), /product/camera, and /baseband \(mav23\).
- Updated .github/workflows/package.yml to pin uefi-fuxi@979056a2c273549ba3bb467cf479e942b99b6055 and run on the self-hosted unixnu-32g runner with 128-thread resilient IPSW prefetch, persistent local caches \(/Users/unixnu/unixnu-cache/&\#123;out,ipsw,firmware,apple-auth-deps,nativemetal-target,uefi-build,ath12k-deps,iris-deps&\#125;\), one-time firmware/data-seed bootstrap, and CA bundle export.

### Completion criteria {#configuration-completion}

- All UniXNU/\* source pins resolve, kernel\_args &lt; 1000 B, pre-push checks pass, and macos-26 CI run 51335587900 passed.

### Current limits {#configuration-limits}

- Device-specific unique\_chip\_id defaults to 00000001 with aks-data-identity=2; override via UNIXNU\_UNIQUE\_CHIP\_ID for custom MAC addresses.

### Next action {#configuration-next_action}

- Run full macos-26 CI build and verify on Xiaomi 13 12+256GB hardware.

### Evidence {#configuration-evidence}

- `source`: [16K/4K hybrid, NativeMetal, locked 120 Hz, LUN 0 userdata, and zero-config HyperOS firmware extraction configured in board.toml.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/board.toml)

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

- `source`: [Zero-config HyperOS OS3.0.310.0.WMCCNXM firmware and sensor-pack extractor implemented.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/scripts/extract-fuxi-firmware.py)

## CPU and interrupts {#cpu}

`implemented`

### Hardware and dependencies {#cpu-inputs}

- SM8550 8-core EPSS three-domain DVFS, L3/LPDDR5X BCM scaling, Edge scheduler, and 24 MHz virtual timebase.

### Configuration {#cpu-configuration}

- smp=1, armcpu-spi-ipi=1, armcpu-self-ipi=1, armcpu-edge=1, cpufreq=4, cpufreq-boost=1, timebase-hz=24000000, timebase-user=1.

### Procedure {#cpu-procedure}

- Compile CpuFreqProbe.cpp with ThermalPolicy.h handheld boost ceiling \(75 C\) and validate CPU thermal curves with thermal\_policy\_host.

### Development findings {#cpu-findings}

- Aligned CPU frequency scaling, Edge cluster scheduling, CCIDX cache geometry, and PSCI idle hooks \(fuxi-cpu-sched-ccidx.patch, fuxi-psci-idle.patch\) with SM8550 16 KiB kernel parity.

### Completion criteria {#cpu-completion}

- All 8 cores boot under SMP with dynamic EPSS DVFS, 24 MHz virtual timebase, and handheld thermal shedding.

### Current limits {#cpu-limits}

- Compact phone sustained boost is thermally capped at 75 C per MiCode fuxi thermal limits.

### Next action {#cpu-next_action}

- Benchmark sustained 120 Hz UI and multi-core thermal behavior on device.

### Evidence {#cpu-evidence}

- `source`: [SM8550 3-domain EPSS DVFS and L3/LPDDR5X BCM scaling wired with fuxi handheld thermal policy.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/package/CpuFreqProbe.cpp)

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

### Completion criteria {#memory-completion}

- 16K CPU kernel and 4K GPU SMMU page tables coexist cleanly with full 8+ GiB memory adoption.

### Current limits {#memory-limits}

- GPU SMMU continues to use 4 KiB stage-1 mappings for Adreno 740 hardware compatibility.

### Next action {#memory-next_action}

- Verify live 16K/4K hybrid boot and memory pressure metrics on 12 GB Xiaomi 13.

### Evidence {#memory-evidence}

- `source`: [Xiaomi 13 SM8550 board device tree with memory map, SMMU streams, and peripheral bindings.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/dts/fuxi.dts)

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

- `source`: [LUN 0 userdata geometry \(3110976..62165000\) and upstream ShengUfs wired.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/board.toml)

## Display {#display}

`implemented`

Components: `GopFramebuffer`, `AppleKeyStoreState`.

### Hardware and dependencies {#display-inputs}

- Samsung E6 1080x2400 single-DSI DSC command-mode OLED panel, SM8550 DPU 9.0 \(VIG0 QSEED4 + UBWC 4.0 + HW TE VBlank\), V57AP IOMobileFramebufferLegacy ABI, and AppleKeyStoreState.

### Configuration {#display-configuration}

- vsync=120, vsync-fixed=1, dpu-scanout=2, dpu-ubwc=2, dpu-vblank=1, ca-triple-buffer=1, fb-gpu=1, fb-bgra=1, fb-half=2, backlight=1, aks=1, aks-sls=3, aks-data-identity=2, aks-keybag=1.

### Procedure {#display-procedure}

- Build NativeLegacyDisplay via upstream GopFramebuffer and register QcomDsiDcsDisplay locked-120Hz DPU 9.0 backend in build-fuxi-touch-hid-27.py.

### Development findings {#display-findings}

- Integrated pure-kernel UniXNU/QcomDsiDcsDisplay for locked 120 Hz Samsung E6 OLED scanout \(ProMotion disabled, zero 60 Hz fallback\), DPU 9.0 UBWC 4.0 + QSEED4 scaling, hardware TE VBlank, and OLED brightness control.
- Removed legacy 550-line GopFramebuffer source patching in build-fuxi-legacy-display-27.py, synced KeyStoreProbe.cpp + AksDiagExport.h to full AKS SLS/data-identity/keybag parity, and switched LegacyDisplayProbe.cpp to extern native\_legacy\_panel\_off matching NativeLegacyDisplay.late.o.

### Completion criteria {#display-completion}

- Locked 120 Hz DPU 9.0 UBWC 4.0 scanout, HW VBlank, OLED dimming, and AKS keybag initialize cleanly.

### Current limits {#display-limits}

- Panel runs strictly at locked 120 Hz without dynamic VRR/ProMotion switching.

### Next action {#display-next_action}

- Measure locked 120 Hz VBlank cadence and zero-tearing frame pacing on hardware.

### Evidence {#display-evidence}

- `source`: [16K-aligned V57AP LegacyDisplay, SoftwareAES, and AKS builder aligned with upstream GopFramebuffer.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/scripts/build-fuxi-legacy-display-27.py)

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

### Completion criteria {#input-completion}

- 10-finger touch, tap-to-wake, hardware buttons, and closed-loop LRA haptics operate cleanly in kernel space.

### Current limits {#input-limits}

- ShengNovatekTouch is carried only as a catalog dependency of ShengHidInput; fuxi runs FuxiFtsTouch.

### Next action {#input-next_action}

- Verify FTM5 touch wake recovery and IOAudio2 closed-loop haptics on device.

### Evidence {#input-evidence}

- `source`: [Pure-kernel touch, HID buttons, and PM8550B LRA haptics integrated with V57AP PAC verification.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/scripts/build-fuxi-touch-hid-27.py)

## GPU {#gpu}

`implemented`

Components: `Adreno740`, `AdrenoFirmware`, `AdrenoPM4`, `NativeMetal`, `QcomIris`.

### Hardware and dependencies {#gpu-inputs}

- Adreno 740 GPU + GMU + Xiaomi production SecureBoot-signed a740\_zap.mbn, UniXNU/NativeMetal, and SM8550 VPU30 \(UniXNU/QcomIris\).

### Configuration {#gpu-configuration}

- gpu-power=9, gpu-metal=1, gpu-dcvs=1, gpu-addon=1, gpu-owned-coherent=1, sheng-video=1; QcomIris built with -DQCOM\_IRIS\_ENABLE\_ENCODER=1 -DQCOM\_IRIS\_HEAP\_TABLES=1.

### Procedure {#gpu-procedure}

- Build Adreno740 kits and V57AP AGXAccelerator; build NativeAdrenoMetal.bundle via UniXNU/NativeMetal \(--target ios27 --pagesize 16384\); build QcomIris with encoder and heap-table flags.

### Development findings {#gpu-findings}

- Deprecated and deleted legacy Vulkan-translation GPU scripts/patches, migrating 100% to UniXNU/NativeMetal with 16 KiB signing and opt-in --ios-air-cache.
- Upgraded GpuPowerProbe.cpp to full SM8550 DCVS, IFPC, and LLCC v4.1 parity \(GpuDcvsPolicy.h, GpuIfpc.h, GpuLlcc.h\).
- Pinned UniXNU/QcomIris@b42b99fd with hardware AV1/VP9/H.264/HEVC decode, H.264/HEVC encode, and heap tables enabled \(-DQCOM\_IRIS\_ENABLE\_ENCODER=1 -DQCOM\_IRIS\_HEAP\_TABLES=1\).

### Completion criteria {#gpu-completion}

- NativeMetal renders SpringBoard and apps on Adreno 740 with DCVS/IFPC/LLCC and QcomIris hardware decode+encode.

### Current limits {#gpu-limits}

- Opt-in AIR shader precompilation cache \(--ios-air-cache\) is disabled by default for fast CI builds.

### Next action {#gpu-next_action}

- Validate NativeMetal rendering and QcomIris decode+encode pipelines on hardware.

### Evidence {#gpu-evidence}

- `source`: [QcomIris compiled with -DQCOM\_IRIS\_ENABLE\_ENCODER=1 -DQCOM\_IRIS\_HEAP\_TABLES=1 and verified with host ASan+UBSan tests.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/scripts/build-qcom-iris.py)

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
- Verified wifi\_protocol\_host \(213 checks\), wifi\_state\_machine\_host \(205 checks\), and wifi\_awdl\_host \(42 checks\) under ASan+UBSan.

### Completion criteria {#network-completion}

- WCN7850 Wi-Fi, AWDL/AirDrop, and Bluetooth audio/HID pass host tests and stage into runtime addon.

### Current limits {#network-limits}

- Requires WCN7850 firmware blobs extracted from the official HyperOS ROM.

### Next action {#network-next_action}

- Verify Wi-Fi 5/6 GHz, AWDL, and Bluetooth audio stability on 16K kernel.

### Evidence {#network-evidence}

- `source`: [Ath12kWifi kernel compilation and Wi-Fi/AWDL host test suites pass.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/scripts/build-ath12k-wifi.py)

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

### Completion criteria {#audio-completion}

- Pure-kernel IOAudio2Device playback, capture, voice routing, and closed-loop haptics operate without any userspace HAL.

### Current limits {#audio-limits}

- ADSP firmware is loaded from device UFS modem partition at runtime.

### Next action {#audio-next_action}

- Verify pure-kernel IOAudio2 speaker playback, mic capture, and voice call audio on Xiaomi 13.

### Evidence {#audio-evidence}

- `source`: [Pure-kernel NativeIOA2Audio + QcomCs35l41Audio + QcomPmicHaptics wiring complete.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/package/AudioProbe.cpp)

## Power {#power}

`implemented`

### Hardware and dependencies {#power-inputs}

- SM8550 TSENS v2, PMK8550 hardware RTC, PMK8550/PM8550/PM8550B ADC5 Gen3 10-channel board thermistors, ADSP PMIC GLINK single-cell battery telemetry, 67W MiPPS / 50W Qi wireless charging, and PSCI sleep/idle.

### Configuration {#power-configuration}

- thermal=1, thermal-ms=100, thermal-level=1, board-clock=7, platform-sleep=1.

### Procedure {#power-procedure}

- Compile BoardClock, ShengPowerPolicy, ShengScm, ShengBattery, ShengBattmgr, ThermalProbe, and FuxiSleep; run thermal\_policy\_host, thermallevel\_host, and battery\_snapshot\_host under ASan+UBSan.

### Development findings {#power-findings}

- Added full SM8550 parity: PMK8550 hardware RTC \(BoardClock\), unified PowerPolicy + ChargeThermal with all 10 Xiaomi 13 OS3.0.310.0 ADC5 Gen3 thermistors \(FuxiAdc5Therm.h\) and MiCode thermal limits \(3150 mV shutdown, 75 C boost, 78/80 C xo-therm, 90 C DDR, 95 C GPU, 102/105 C modem, 108/110 C Gold, 110/112 C Silver\), and PSCI sleep/wake display standby restore \(FuxiSleep.cpp\).
- Verified thermal\_policy\_host, thermallevel\_host, and battery\_snapshot\_host \(34 checks\) under ASan+UBSan.

### Completion criteria {#power-completion}

- RTC sync, ADC5 thermal telemetry, battery/charging policy, and PSCI sleep/wake pass host tests and build cleanly.

### Current limits {#power-limits}

- 67W wired and 50W Qi wireless charging envelopes throttle conservatively to preserve compact handheld thermals.

### Next action {#power-next_action}

- Validate sleep/wake power draw and ADC5 thermistor readings under charging load on device.

### Evidence {#power-evidence}

- `source`: [Xiaomi 13 10-channel ADC5 Gen3 thermistor table and MiCode thermal ceilings verified by host tests.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/package/FuxiAdc5Therm.h)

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

### Completion criteria {#packaging-completion}

- Single NGPUADD2 addon, 16K owner trust cache, 195 GiB OOBE-skipped Data seed, payload.img, kernel.macho, and flashable 51.98 MiB boot-12gb.img built and verified green in CI run 51335587900.

### Current limits {#packaging-limits}

- Full arm64e kernel/prelink/APFS packaging requires a macOS host with Xcode and iPhoneOS SDK; on-device boot verification awaits hardware.

### Next action {#packaging-next_action}

- Flash boot-12gb.img and userdata-fuxi-256gb-ios27.0.1-sparse.img to Xiaomi 13 12+256GB hardware.

### Evidence {#packaging-evidence}

- `source`: [Unified 16K runtime addon builder with input-fingerprint cache for NativeMetal, AppleAuthStore, QcomCellularAgent, Wi-Fi/BT, AppSync, and firmware.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/scripts/build-fuxi-runtime.py)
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
- Updated BootWatchdogPolicy.c with full SM8550 built-in switches while keeping cameracaptured, CommCenter, locationd, apsd, passd, and identityservicesd active.
- Verified all 7 package/tests/ ASan+UBSan suites and bindfs\_id\_host \(245 checks\).

### Completion criteria {#diagnostics-completion}

- Pre-push checks, USB stage-only validation, and all host tests pass with zero warnings.

### Current limits {#diagnostics-limits}

- USB device/host runtime interoperability requires live hardware validation.

### Next action {#diagnostics-next_action}

- Confirm Finder/lockdownd USB pairing and OTG host enumeration on Xiaomi 13.

### Evidence {#diagnostics-evidence}

- `source`: [Automated 7-stage local pre-push verification gate passing cleanly.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/scripts/pre-push-check.py)

## camera {#camera}

`implemented`

### Hardware and dependencies {#camera-inputs}

- SM8550 Titan 780 CAMSS \(IMX800 rear + OV32C front\), IOUSBHostFamily pure-kernel Virtual UVC 1.1 \(V57AP PAC-verified fixture\), and PM8550 4-channel MVFLASH.

### Configuration {#camera-configuration}

- cam=1, flash=1; pure-kernel FuxiCamera + FuxiVirtualUvc + QcomPmicFlash.

### Procedure {#camera-procedure}

- Build FuxiCamera via build-fuxi-camera.py and PAC-verified FuxiVirtualUvc via build-fuxi-uvc.py with scripts/usb-uvc-24A446-v57ap.json.

### Development findings {#camera-findings}

- Deleted legacy userspace camera HAL and 795 KB static fake image \(camera/, build-camera-hal.py, fuxi-camera-hal-mount.patch\), replacing them with pure-kernel UniXNU/FuxiCamera + FuxiVirtualUvc + UniXNU/QcomPmicFlash.
- Passed all 6 FuxiCamera host ASan+UBSan suites and arm64e section-placement verification.

### Completion criteria {#camera-completion}

- Pure-kernel camera DMA streaming via Virtual UVC 1.1 and PM8550 torch/flash compile and pass host checks.

### Current limits {#camera-limits}

- Rear/front sensor tuning and autofocus calibration remain subject to on-device capture testing.

### Next action {#camera-next_action}

- Verify live camera preview and MVFLASH torch in Camera.app on Xiaomi 13.

### Evidence {#camera-evidence}

- `source`: [Pure-kernel Virtual UVC 1.1 builder with PAC-verified V57AP IOUSBHostFamily bindings.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/scripts/build-fuxi-uvc.py)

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

### Completion criteria {#sensors-completion}

- Pure-kernel 6-axis IMU, compass, proximity, raise-to-wake, and ALS auto-brightness run without userspace sensor daemons.

### Current limits {#sensors-limits}

- Sensor calibration registry requires sensors-pack.bin generated from official HyperOS config JSONs.

### Next action {#sensors-next_action}

- Validate orientation, compass, proximity screen-blanking, and ALS auto-brightness on hardware.

### Evidence {#sensors-evidence}

- `source`: [V57AP IOHIDEventService PAC fixture extended with verified ambientLightSensorEvent binding.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/scripts/hid-event-service-24A446-v57ap.json)

## baseband {#baseband}

`implemented`

### Hardware and dependencies {#baseband-inputs}

- SM8550 SDX70 MPSS, IPA v5.5, UFS modemst1/2/fsc/fsg RMTFS \(0x9c900000\), modem\_a/b FAT TFTP, Mav23 CommCenter transport, and QMI LOC GNSS.

### Configuration {#baseband-configuration}

- modem=1; /baseband ADT node \(mav23\); QcomCellularAgent \(fuxi-cellular\) staged in runtime addon; com.apple.CommCenter kept enabled in BootWatchdogPolicy.c.

### Procedure {#baseband-procedure}

- Compile UniXNU/QcomSdx70Baseband \(stripped late OSMetaClass init\) + ModemProbe.cpp in build-fuxi-touch-hid-27.py and stage QcomCellularAgent + Mav23 Preboot manifest in build-fuxi-runtime.py.

### Development findings {#baseband-findings}

- Replaced legacy package/gnss/\* duplicates with unified pure-kernel UniXNU/QcomSdx70Baseband wired through thin package/ModemProbe.cpp adapter covering UFS RMTFS/TFTP, AppsSmmuLock, QcomCs35l41Audio voice callbacks, and GNSS LOC \(0x10\).

### Completion criteria {#baseband-completion}

- SDX70 MPSS, IPA v5.5 PDP data plane, Mav23 CommCenter, voice callbacks, and GNSS LOC build and stage cleanly.

### Current limits {#baseband-limits}

- Carrier IMS/VoLTE provisioning and SIM lock state depend on device modem EFS partitions.

### Next action {#baseband-next_action}

- Test MPSS boot, SIM registration, cellular data, voice call routing, and GNSS lock on hardware.

### Evidence {#baseband-evidence}

- `source`: [Thin fuxi board adapter wiring UniXNU/QcomSdx70Baseband to UFS GPT/FAT, AppsSmmuLock, CS35L41 voice, and GNSS.](https://github.com/SadNutWall/UniXNU-fuxi/blob/6569007ac968cd002d746005df722c4c1f8c8a2a/package/ModemProbe.cpp)

</div>
