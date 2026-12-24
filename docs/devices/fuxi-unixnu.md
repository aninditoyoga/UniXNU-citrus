# Xiaomi 13 \(fuxi\) SM8550 \(UniXNU\)

[UniXNU/UniXNU-fuxi](https://github.com/UniXNU/UniXNU-fuxi)

<div v-pre>

Xiaomi 13 \(fuxi, SM8550\) running iOS 27.0.1 \(24A446, V57AP\) arm64e with 16 KiB CPU / 4 KiB GPU hybrid paging, NativeMetal, locked 120 Hz DPU 9.0 UBWC 4.0 scanout, pure-kernel audio/haptics/camera/sensors/baseband, QcomIris decode+encode, and AppleAuthStore.

Source record: [porting.toml](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/porting.toml), `e328da952718671d83c14af42846dc8077fb3f76`.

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
- Configured V57AP ADT properties for /chosen, /product/audio \(acoustic-id=8023\), /product/haptics \(closed-loop=1\), /product/camera, and /baseband \(mav25\).
- Updated .github/workflows/package.yml to pin uefi-fuxi@979056a2c273549ba3bb467cf479e942b99b6055 and run on the self-hosted unixnu-32g runner with 128-thread resilient IPSW prefetch, persistent local caches \(/Users/unixnu/unixnu-cache/&\#123;out,ipsw,firmware,apple-auth-deps,nativemetal-target,uefi-build,ath12k-deps,iris-deps&\#125;\), one-time firmware/data-seed bootstrap, and CA bundle export.
- Removed -no\_slto\_panic from board.toml \(\#37\) so single-CPU spinlock timeouts / bus hangs trigger a real XNU panic with frame-pointer trace instead of waiting silently for the 30 s Gunyah watchdog.
- Added \[adt.defaults.u32\] kern.vm\_compressor = 32 \(VM\_PAGER\_FREEZER\_WITH\_SWAP, matching stock V57AP DeviceTree /defaults\) in board.toml \(\#43\) while preserving boot-arg vm\_compressor= override precedence.
- Pinned UniXNU/NativeMetal@349bfcfeed21fd55cd4c430c852b0ff76539a725 in .github/workflows/package.yml \(with optional nativemetal\_ref override\) and .gitmodules \(drivers/NativeMetal\) \(\#46\).
- Added stock V57AP /product/audio actuator-cpms-bgd\_inst and actuator-cpms-bgd\_100ms properties to os-profiles/ios-27.0.1-24A446-v57ap/profile.toml \(\#47\).
- Aligned /product/camera in os-profiles/ios-27.0.1-24A446-v57ap/profile.toml with stock DeviceTree.v57ap.im4p capabilities \(20x photo zoom, 12x video zoom, front 1080p@60 / 720p@120, rear 1080p@240 slow-mo, HDR/burst/panorama; fixed-focus front/ultrawide remain 0\) \(\#48\).
- Removed vsync-fixed=1 from board.toml \(869/1000 B, autoreset=0\) and added built-in vsync-fixed=0, wifi-aspm=1, native-ufs-ah8=15, armcpu-psci-idle=2, and armcpu-edge=1 to BootWatchdogPolicy.c PE\_builtin\_boot\_args\[\] \(\#50\).
- Added scripts/stage-camera-firmware.py to board.toml \[payload.runtime\].firmware\_tools and updated .github/workflows/package.yml firmware cache readiness checks to require both a740\_zap.mbn and CAMERA\_ICP.mbn \(\#51\).

### Completion criteria {#configuration-completion}

- All UniXNU/\* source pins resolve, kernel\_args &lt; 1000 B, pre-push checks pass, and macos-26 CI run 51335587900 passed.

### Current limits {#configuration-limits}

- Device-specific unique\_chip\_id defaults to 00000001 with aks-data-identity=2; override via UNIXNU\_UNIQUE\_CHIP\_ID for custom MAC addresses.

### Next action {#configuration-next_action}

- Run full macos-26 CI build and verify on Xiaomi 13 12+256GB hardware.

### Evidence {#configuration-evidence}

- `source`: [16K/4K hybrid, NativeMetal, locked 120 Hz, LUN 0 userdata, and zero-config HyperOS firmware extraction configured in board.toml.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/board.toml)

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
- Pinned and extracted official Xiaomi 13 OS3.0.310.0.WMCCNXM Titan 780 ICP firmware CAMERA\_ICP.mbn \(520,856 B, SHA-256 30da931f0c4371c34e144e072774708537218c999c51de472e02b1d88f1c72f1, PAS\_ID 0x21\) from odm/firmware/CAMERA\_ICP.mbn, added scripts/stage-camera-firmware.py wired into board.toml \[payload.runtime\].firmware\_tools and build-fuxi-runtime.py fingerprint, and hardened already\_extracted\(\) in both extract-fuxi-firmware.py and download-fuxi-firmware.py \(plus package.yml firmware cache probes\) to require every PINNED\_FILES digest so stale runner caches automatically re-download and extract newly pinned blobs \(\#51\).

### Completion criteria {#firmware-completion}

- All firmware manifests validate, dts/fuxi.dts compiles cleanly with dtc, and UEFI boot.img fits within 192 MiB.

### Current limits {#firmware-limits}

- First CI run downloads the official HyperOS ROM once before caching the small extracted firmware directory.

### Next action {#firmware-next_action}

- Verify firmware extraction and cache reuse in macos-26 CI.

### Evidence {#firmware-evidence}

- `source`: [Zero-config HyperOS OS3.0.310.0.WMCCNXM firmware and sensor-pack extractor implemented.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/scripts/extract-fuxi-firmware.py)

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
- Cleared APPS RSC DRV 2 IRQ\_ENABLE bit 2 in CpuFreqProbe.cpp initMemBcm\(\) and under AppsSmmuLock before programming shared TCS 2 in sendMemBcmTier\(\) \(\#38\).
- Wired ThermalPolicy.h sheng\_cpufreq\_heavy\_framing\(\) and sheng\_cpufreq\_mem\_tier\(\) into CpuFreqProbe.cpp \(\#50, keeping CpuFreqSnapshot.h 0-diff vs sheng\) to gate brightQuiet, P/Prime framing lifts, l3IdleQuiet, L3/DDR targets, and 32 ms idle poll while gating activeGpuLoad on real GPU demand \(&gt;= 80 pm\), and exported fuxi\_cpufreq\_snap\_line\(\).

### Completion criteria {#cpu-completion}

- All 8 cores boot under SMP with dynamic EPSS DVFS, 24 MHz virtual timebase, and MiCode-aligned CPU/GPU/DDR thermal policy.

### Current limits {#cpu-limits}

- Panel-off PSCI core parking defaults off \(cpufreq-panel-off-park=0\) on iOS until on-device standby wake is qualified.

### Next action {#cpu-next_action}

- Benchmark sustained 120 Hz UI and multi-core thermal behavior on device.

### Evidence {#cpu-evidence}

- `source`: [SM8550 3-domain EPSS DVFS and L3/LPDDR5X BCM scaling wired with fuxi handheld thermal policy.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/package/CpuFreqProbe.cpp)

## Memory and DMA {#memory}

`implemented`

Components: `ArmSmmu4K`.

### Hardware and dependencies {#memory-inputs}

- 12 GiB LPDDR5X DRAM window \(8 GiB owned\_memory\_size = 0x200000000\), 16 KiB CPU page tables, 4 KiB Adreno GPU SMMU stage-1 tables, and Apps SMMU bypass/contexts.

### Configuration {#memory-configuration}

- \[arch\] page\_size = 16384, owned\_memory\_excluded\_ranges = 64, owned\_memory\_outside\_ranges = 64, owned\_memory\_outside\_reserved = \['0xd0000000:0x70000'\], loader\_inputs = true, vm\_compression\_limit = 163840, kern.vm\_compressor = 32 \(VM\_PAGER\_FREEZER\_WITH\_SWAP\), kernel\_stack\_pages = 2.

### Procedure {#memory-procedure}

- Compile dts/fuxi.dts against UniXNU-sm8550-common/dts/sm8550.dtsi and verify ArmSmmu4K + GPU SMMU tables in prelink.

### Development findings {#memory-findings}

- Migrated fuxi to 16 KiB CPU + 4 KiB GPU hybrid paging with 64 excluded/outside memory slots and loader\_inputs=true matching SM8550 parity, removing obsolete 4K-only bootstrap-table hacks.
- Preserved 8 GiB arm64 shared region sizing \(fuxi-shared-region-size.patch\) for V57AP 24A446 dyld\_shared\_cache\_arm64e.
- Synced AppsSmmuLock.h to UniXNU-sheng weak\_import null-guarded parity.
- Enabled iOS 27 Memory Freezer parity \(CONFIG\_FREEZE, VM\_PAGER\_FREEZER\_WITH\_SWAP = 32\) in PR \#43 by removing legacy RAM-seed-era vm\_compressor=2 from BootWatchdogPolicy.c, setting \[adt.defaults.u32\] kern.vm\_compressor = 32, preserving vm\_compression\_limit=163840 \(2560 MiB in-core + 640 MiB freezer\_incore\_cseg\_acct = 3200 MiB VA\), and adding fuxi-swapin-io-priority.patch for transient THROTTLE\_LEVEL\_TIER0 Freezer thaw reads on native UFS.

### Completion criteria {#memory-completion}

- 16K CPU kernel and 4K GPU SMMU page tables coexist cleanly with full 8+ GiB memory adoption.

### Current limits {#memory-limits}

- GPU SMMU continues to use 4 KiB stage-1 mappings for Adreno 740 hardware compatibility.

### Next action {#memory-next_action}

- Verify live 16K/4K hybrid boot and memory pressure metrics on 12 GB Xiaomi 13.

### Evidence {#memory-evidence}

- `source`: [Xiaomi 13 SM8550 board device tree with memory map, SMMU streams, and peripheral bindings.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/dts/fuxi.dts)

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
- Seeded /private/var/vm \(mode 0755\) in scripts/prepare-fuxi-data-seed.py \(\#43\) and added idempotent boot-time mkdir in BootWatchdogPolicy.c so both fresh and existing persistent data-persist=2 volumes support /private/var/vm/swapfileN for iOS 27 Memory Freezer.
- Pre-created standard iOS mobile/system container root directories \(containers/Data/InternalDaemon, mobile/Containers/&\#123;Data/Application,Data/InternalDaemon,Data/PluginKitPlugin,Shared/AppGroup,Temp&\#125;\) in scripts/prepare-fuxi-data-seed.py \(\#51\).

### Completion criteria {#storage-completion}

- Verified OS/SystemOS root mount and persistent 195 GiB Data volume resume cleanly across reboots with OOBE skipped.

### Current limits {#storage-limits}

- Flashing userdata-root-sparse.img replaces Android userdata on LUN 0 unless dual-boot partitioned.

### Next action {#storage-next_action}

- Confirm first-boot OOBE skip and persistent Data resume on 12+256GB hardware.

### Evidence {#storage-evidence}

- `source`: [LUN 0 userdata geometry \(3110976..62165000\) and upstream ShengUfs wired.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/board.toml)

## Display {#display}

`implemented`

Components: `GopFramebuffer`, `AppleKeyStoreState`.

### Hardware and dependencies {#display-inputs}

- Samsung E6 1080x2400 single-DSI DSC command-mode OLED panel, SM8550 DPU 9.0 \(4-layer SmartDMA v2.5 + VIG0 QSEED4 + UBWC 4.0 + HW TE VBlank\), V57AP IOMobileFramebufferLegacy ABI, and AppleKeyStoreState.

### Configuration {#display-configuration}

- vsync=120, vsync-fixed=0 \(CoreAnimation VRR cadence\), dpu-scanout=2, dpu-ubwc=2, dpu-vblank=1, dpu-layers=4 \(driver default\), ca-triple-buffer=1, fb-gpu=1, fb-bgra=1, fb-half=2, backlight=1, aks=1, aks-sls=3, aks-data-identity=2, aks-keybag=1.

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
- Guarded native\_adreno\_preempt\_stats in LegacyDisplayProbe.cpp when GX is IFPC-collapsed \(\#35; verified fw\_fails=0 in fx\_t9\), bumped drivers/QcomDsiDcsDisplay to 45f46e5 \(\#38 / QcomDsiDcsDisplay\#6\) so standby sleep uses reversible HS DCS 0x28/0x29 without Samsung E6 LDO shutdown \(98 01 09 80 / F6 02\) and serializes standby sleep after backlight fade reaches 0, and expanded LegacyDisplayProbe.cpp haptics telemetry to hap=%d\(%d+%d/%d\) \(\#47\).
- Stopped issuing live GX MMIO reads via native\_adreno\_preempt\_stats\(\) from LegacyDisplayProbe.cpp fuxiStallDiagThread whenever IFPC is wanted or armed, decoupled GPU/Wi-Fi display power transitions off the synchronous IOKit PM workloop via thread\_call\_enter, and added \[fuxi-snap-cpu\], \[fuxi-snap-therm\], \[fuxi-snap-pwr\], backlight stats, and SDX70 power telemetry \(\#50\).
- Bumped drivers/QcomDsiDcsDisplay to 2ee278cd \(\#51 / QcomDsiDcsDisplay\#7: serialize DSI0 CMD-DMA backlight against DPU9 CTL\_0 kickoffs, clear sticky QCOM\_DSI\_INT\_ERROR BIT 24 and 6 DSI0 W1C status registers, mask polled-only DSI0\_INTR\_CTRL IRQ bits, and pace backlight fadeStep at 16 ms\).
- Added \[fuxi-cam-hw\] Titan 780 zero-copy &amp; ICP PIL telemetry to LegacyDisplayProbe.cpp \(\#52\).
- Bumped drivers/QcomDsiDcsDisplay to 7a9160b \(\#54 / QcomDsiDcsDisplay\#8: 3-tier 10/25/1000 us STATUS0.MDP\_BUSY polling up to 20 ms eliminating \~73% -8 failures against UEFI 120 Hz TE autorefresh valleys, serialized non-dropping IOWorkLoop wake/120Hz/sleep DCS retry preventing black screen on wake, preserved visible gLastLit across pre-sleep CoreBrightness dim ramps, and added max\_mdp\_wait\_us/last\_status0 telemetry in LegacyDisplayProbe.cpp \[fuxi-snap-io\]\).
- Bumped drivers/QcomDsiDcsDisplay to 8e6c3ca \(\#56 / QcomDsiDcsDisplay\#9: prevent ensurePanelAwake\(\) from clearing gNeedDisplayOn when qcom\_e6\_standby\_wake fails on an already-awake panel, and log raw DSI\_CTRL register in wake recovery retry diagnostics\).

### Completion criteria {#display-completion}

- Locked 120 Hz DPU 9.0 UBWC 4.0 scanout, HW VBlank, OLED dimming, and AKS keybag initialize cleanly.

### Current limits {#display-limits}

- Panel runs strictly at locked 120 Hz without dynamic VRR/ProMotion switching.

### Next action {#display-next_action}

- Measure locked 120 Hz VBlank cadence and zero-tearing frame pacing on hardware.

### Evidence {#display-evidence}

- `source`: [16K-aligned V57AP LegacyDisplay, SoftwareAES, and AKS builder aligned with upstream GopFramebuffer.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/scripts/build-fuxi-legacy-display-27.py)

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
- Bumped drivers/FuxiFtsTouch to 1d7563e \(\#38\) to use SM8550 active TCS 2 instead of sleep TCS 3, keep TCS 2 IRQ bit 2 cleared, and poll CONTROLLER\_IDLE + CMD\_STATUS\_COMPL.
- Bumped drivers/QcomPmicHaptics to f215329 \(\#47 / QcomPmicHaptics\#1\) reducing SPMI startup delay from 18 s to 500 ms and calling native\_ioa2\_audio\_publish\_actuator\_ops\(\) immediately upon PM8550B HAP525\_HV ready so Actuator + AHSFirmwareReadyNotifier exist well inside VirtualAudio's 8 s boot window.
- Wired package/FuxiMmRails.cpp into scripts/build-fuxi-touch-hid-27.py alongside VideoProbe.cpp so shared SM8550 MMCX/MXC/MM1 rails compile into libFuxiTouchHid.a \(\#50\).
- Bumped drivers/FuxiFtsTouch to 4b712833 \(\#51 / FuxiFtsTouch\#3: interrupt-safe IOSimpleLock for TTW state to prevent priority-inversion livelock\).

### Completion criteria {#input-completion}

- 10-finger touch, tap-to-wake, hardware buttons, and closed-loop LRA haptics operate cleanly in kernel space.

### Current limits {#input-limits}

- ShengNovatekTouch is carried only as a catalog dependency of ShengHidInput; fuxi runs FuxiFtsTouch.

### Next action {#input-next_action}

- Verify FTM5 touch wake recovery and IOAudio2 closed-loop haptics on device.

### Evidence {#input-evidence}

- `source`: [Pure-kernel touch, HID buttons, and PM8550B LRA haptics integrated with V57AP PAC verification.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/scripts/build-fuxi-touch-hid-27.py)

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
- Bumped drivers/Adreno740 to 7bc4d61 \(\#37 / Adreno740\#43: CP\_SET\_MARKER\(0x101\) IFPC disable emitted at start of NativeAdrenoRing::emitPrologue\(\) before context reset, CP\_SMMU\_TABLE\_UPDATE, cache flush, and WFI\) and added dsb sy before releasing SHENG\_GMU\_REG\_KEEPALIVE in GpuIfpc.h and after RBBM\_INT\_CLEAR\_CMD / RBBM\_INT\_0\_MASK writes in GpuPowerProbe.cpp.
- Fixed GPU DCVS 100 ms x span=3 idle-floor dilution and iOS display\_wake suppression \(\#45\): extracted ShengGpuDcvsSpan / sheng\_gpu\_dcvs\_span\_record\(\) in GpuDcvsPolicy.h \(upstream msm\_gpu\_devfreq.c .polling\_ms = 50 parity, clearing stale prior span slots on &gt;= 50 ms windows and slow-&gt;fast transitions\) and defaulted gpu-dcvs-display-wake to SHENG\_GPU\_DISPLAY\_WAKE\_ALWAYS \(2\) on \!XNU\_TARGET\_OS\_OSX while preserving DESKTOP \(1\) on macOS and all existing floor/idle/boost defaults; verified via gpu\_dcvs\_policy\_host.
- Pinned UniXNU/NativeMetal@349bfcf \(main &gt;= 6001811: PR \#114 Seatbelt /var stat-before-mkdir fix, PR \#115 skipping blocking iOS F\_FULLFSYNC on runtime shader compiles, and PR \#112 unused helper removal\) in both drivers/NativeMetal and .github/workflows/package.yml \(\#46\).
- Unstuck Adreno 740 IFPC via sheng\_gpu\_ifpc\_should\_pause\_ex\(\) light-compositor resume \(cur &lt;= L2 &amp;&amp; busy &lt; 80 pm for &gt;= 500 ms\), gated GpuDcvsPolicy.h display\_bound/wake\_active on real demand \(touch \|\| busy &gt;= 80 pm \|\| job &gt;= 4 ms\), mandated ACKed GMU\_OOB\_GPU\_SET under gIfpc.lock before any thread-context GX read/non-WPTR write in sheng\_gpu\_ifpc\_fenced\_mmio\(\)/ringMmioIfpc\(\), latched native\_gpu\_ifpc\_last\_fail\[2\] unconditionally, decoupled fuxi\_gpu\_display\_power\(false\) via thread\_call\_enter, and updated VideoProbe.cpp to acquire/release shared MMCX/MXC/MM1 rails via fuxi\_mm\_rail\_get/put\(FUXI\_MM\_CLIENT\_VIDEO\) \(\#50\).
- Fixed fx\_t19 Adreno 740 IFPC CP\_RB\_WPTR fenced-write stall in GpuIfpc.h/GpuPowerProbe.cpp \(\#53\): added bounded &lt;= 2 ms fast GMU auto-wake loop with edge-trigger re-kick \(clearing drop\_mask in 0x23b14 + re-issuing fenced write on missed 0-&gt;1 wake edge\) and mandatory ACKed GMU\_OOB\_GPU\_SET fallback in sheng\_gpu\_ifpc\_fenced\_write\_safe\(\) so stale WRITEDROPPED0 or 300 us IFPC hysteresis races never drop CP\_RB\_WPTR/preempt writes; gated oob\_acquire/oob\_release on ifpcCanSleep\(\) in both ringMmioIfpc\(\) and preemptWrite\(\), routed preemptWrite\(\) failures through logIfpcMmioFail\(\), cleared stale 0x23b14 drop bits in gpuRestart\(\) fail-closed path while keeping OOB\_GPU\_SET held, and expanded package/tests/gpu\_ifpc\_host.c ASan+UBSan regression coverage.

### Completion criteria {#gpu-completion}

- NativeMetal renders SpringBoard and apps on Adreno 740 with DCVS/IFPC/LLCC and QcomIris hardware decode+encode.

### Current limits {#gpu-limits}

- Offline iOS AIR shader precompilation \(air-cache.nmpack\) is cached across CI runs via native-metal-air-seed-ios27.

### Next action {#gpu-next_action}

- Validate NativeMetal rendering and QcomIris decode+encode pipelines on hardware.

### Evidence {#gpu-evidence}

- `source`: [QcomIris compiled with -DQCOM\_IRIS\_ENABLE\_ENCODER=1 -DQCOM\_IRIS\_HEAP\_TABLES=1 and verified with host ASan+UBSan tests.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/scripts/build-qcom-iris.py)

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
- Updated WifiProbe.cpp powerRails\(\) \(\#38\) to enable only TCS 0 IRQ bit \(\(r\[kRscTcs/4\] &amp; \~0x4u\) \| 1u\) without setting shared TCS 2 IRQ bit 2.
- Enabled wifi-aspm=1 in BootWatchdogPolicy.c and decoupled fuxi\_wifi\_display\_power\(\) off the synchronous IOKit display PM workloop via thread\_call\_enter in WifiNet.cpp while keeping sheng\_wifi\_sleep\_radio\(\) synchronous for platform sleep \(\#50\).

### Completion criteria {#network-completion}

- WCN7850 Wi-Fi, AWDL/AirDrop, and Bluetooth audio/HID pass host tests and stage into runtime addon.

### Current limits {#network-limits}

- Requires WCN7850 firmware blobs extracted from the official HyperOS ROM.

### Next action {#network-next_action}

- Verify Wi-Fi 5/6 GHz, AWDL, and Bluetooth audio stability on 16K kernel.

### Evidence {#network-evidence}

- `source`: [Ath12kWifi kernel compilation and Wi-Fi/AWDL host test suites pass.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/scripts/build-ath12k-wifi.py)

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
- Bumped drivers/NativeIOA2Audio to 7811db0 \(\#47 / NativeIOA2Audio\#3: real AHSFirmwareReadyNotifier : public IOService subclass matching V57AP AudioToolbox IOServiceMatching\("AHSFirmwareReadyNotifier"\) + thread-safe early native\_ioa2\_audio\_publish\_actuator\_ops\(\) preserving running Actuator across later audio endpoint publish\).
- Raised idle nextAnswer timeout in AudioProbe.cpp serve\(\) from 50 ms to 1000 ms \(wakeLoop\(\) wakes immediately on ring/route changes\) \(\#50\).

### Completion criteria {#audio-completion}

- Pure-kernel IOAudio2Device playback, capture, voice routing, and closed-loop haptics operate without any userspace HAL.

### Current limits {#audio-limits}

- ADSP firmware is loaded from device UFS modem partition at runtime.

### Next action {#audio-next_action}

- Verify pure-kernel IOAudio2 speaker playback, mic capture, and voice call audio on Xiaomi 13.

### Evidence {#audio-evidence}

- `source`: [Pure-kernel NativeIOA2Audio + QcomCs35l41Audio + QcomPmicHaptics wiring complete.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/package/AudioProbe.cpp)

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
- Decoupled BATT\_CHG\_CTRL\_LIM \(native\_charger\_stats\[10\], 0..15\) from OSThermalPressureLevel in ThermalLevel.h/.cpp \(\#44\) for Xiaomi 13 MiCode parity: \[MONITOR-BAT\] throttles charging current only via ShengChargeThermal.h and no longer latches cool silicon into THERMAL\_LEVEL\_TRAPPING \(3\) while USB-plugged, preserving physical TSENS \(CPU/GPU/CPUSS/OTHER\), pmk8550\_xo\_therm, and battery pack temperature trips \(verified via thermallevel\_host\).
- Added shared refcounted SM8550 MMCX/MXC/MM1 RPMh helper package/FuxiMmRails.&\#123;h,cpp&\#125; \(serialized under AppsSmmuLock on TCS 2, tested by fuxi\_mm\_rails\_host\) so mmcx.lvl/mxc.lvl/MM1 drop cleanly to 0 whenever QcomIris and FuxiCamera are both idle \(\#50\).
- Guarded shared MM1 in package/FuxiMmRails.cpp when FuxiCamera releases while VideoProbe remains active, and bracketed CameraProbe.cpp boot probe with fuxi\_mm\_rail\_get/put\(FUXI\_MM\_CLIENT\_CAMERA\) \(\#52\).
- Fixed fx\_t20 SM8550 live display collapse in package/FuxiMmRails.&\#123;h,cpp&\#125;: disp\_cc\_mdss\_core\_gdsc \(DPU9 + DSI0\) is supplied by pm\_v6e\_s1\_level \(mmcx.lvl / mxc.lvl\), so fuxi\_mm\_rail\_put\(\) on 1 -&gt; 0 now only gates off MM1=0 \(never lowering mmcx.lvl/mxc.lvl, matching UniXNU-sheng/package/VideoProbe.cpp\) and commits active\_mask = FUXI\_MM\_RAIL\_DISPLAY\_RETAINED \(0x3\) for mm=3/0 telemetry; updated fuxi\_mm\_rails\_host ASan+UBSan suite \(\#55\).

### Completion criteria {#power-completion}

- RTC sync, ADC5 thermal telemetry, battery/charging policy, and PSCI sleep/wake pass host tests and build cleanly.

### Current limits {#power-limits}

- 67W wired and 50W Qi wireless charging envelopes throttle conservatively to preserve compact handheld thermals.

### Next action {#power-next_action}

- Validate sleep/wake power draw and ADC5 thermistor readings under charging load on device.

### Evidence {#power-evidence}

- `source`: [Xiaomi 13 10-channel ADC5 Gen3 thermistor table and MiCode thermal ceilings verified by host tests.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/package/FuxiAdc5Therm.h)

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
- Added board XNU patch patches/xnu/fuxi-rootvnode-union-refcount.patch \(\#42\) to take a balanced vnode\_ref\(original\_os\_root\) under vnode\_getwithref\(\)/vnode\_put\(\) immediately before union-mounting V57SystemCryptex over '/', fixing the reboot\_kernel\(\) -&gt; vfs\_unmountall\(\) -&gt; apfs\_vfsop\_unmount\(\) vnode\_rele\_ext negative-usecount panic captured in fx\_t10/fx\_t11.
- Added board XNU patch patches/xnu/fuxi-swapin-io-priority.patch \(\#43, verified zero-fuzz/zero-offset on xnu-12377.121.6\) granting transient THROTTLE\_LEVEL\_TIER0 I/O priority to demand c\_seg\_swapin\(\) Freezer thaw reads on native UFS and exporting vm.swapin\_iotier\_boost / vm.swapin\_iotier\_grants unconditionally on iOS.
- Bumped drivers/AppleAuthStore to b3d40055 \(\#51 / AppleAuthStore\#5: AppStore 0x8BADF00D main-thread fix, genuine JWT media token validation, AMSMescalFairPlay stub/8099 guard, deferred dyld4 swizzling, Seatbelt EPERM Anisette URL fallback, os\_log, and Fake-IP DNS\), added patches/xnu/fuxi-jetpack-cache-sandbox.patch granting Apple-signed JetEngine/Store platform binaries strictly read-only VFS/mmap access to jetpackassetd's InternalDaemon Library/Caches/JetPackCache subtree under stock iOS 27 Sandbox.kext \(fixing AppStore/Music reopen blank white screen across both fresh and persistent Data volumes\), expanded fuxi-vmm-present-proc-filter.patch with jetpackassetd/amsengagementd/accountsd/promotedcontentd/adprivacyd/appstorecomponentsd/clipserviced, and added managedappdistributiond/CategoriesService/SeymourMetricsService/clipserviced/appstorecomponentsd/AppStoreWidgetsExtension/ProductPageExtension + verified AMFI CSIDs to fuxi-apple-auth-store-inject.patch.

### Completion criteria {#packaging-completion}

- Single NGPUADD2 addon, 16K owner trust cache, 195 GiB OOBE-skipped Data seed, payload.img, kernel.macho, and flashable 51.98 MiB boot-12gb.img built and verified green in CI run 51335587900.

### Current limits {#packaging-limits}

- Full arm64e kernel/prelink/APFS packaging requires a macOS host with Xcode and iPhoneOS SDK; on-device boot verification awaits hardware.

### Next action {#packaging-next_action}

- Flash boot-12gb.img and userdata-fuxi-256gb-ios27.0.1-sparse.img to Xiaomi 13 12+256GB hardware.

### Evidence {#packaging-evidence}

- `source`: [Unified 16K runtime addon builder with input-fingerprint cache for NativeMetal, AppleAuthStore, QcomCellularAgent, Wi-Fi/BT, AppSync, and firmware.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/scripts/build-fuxi-runtime.py)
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
- Exported boot\_progress\_panic\_text\[2048\] in BootLog.c \(\#37\) so xnu-panic-screen.c \(-DPANIC\_TEXT\) captures full panic messages + 24 LR return-address frames into FXUFSLOG v2 along with gpu\_dcvs\[3\] and armcpu\_spi\_storm\[2\] \(with 200 ms panic-text wakeup poll\), added abm-helper + baseband urgent keywords to fuxi-logdump.m \(\#39\), and added root-only hw.unixnu\_console\_log sysctl in BootDiagExport.c \(\#41\) routing fuxi-logdump.m FXLOG lines into kernel msgbuf \(FXUFSLOG\) while hashing fuxi-logdump.m in \_runtime\_fingerprint\(\).
- Removed legacy vm\_compressor=2 from BootWatchdogPolicy.c \(\#43\), ensured idempotent /private/var/vm \(0755\) creation before launchd exec, added weak-imported vm\_compressor\_mode / memorystatus\_freeze\_enabled / vm\_num\_swap\_files / memorystatus\_frozen\_count / memorystatus\_thaw\_count\_since\_boot telemetry to BootWatchdogPolicy.c and BootProcessProbe.c \[fuxi-mem\], and added Memory Freezer regression guards to scripts/pre-push-check.py.
- Verified all 14 package/tests/ ASan+UBSan suites \(\#50: added fuxi\_mm\_rails\_host plus regression tests in gpu\_ifpc\_host and gpu\_dcvs\_policy\_host\), persisted gpu\_ifpc\_last\_fail\[2\] and backlight\_diag\[5\] in BootLog.c FXUFSLOG, raised BootProcessProbe.c FUXI\_PREV\_SLOTS to 2048 with AppStore/amsaccountsd watched, moved absent-hardware com.apple.aonsensed to always\_disabled\_jobs\[\], and added vsync-fixed=0/wifi-aspm=1/native-ufs-ah8=15/armcpu-psci-idle=2/armcpu-edge=1 guards to scripts/pre-push-check.py.
- Added pre-push-check.py guards for patches/xnu/fuxi-jetpack-cache-sandbox.patch, jetpackassetd in native\_vmm\_hide\_default, and scripts/stage-camera-firmware.py in board.toml firmware\_tools \(\#51\).
- Wired CAMERA\_ICP.mbn TZ PIL PAS\_ID=0x21 \(native\_cam\_pil\_stats\[8\]\) in CameraProbe.cpp and \[fuxi-cam-hw\] Titan 780 zero-copy telemetry in LegacyDisplayProbe.cpp \(\#52\).
- Added DSI0 max\_mdp\_wait\_us and last\_status0 \(native\_backlight\_stats\[14..15\]\) fields to \[fuxi-snap-io\] in LegacyDisplayProbe.cpp \(\#54\).
- Updated package/tests/fuxi\_mm\_rails\_host.c ASan+UBSan suite to verify display-retained MMCX/MXC \(0x3\) on 1 -&gt; 0 put, re-plan ON \(0x7\) on subsequent 0 -&gt; 1 get, and failed-put error/mask preservation \(\#55\).

### Completion criteria {#diagnostics-completion}

- Pre-push checks, USB stage-only validation, and all host tests pass with zero warnings.

### Current limits {#diagnostics-limits}

- USB device/host runtime interoperability requires live hardware validation.

### Next action {#diagnostics-next_action}

- Confirm Finder/lockdownd USB pairing and OTG host enumeration on Xiaomi 13.

### Evidence {#diagnostics-evidence}

- `source`: [Automated 7-stage local pre-push verification gate passing cleanly.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/scripts/pre-push-check.py)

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
- Integrated UniXNU/FuxiCamera@5a85de6 \(PRs \#5-\#9\) in PRs \#48-\#49: full 4-variant OS3.0.310.0 OIS/EIS \(BU24721/BU24618 + 509.89 Hz Hall FIFO\) &amp; 27-mode sensor matrix \(\#5\); 1:1 4-camera Titan 780 concurrency \(VFE0/VFE1/VFE\_LITE0/VFE\_LITE1, CCI0/CCI1 isolation, L14B/BOB1 never-off, lock-free 3-slot per-stream DMA rings\) &amp; Hybrid PDAF \(\#6\); 4-core SWAR Chromatix V3.5.1 ISP + unified single-master N+2 AE + 64x48 multi-zone AWB \(\#7\); full V57AP AppleH16CamIn protocol \(authentic sensor\_ids 0x0904/0x0914/0x0972, seamless 1x/2x ISZ/3.2x S5K3K1 physical Telephoto zoom, 212 B SensorConfig, 16-field 0x010d/SEL 14, 7x int64 Q7.56 SEL 102 LSC poly, 79-slot META/STILL\_META, all CISP 3A/OIS/Flash/Still opcodes, cached SEL 81 IOMemoryMap zero-copy up to 8192x6144 with exact dcache flush\) \(\#8\); QCOM\_CAM\_RO\_DATA placed in \(\_\_DATA,\_\_firmware\) on iOS KERNEL builds \(0 B in \_\_DATA\_CONST,\_\_const across all 13 objects\) \(\#9\); plus LegacyDisplayProbe.cpp diag-ring logging.
- Bumped drivers/FuxiCamera to c72cd68 \(PRs \#10-\#14: V57AP 114/114 format unblock + 0x7005/0x7002/0x0814/0x0d02, 4-CB Stage-1 4 KiB SMMU + 13-NIU CAMNOC SmartQoS + 5x RT-CDM 2.1 + safe idle collapse, Full/Dual IFE 780 67-block IPP + HW 3A/AFD RS16/FD, ICP v2 HFI + IPE 680 ICA411 cooperative OIS+EIS/ANR14/TF22/LTM20/ASF35 + BPS 680 + SFE 780, 100% pure-hardware zero-copy SEL 81/82 cutover with zero CPU pixel math\), implemented CAMERA\_ICP.mbn TZ PIL PAS\_ID=0x21 loader \(camera\_region@9b300000 8 MiB, low metadata 0x81495000\) and balanced FuxiMmRails camera probe bracket in CameraProbe.cpp, guarded shared MM1 in FuxiMmRails.cpp, and added \[fuxi-cam-hw\] Titan 780/PIL telemetry in LegacyDisplayProbe.cpp.
- Bumped drivers/FuxiCamera to e6afb41 \(\#54 / FuxiCamera\#15: fixed fx\_t17 qcom\_camera\_probe SoC hang via bottom-up SMMU SMR/CB allocation checking CBAR/CBA2R/FSR to avoid TZ/HYP banks 67-68 and USB bank 66, 8-bit ASID TTBR0\_HI+TTBR1\_HI scan, CFIE=0, kalama-camera.dtsi CAMCC\_DRV\_XO/DRV\_AHB clocks, cold-block idle\_collapse zero-write guard, MM1 preservation for FuxiMmRails, edge=true polarity on all 14 camera SPIs, deferred ICP PIL + SPI attach until first 0-&gt;1 stream wake, atomic hwPowered ISR guard, and probe step breadcrumbs\).
- Bumped drivers/FuxiCamera to c52c767 \(\#56 / FuxiCamera\#16: preserve shared DPU9 MDSS 120 Hz MNOC\_HF MM0 display floor 0x0400 on camera idle collapse instead of zeroing MM0\).

### Completion criteria {#camera-completion}

- 100% pure-hardware zero-copy Titan 780 CAMSS + ICP/IPE680/BPS680/IFE780 pipeline, CAMERA\_ICP.mbn TZ PIL loader, V57AP AppleH16CamIn, Virtual UVC 1.1, and PM8550 MVFLASH/Torch compile cleanly and pass all 13 FuxiCamera host ASan+UBSan suites and arm64e kernel section audits.

### Current limits {#camera-limits}

- On-device viewfinder FPS, AF/MF sweep, lens switching, Chromatix color accuracy, and MVFLASH/Torch hardware verification await live boot testing.

### Next action {#camera-next_action}

- Verify all 4 sensors probe, Virtual UVC enumeration, viewfinder FPS/color, AF/MF, flash strobe, and torch on Xiaomi 13 hardware.

### Evidence {#camera-evidence}

- `source`: [Pure-kernel Virtual UVC 1.1 builder with PAC-verified V57AP IOUSBHostFamily bindings.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/scripts/build-fuxi-uvc.py)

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
- Bumped drivers/QcomQshSensors to 95e23587 \(\#50 / QcomQshSensors\#4: 400 Hz QTimer camera gyro ring while capping HID dispatch &lt;= 100 Hz\).

### Completion criteria {#sensors-completion}

- Pure-kernel 6-axis IMU, compass, proximity, raise-to-wake, and ALS auto-brightness run without userspace sensor daemons.

### Current limits {#sensors-limits}

- Sensor calibration registry requires sensors-pack.bin generated from official HyperOS config JSONs.

### Next action {#sensors-next_action}

- Validate orientation, compass, proximity screen-blanking, and ALS auto-brightness on hardware.

### Evidence {#sensors-evidence}

- `source`: [V57AP IOHIDEventService PAC fixture extended with verified ambientLightSensorEvent binding.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/scripts/hid-event-service-24A446-v57ap.json)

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
- Bumped drivers/QcomSdx70Baseband to 44c105b \(\#36 / QcomSdx70Baseband\#7: RO-parent mkdir\_p EROFS fix, pre-MPSS IPA v5.5 bring-up, SMP2P ipa-clock-query, SM8550 QSB\_MAX\_READS=0x8c/COMP\_CFG/ROUTE/ep24+22/cold-boot 189 B INIT\_DRIVER; hardware-verified in fx\_t9 with bbfw rc=0 extracted=24 and IPA INIT\_DRIVER+0x35+0x22+0x27+0x23+publishWanRules\(9\)+0x24 acked in 210 ms\), to 4a9a8fe \(\#39 / QcomSdx70Baseband\#8: serialized RSC TCS 2 without IRQ bit 2, WDA dl\_bytes=63 rx limit parity, single V57AP AppleBasebandPCIMAVControl + BHI/MHI services + V57AP IORegistry properties\), and to 8d9ce4c \(\#40 / QcomSdx70Baseband\#9: removed stripped 24-entry slim Mav25.Release.bbfw staging in build-fuxi-runtime.py and prioritized stock OS /usr/standalone/update/Mav25.Release.bbfw containing all 27 entries including qdsp6sw.mbn/bbcfg.mbn/uefi.elf required by BBUEUR25UpdateSource::checkImagesForBootup, plus msgbuf log mirroring\), to 6ffd918 \(\#46 / QcomSdx70Baseband\#10: respawn abm-helper alongside CommCenter after first-boot .bbfw extraction\), and to 2a7c589 \(\#50 / QcomSdx70Baseband\#11: cx.lvl/mss.lvl proxy unvote on SMP2P handover + IRQ-driven worker\).

### Completion criteria {#baseband-completion}

- SDX70 MPSS, IPA v5.5 PDP data plane, Mav25 CommCenter, No-SIM clean No Service, voice callbacks, and GNSS LOC build and stage cleanly.

### Current limits {#baseband-limits}

- Carrier IMS/VoLTE provisioning and SIM lock state depend on device modem EFS partitions.

### Next action {#baseband-next_action}

- Test MPSS boot, SIM registration, cellular data, voice call routing, and GNSS lock on hardware.

### Evidence {#baseband-evidence}

- `source`: [Thin fuxi board adapter wiring UniXNU/QcomSdx70Baseband to UFS GPT/FAT, AppsSmmuLock, CS35L41 voice, and GNSS.](https://github.com/UniXNU/UniXNU-fuxi/blob/e328da952718671d83c14af42846dc8077fb3f76/package/ModemProbe.cpp)

</div>
