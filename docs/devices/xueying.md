# OnePlus Open \(CPH2551 / xueying\) SM8550 — macOS 27.3

[semmmlee/UniXNU-xueying](https://github.com/semmmlee/UniXNU-xueying)

<div v-pre>

Format 2 UniXNU port for OnePlus Open \(CPH2551 / xueying, SM8550\) targeting macOS 27.3 \(26C5035r, Mac17,11\) on unfolded inner display \(2440x2268\) with a dedicated 150 GiB unixnu GPT partition.

Source record: [porting.toml](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/porting.toml), `700eae7d52b1ae3b6db7218d6a33ea6646b87b4e`.

This page is generated from the device record.

| Area | Status |
| --- | --- |
| [Configuration](#configuration) | `implemented` |
| [Firmware and boot](#firmware) | `planned` |
| [CPU and interrupts](#cpu) | `implemented` |
| [Memory and DMA](#memory) | `planned` |
| [Storage and root](#storage) | `planned` |
| [Display](#display) | `implemented` |
| [Input](#input) | `implemented` |
| [GPU](#gpu) | `implemented` |
| [Network](#network) | `implemented` |
| [usb](#usb) | `implemented` |
| [Audio](#audio) | `implemented` |
| [Power](#power) | `implemented` |
| [video](#video) | `implemented` |
| [foldable](#foldable) | `implemented` |
| [Image assembly](#packaging) | `implemented` |
| [Diagnostics](#diagnostics) | `implemented` |

## Configuration {#configuration}

`implemented`

Components: `AppleKeyStoreState`, `SoftwareAES`.

### Hardware and dependencies {#configuration-inputs}

- SM8550-AB \(kalama\) SoC, macOS 27.3 \(26C5035r, Mac17,11\) default profile, UniXNU-sm8550-common pinned at commit 507be685956d29a7e0f256f44547b732618c5375.

### Configuration {#configuration-configuration}

- board.toml schema\_version = 2; board.name = xueying; board.soc = SM8550; board.os\_profile = macos-27.3-26C5035r; \[arch\] page\_size = 16384.
- feeds.toml pins sm8550 to UniXNU-sm8550-common 507be685956d29a7e0f256f44547b732618c5375; configs/xueying\_macos\_defconfig \(default\) and xueying\_macos\_4k\_defconfig provided.

### Procedure {#configuration-procedure}

- Run ./unixnu defconfig xueying\_macos\_defconfig -D ../UniXNU-xueying --os macos-27 from a macOS or Linux UniXNU checkout.
- Run ./unixnu fetch --os macos-27 and ./unixnu status --json --os macos-27 to verify resolved profiles, component dependencies, and patch order.

### Development findings {#configuration-findings}

- User targets macOS 27.3 \(26C5035r, Mac17,11\) on the unfolded 2440x2268 inner display.
- OnePlus Open board codename is xueying \(OP5973L1 / CPH2551; sibling OPPO Find N3 PHN110\).
- The device remains xueying. Its package is mounted at kits/sheng for the arm64e storage adapter. The boot image limit is 192 MiB under \[bootimg\].
- The package preflight exercises the optional interfaces and sequential store reads. Limit IPSW concurrency to 16 and surface all kernel linker symbol names on failure.
- Removed duplicate bootimg.dtb\_node for /reserved-memory/splash\_region \(0xB8000000+0x02B00000, cont\_splash\_region\) because both CPH2551's live DTB and dts/xueying-abl.dts already define it, avoiding FDT\_ERR\_EXISTS in upstream bootimg.py's fdtput -c.
- Wave-1 build \(de9b588\) passed all arm64e PAC vtable checks and displayed the native macOS 27.3 graphical boot progress bar on hardware via WindowServer.
- Wave-2 \(28b5953 + boot-init.img\) booted natively into the macOS 27.3 desktop \(616s uptime, 577 frames presented, 6332 Metal GPU jobs, 8-core EPSS scaling, BT 5.3 scanning 5766 BLE reports, 120 GiB persistent Data initialized with D st=3 and 368/368 addon files\).
- Wave-3 \(0ea8f04\) verified WCN7850 Wi-Fi 6E scanning 19 networks \(err=0\), Goodix GT9966 touch responding, and physical volume/power buttons working on hardware.
- Wave-3.1 \(d2b3ec1\) verified smooth zero-copy DPU direct scanout \(dpu-scanout=2\) and responsive GT9966 falling-edge touch logic; gFlip=5 rotated top-left to bottom-right, so touch-flip=6 \(90 deg CCW\) aligns axes exactly without recompiling the kernel.
- Wave 4 uses adsp=2 dp=3 usb=1 with PMIC-driven role changes. The ordinary command line is 997 bytes and retains touch-flip=6.
- Wave 4.8.1 drops the iPadOS-only aks-sls=3 override from macOS 27.3 kernel\_args \(matching upstream UniXNU-sheng PR \#144\) so AppleKeyStoreState reports default lock state 0 \(unlocked\) for Data Protection Keychain and ScopedBookmarkAgent \(cmdline 997 B -&gt; 987 B\).
- Wave 4.9 switches aks-data-identity=2 to aks-data-identity=1 \(matching upstream UniXNU-sheng PR \#307 read-only load of /private/var/.unixnu-aks-identity-v1 on upgrades, cmdline unchanged at 987 B\) alongside upstream AppleKeyStoreState PR \#10 \(92c55809\) software keybag login unlock fix.

### Completion criteria {#configuration-completion}

- All source pins resolve cleanly; unixnu status reports macos-27.3-26C5035r and the expected patch order.

### Current limits {#configuration-limits}

- Configured on a Windows host; macOS 27.3 build runs on the rented Apple M4 Mac host.

### Next action {#configuration-next_action}

- Fast-repack payload and boot.img on the M4 Mac with touch-flip=6 \(no kernel rebuild, no data-reset=1\) and test fastboot boot.

### Evidence {#configuration-evidence}

- `source`: [Added touch-flip=6 \(90 deg CCW\) override to kernel\_args for 30s payload/bootimg repack.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/board.toml)
- `source`: [Wave-3.1 \(d2b3ec1\) verified smooth DPU direct scanout and normal GT9966 touch logic on hardware.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/configs/xueying_macos_defconfig)

## Firmware and boot {#firmware}

`planned`

Components: `DarwinBoot`.

### Hardware and dependencies {#firmware-inputs}

- Bundled ./uefi-overlay \(and sibling ../uefi-xueying\) applied onto UniXNU/uefi-sheng, verified against dumped CPH2551\_16.0.5.1301\(EX01\) uefiplat.cfg and live Android DTB.

### Configuration {#firmware-configuration}

- board.toml \[firmware\] config = xueying, dsc = Platforms/OnePlus/xueyingPkg/xueying.dsc, fd = Build/xueyingPkg/&\#123;target&\#125;\_CLANGPDB/FV/SILICIUM\_UEFI.fd, header\_version = 4, uefi-chunks initrd.
- FD base 0xA7100000 size 0x300000 inside OEM 0xA7000000+0x400000 window; SecPagePoolCount = 0x1800; XUEYING\_VENDOR\_HW = 0 and USE\_CUSTOM\_DISPLAY\_DRIVER = 0 for initial SimpleFbDxe bring-up.

### Procedure {#firmware-procedure}

- Overlay uefi-overlay onto UniXNU/uefi-sheng \(automated in .github/workflows/package.yml\) and build firmware.
- Test with fastboot boot only \(OnePlus/Oplus EDL 9008 typically requires authorization\).

### Development findings {#firmware-findings}

- Dumped CPH2551 uefiplat.cfg confirms UEFI FD window 0xA7000000+0x400000, SecPagePoolCount = 0x1800, and PIL Reserved = 0x8A800000+0x18280000. FD base 0xA7100000 size 0x300000 matches uefi-sheng/aston.toml and SHENG\_RD\_MAILBOX\_ADDR 0xA70FF000.
- The package workflow applies the tracked UEFI overlay to the upstream firmware checkout.
- Added pure JSON upstream firmware manifests for WCN7850 Wi-Fi \(firmware/wcn7850/manifest.json\) and QCA Bluetooth \(firmware/bluetooth/manifest.json\); zero OEM binaries are committed.

### Completion criteria {#firmware-completion}

- SILICIUM\_UEFI.fd builds at 0xA7100000/0x300000 and boots the UniXNU menu on the unfolded inner display via fastboot boot.

### Current limits {#firmware-limits}

- UEFI build verified on M4 Mac; Wave-2 radio firmware manifests await M4 staging.

### Next action {#firmware-next_action}

- Build Wave-2 on the M4 Mac to stage pinned Wi-Fi/BT firmware into the addon.

### Evidence {#firmware-evidence}

- `source`: [FD base/size updated to 0xA7100000/0x300000 matching dumped OEM uefiplat.cfg window.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/uefi-overlay/Resources/Configs/xueying.toml)
- `source`: [Pinned upstream WCN7850 Wi-Fi firmware manifest \(no binaries\).](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/firmware/wcn7850/manifest.json)
- `source`: [Pinned upstream QCA Bluetooth firmware manifest \(no binaries\).](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/firmware/bluetooth/manifest.json)

## CPU and interrupts {#cpu}

`implemented`

Components: `ArmDTPlatform`, `ArmCpu`.

### Hardware and dependencies {#cpu-inputs}

- SM8550 8-core topology \(cpu0-2 Cortex-A510 E, cpu3-4 A715 P, cpu5-6 A710 P, cpu7 X3 P\), GICv3 at 0x17100000/0x17180000, EPSS cpufreq-hw at 0x17d91000/0x17d92000/0x17d93000, 19.2 MHz generic timer, PSCI 1.0 SMC.

### Configuration {#cpu-configuration}

- dts/xueying.dts inherits sm8550.dtsi and sets unixnu,cluster-type E/P for cpu0-2 and cpu3-7.
- Wave-2 links CpuFreqProbe.cpp, ThermalProbe.cpp, ThermalLevel.cpp, and BoardClock.cpp; cpufreq=4 enabled in kernel\_args.

### Procedure {#cpu-procedure}

- Confirm MPIDR affinities, GICv3 ranges, and PSCI method match the dumped OnePlus Open DTB.
- Boot Wave-2 kernel via fastboot boot and verify EPSS dynamic frequency scaling accelerates boot and UI.
- For Wave 4.7 run bash scripts/test-wave4.sh; its cpufreq\_host case exercises the pure HID boost renewal policy and the unchanged low-power/thermal caps.

### Development findings {#cpu-findings}

- Verified in live CPH2551 DTB: /soc/qcom,cpufreq-hw matches SM8550 EPSS bases 0x17d91000, 0x17d92000, 0x17d93000 identically to sheng/aston.
- Wave-1 \(de9b588\) ran slowly at low boot clock because CpuFreqProbe was not linked yet; Wave-2 enables cpufreq=4 plus ThermalProbe/ThermalLevel/BoardClock.
- Wave 4.4 adds ThermalOpen.h foldable cooling ceilings \(CPU 1728/1440/1200/960 MHz, GPU L4..L1, 6 C hysteresis, stale-sensor tier 2 fail-safe\) and vsync=30 to curb the 95-98 C soak seen in Wave 4.3.
- Wave 4.5 raises the foldable thermal curve to 76/83/89 C \(hold 70/77/83 C\), CPU ceilings to 2496/2054/1670/1210 MHz with d0 \(3x A510\) capped at 1555 MHz, GPU ceilings to L5/L4/L3/L1 and restores vsync=60; stale-sensor tier 2 fail-safe is retained.
- Wave 4.6 further relaxes only tier 0: d2 \(single Cortex-X3\) gets a 2956 MHz ceiling while d1 stays at 2496 MHz and d0 at 1555 MHz; hotter tiers fall back to the shared 2054/1670/1210 MHz ceilings. gCapKHz default rises to 2956000 so the higher d2 OPP is not prefiltered.
- Wave 4.7 adds one reversible HID boost renewal policy in CpuFreqSnapshot.h, consumed only at the existing boostEnd renewal site: normal mode keeps the full 1000 ms window for the first report after idle and for every report in an unbroken stream, and renews a discrete re-activation after a quiet gap \(default 32 ms\) while a boost is armed with 300 ms \(cpufreq-hid-renew-ms, 0 disables\). An explicit cpufreq-boost-ms restores the legacy full window for every report. Low-power/thermal-gentle remains capped at 200 ms; panel-off/thermal-off remains disabled; load, turbo, frame-floor and thermal votes are untouched. Baseline shares native\_hid\_input\_events\[6\] across on-screen keyboard taps, drags and scrolls \(native\_keyboard\_hid\_stats is only a zero fallback\), so the policy scopes shortening by report timing rather than claiming semantic keyboard detection; host logic only, no hardware speed or temperature gain is claimed.
- Wave 4.7.1 hardware log \(745 s, CPU peak 81.1 C, steady 49-55 C, 0 LMH, d0 321/321 and d1 456/456 saturated\) showed headroom under 89 C; Wave 4.8 aligns OpenCooling ceilings to exact 19.2 MHz LUT steps \(d0 1785.6/1555.2/1555.2/1209.6 MHz, d1 2707.2/2188.8/1670.4/1209.6 MHz, d2 2956.8/2476.8/1670.4/1209.6 MHz\) to eliminate the 76 C tier-1 cliff, and raises gCapKHz default to 2956800.
- Wave 5.1 \(c64e817, hardware-verified\) unlocks full SM8550-AB ceilings \(d0 2016/1785.6/1555.2, d1 2803.2/2476.8/2054.4/1555.2, d2 3187.2/2803.2/2323.2/1555.2, GPU L8/L6/L4/L2, 85/91/96 C hysteresis\), enables Cortex-X3 turbo, disables panel-off core parking/throttling so background AI/builds keep all 8 cores online while dark, and raises kern.maxvnodes to 131072 and vm\_compression\_limit to 327680 on 14.17 GiB RAM \(vsync=60 retained\).

### Completion criteria {#cpu-completion}

- All 8 CPU cores scale dynamically via EPSS and thermal/clock probes operate cleanly.

### Current limits {#cpu-limits}

- Wave 4.7 is host-checked only and has not been measured on hardware; the shared HID counter cannot semantically distinguish on-screen typing from drag/scroll, so the 300 ms / 32 ms timing values require device A/B comparison.

### Next action {#cpu-next_action}

- Temporarily boot Wave 4.7 and compare sustained typing, scrolling and background compile against Wave 4.6 \(boost counts/tails, responsiveness and temperatures\) before claiming any improvement.

### Evidence {#cpu-evidence}

- `source`: [SM8550 EPSS governor, thermal monitoring, and BoardClock added to Wave-2 build; Wave 4.7 wires the pure HID boost renewal helper at the former boostEnd renewal site.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/CpuFreqProbe.cpp)
- `source`: [Wave 4.7 adds sheng\_cpufreq\_hid\_boost\_report with 300 ms default renewal, 32 ms quiet-gap scope, explicit cpufreq-boost-ms override, and low-power/panel-off guards.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/CpuFreqSnapshot.h)
- `source`: [Deterministic host coverage for first full boost, sustained typing renewals, idle fallback, uninterrupted drag/scroll tail, explicit override, disabled renewal, low power, panel-off and thermal caps.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/tests/cpufreq_host.cpp)

## Memory and DMA {#memory}

`planned`

Components: `ArmSmmu4K`.

### Hardware and dependencies {#memory-inputs}

- Reconciled CPH2551\_16.0.5.1301\(EX01\) uefiplat.cfg and live Android DTB /memory \(16 GiB\) and /reserved-memory; apps\_smmu at 0x15000000 and gpu\_smmu at 0x03DA0000; 16 KiB CPU + 4 KiB GPU hybrid page tables.

### Configuration {#memory-configuration}

- \[arch\] page\_size = 16384 and CONFIG\_XNU\_ARM64\_16K\_PAGES=y \(4 KiB optional in xueying\_ipados27\_4k\_defconfig\).
- dts/xueying.dts declares the single contiguous ADT handoff window \(0x80000000+0x80000000\) required by devicetree.py; uefi-overlay MemoryMapLib.c declares the full 16 GiB RAM map and all verified no-map carveouts.

### Procedure {#memory-procedure}

- Validate MemoryMapLib.c contiguity/alignment programmatically.
- Confirm XNU skips all firmware-owned carveouts and ArmSmmu4K handles 4 KiB GPU translations.

### Development findings {#memory-findings}

- Live CPH2551 dump showed PIL Reserved = 0x8A800000+0x18280000, adspslpi tail at 0xA2A80000+0x00800000, mpss\_dsm at 0xD4D00000+0x03300000, hwfence-shmem at 0xE6440000+0x002DD000, trust\_ui\_vm/oem\_vm under 0xF3800000+0x0C000000, and llcc\_lpi at 0xFF800000+0x00600000.
- Added package/AppsSmmuLock.h, SmmuBypass.h, ShengScm.&\#123;c,h&\#125;, QcomMdt.&\#123;c,h&\#125;, FatVolume.&\#123;c,h&\#125;, and MhiBoot.&\#123;c,h&\#125; for Wave-2 GPU/Wi-Fi/BT SMMU &amp; firmware loading.
- The Open modem FAT16 BPB reports 81920 sectors while GPT provides 76800 4096-byte sectors. Bound the exact modem geometry to 19193 full data clusters. Keep the general FAT reader strict.

### Completion criteria {#memory-completion}

- All reserved memory carveouts match the target device DTB and no CrashDump or translation fault occurs during kernel boot.

### Current limits {#memory-limits}

- Reconciled statically against device dump; Wave-2 SMMU/SCM helpers await M4 build and hardware test.

### Next action {#memory-next_action}

- Build Wave-2 on the M4 Mac and verify GPU/Wi-Fi SMMU contexts and SCM ZAP authentication.

### Evidence {#memory-evidence}

- `source`: [Silicon-verified CPH2551 memory map and carveouts reconciled against live DTB and uefiplat.cfg.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/docs/HARDWARE.md)
- `source`: [RAII lock wrapper for shared SM8550 apps\_smmu context bank access.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/AppsSmmuLock.h)
- `source`: [SM8550 SMMU bypass and helper headers staged for Wave-2 Wi-Fi/BT/GPU.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/SmmuBypass.h)

## Storage and root {#storage}

`planned`

Components: `ShengUfs`, `VirtioMmioBlock`, `VerifiedRoot`, `RamBlock`.

### Hardware and dependencies {#storage-inputs}

- SM8550 UFS controller \(0x01D84000\) and QMP PHY \(0x01D80000\), 4096-byte logical blocks, dedicated GPT partition named unixnu carved from the end of userdata.

### Configuration {#storage-configuration}

- board.toml \[userdata\] partition = unixnu, first\_lba = 84491008, last\_lba = 123812607, lba\_bytes = 4096 \(exact 150.00 GiB sda15\).
- ShengUfs, VirtioMmioBlock, VerifiedRoot, and RamBlock selected; payload.runtime data\_gib = 120.

### Procedure {#storage-procedure}

- Lossless online F2FS shrink via official UniXNU dual\_sys/f2fs-shrink.c \(F2FS\_IOC\_RESIZE\_FS\) shrunk sda14 from 454.93 GiB to 304.93 GiB.
- Dual-copy UEFI-order GPT write verified in Fastboot \(0x2580000000\) and after Android 16 reboot \(/dev/block/by-name/unixnu -&gt; /dev/block/sda15\).

### Development findings {#storage-findings}

- Dedicated 150.00 GiB unixnu GPT partition created cleanly without wiping Android userdata \(25s boot, Magisk intact\).
- The host builder reconstructs OS, SystemOS and App block tables from the selected IPSW and checks them against the shipped headers before assembling the unixnu image.
- Drop the Sheng userdata benchmark. Serve RamBlock readv through bounded NativeUfs store reads, stopping at the first failure.
- Extended the display SMMU window from four to eight 32 MiB slots. External DMA uses 4..6 with scratch at 7. No partition layout changes.

### Completion criteria {#storage-completion}

- UFS enumerates with correct capacity, reads the unixnu partition GPT cleanly, mounts rootfs, and persists Data writes across reboots.

### Current limits {#storage-limits}

- GPT split verified on Android/Fastboot; UniXNU ShengUfs has not yet booted on hardware.

### Next action {#storage-next_action}

- Verify the generated root image report and the dedicated unixnu geometry before any device test.

### Evidence {#storage-evidence}

- `source`: [Verified sda15 unixnu LBAs \(84491008..123812607, 4096 B/sector\) recorded.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/board.toml)

## Display {#display}

`implemented`

Components: `GopFramebuffer`.

### Hardware and dependencies {#display-inputs}

- Unfolded inner display: 2440x2268 @ 120 Hz, MDSS/MDP 0x0AE00000 \(hw 0x90000001\), dual VIG0 \(+0x5000\) + VIG1 \(+0x7000\) pipes, CTL0 \(+0x16000\), ABL framebuffer SRC0\_ADDR 0xB8000000 \(stride 9760, 0x02B00000\), apps\_smmu stream 0x1C00 \(CB4\), \~426 dpi \(7.82 inch\).

### Configuration {#display-configuration}

- CONFIG\_XNU\_NATIVE\_LEGACY\_DISPLAY=y; build-gop-legacy-display-27.py binds NativeLegacyDisplay and NativeGOPPresenter against legacy-display-26C5035r.json; kernel\_args use offline-legacy-gop=1, offline-legacy-cpu-present=1, offline-legacy-unit-scale=2, fb-bgra=1, vsync=60, vsync-fixed=1, gop-hw-vblank=0.

### Procedure {#display-procedure}

- Boot with the phone unfolded so ABL initializes the inner panel.
- Verify WindowServer starts and renders macOS 27.3 desktop at 2x HiDPI \(1220x1134 logical points on 2440x2268 GOP\) without vc-text overwrite.

### Development findings {#display-findings}

- Inner panel uses dual-pipe split \(two 1220 px halves\) with stride 9760 bytes \(2440 \* 4\). Reading unmapped MDP blocks outside the stock DT can hard-hang the SoC.
- Wave-2 \(28b5953 + boot-init.img\) reached the macOS 27.3 desktop with 577 frames presented and Adreno 740 executing 6332 Metal submissions with 0 hangs or faults.
- Wave-3 \(0ea8f04\) proved lag came from fb-gpu=1 having no NGP\_METHOD\_WAIT\_SWAP client in NativeMetal, causing every 22.1 MiB frame to fall back to uncached CPU copy into 0xB8000000 \(143-285 ms/frame\).
- Wave-3.1 enables SM8550 DPU zero-copy direct scanout \(dpu-scanout=2, sheng-dpu-scanout=2, fb-half=2, ca-triple-buffer=1, log-display=1\); xueying\_live.dtb confirms /soc/qcom,smmu\_sde\_unsec\_cb iommus = &lt;0x4b 0x1c00 0x2&gt;.
- Ported the SM8550 DP hotplug, EDID, link training and external framebuffer path using FSA4480 at 0x42 on 0x988000. No PS5169 transactions or orientation GPIO 11.
- The Open reported HPD and pin C but failed FSA4480 setup before AUX. Apply the live DT hub2 GPIO20/21 state, restore missing I2C timing only on a confirmed XO source, and record setup and transfer errors.
- The HID build inputs include the volume button chord header. The scanout configuration is unchanged.
- Wave 4.10 adds OpenPanel.cpp \(DSI0 0x0AE94000 MIPI DCS 0x51 3-byte big-endian DBV, normal range 16..3059, default 1638, level 0 true OLED black\), AppleARMBacklight.cpp \(PAC-safe AppleARMBacklight impersonation for macOS CoreBrightness slider + sheng\_display\_standby\_notify/sleepWake blanking\), BacklightProbe.cpp \(gated by backlight=1\), ButtonProbe.cpp power-button wake \(swallowing wake press so it never re-sleeps\), and TouchProbe.cpp panel-off touch suppression \(cmdline 987 B -&gt; 999 B\).

### Completion criteria {#display-completion}

- UEFI menu and XNU verbose console render cleanly on the unfolded inner panel at 2440x2268, followed by userland scanout and DCS 0x51 brightness control.

### Current limits {#display-limits}

- External DP display verified on hardware \(Wave 5.1, c64e817\). Inner display runs at 60 Hz with fb-gpu=1 and DCS 0x51 brightness/standby. Wave 6 enables ShengDpu9Backend \(dpu-ubwc=2 default\) and OpenDpuVblank \(dpu-vblank=1 default with 50 ms CMD/video fail-safe self-test\) plus ShengAls \(als=2 default\), awaiting hardware verification.

### Next action {#display-next_action}

- Build and temporarily boot Wave 6; verify open-dpu9 UBWC 4.0, open-vblank self-test mode/cnt, and open-als QSH ambient\_light behavior.

### Evidence {#display-evidence}

- `source`: [Wave-3.1 enables dpu-scanout=2, sheng-dpu-scanout=2, fb-half=2, ca-triple-buffer=1, and log-display=1.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/board.toml)
- `source`: [Wave-3 probes native\_touch\_probe\(\), sheng\_buttons\_probe\(\), and native\_hid\_input\_probe\(\) verified on hardware.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/LegacyDisplayProbe.cpp)
- `source`: [Wave 4.10 adds DSI0 DCS 0x51 OLED backlight/blanking with power-button wake and touch suppression.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/OpenPanel.cpp)
- `source`: [Wave 6 adds lean GIC SPI 83 VBlank provider with INTF\_1\_TEAR/VSYNC auto-detect and 50 ms fail-safe self-test.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/OpenDpuVblank.cpp)

## Input {#input}

`implemented`

Components: `QcomGeniSpi`, `ShengHidInput`, `ShengNovatekTouch`.

### Hardware and dependencies {#input-inputs}

- Inner touchscreen: Goodix GT9966 over SPI \(QUP1 SE4 spi@a90000, GPIO 44..47, ldob4 1800 mV, AVDD GPIO 10, RESET GPIO 24, IRQ GPIO 25, 22680x24400 panel coords, max 12 MHz\). Physical buttons: PMK8550 PON \(bit 7 Power, bit 6 RESIN VolUp\) and PM8550 GPIO 6 \(bit 0 active-low VolDown\).

### Configuration {#input-configuration}

- board.toml \[components\] includes QcomGeniSpi and ShengHidInput \(embedded in build-gop-legacy-display-27.py\); kernel\_args enable offline-hid-input=1, offline-hid-home=1, touch=4, touch-hid=1, touch-split=1, buttons=1, log-input=1.
- scripts/build-xueying-source-drivers.py compiles pinned NativeHidInput.cpp and GeniSpi.c with local GoodixGt9966.c, TouchProbe.cpp, and ButtonProbe.cpp without ShengNovatekTouch.

### Procedure {#input-procedure}

- Build Wave-3 on the M4 Mac to compile and PAC-audit NativeHidInput against scripts/hid-device-26C5035r.json.
- Test unfolded inner touchscreen response \(adjust touch-flip=N if axes need rotation/mirroring\) and Power/VolUp/VolDown buttons on macOS 27.3.

### Development findings {#input-findings}

- Verified in live CPH2551 DTB: inner touch is /soc/qcom,qupv3\_1\_geni\_se@ac0000/spi@a90000/goodix\_gt9966@0 \(goodix-gt9966, status=ok, max-num-support=10, panel-coords 22680x24400\); ShengNovatekTouch is NOT compatible.
- Verified in live CPH2551 DTB: /soc/qcom,spmi@c42d000/qcom,pmk8550@0/pon\_hlos@1300/resin maps to linux,code 0x73 \(KEY\_VOLUMEUP\) and /soc/gpio\_keys/vol\_up \(PM8550 GPIO 6\) maps to linux,code 0x72 \(KEY\_VOLUMEDOWN\), so ButtonProbe defaults gVolumeSwap = 1.
- Wave-3 hardware log \(0ea8f04, slot 270\): GT9966 and PMIC buttons both worked on hardware, but the level-low IRQ gate skipped 95.3% of falling-edge GPIO 25 pulses \(irq n=16682, reads=783, strokes stuck 133-166s\) and axes were rotated 90 deg CCW relative to landscape.
- Wave-3.1 removes the level-low gate in TouchProbe.cpp \(waking cleanly on falling-edge IRQs with 16 ms down fallback\) and defaults gFlip = 5 \(90 deg CW: \(32767 - y, x\)\).
- Wave 4.3 adds a volume chord on the pinned HID input work loop and seeds the macOS login window keyboard preference when absent. Verify both before relying on keyboard-free login.
- Wave 4.4 upgrades the volume chord to a 4-phase OpenShortcut sequence \(Option+Command+F5 with 35/85/35 ms spacing\) and disables touchEnabled on the primary \!touchOnly NativeHidInput when touch-split=1 so AppleUserHIDEventDriver routes Report 1 keyboard shortcuts without createEventForDigitizerCollection drops.

### Completion criteria {#input-completion}

- Physical buttons report cleanly and GT9966 multitouch contacts map accurately to the 2440x2268 inner display with clean release events.

### Current limits {#input-limits}

- Wave-3.1 falling-edge IRQ fix and gFlip=5 await M4 Mac rebuild and hardware test.

### Next action {#input-next_action}

- Rebuild Wave-3.1 on the M4 Mac and verify responsive 90 deg CW touch tracking in SHLOG001.

### Evidence {#input-evidence}

- `source`: [Clean BSD-2-Clause-Patent Goodix Berlin SPI protocol core verified on hardware \(625 frames decoded in Wave-3\).](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/GoodixGt9966.c)
- `source`: [Wave-3.1 fixes falling-edge GPIO 25 pulse handling and sets default gFlip = 5 \(90 deg CW\).](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/TouchProbe.cpp)
- `source`: [PMK8550/PM8550 buttons verified on hardware \(volume HUD appeared in Wave-3\).](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/ButtonProbe.cpp)

## GPU {#gpu}

`implemented`

Components: `Adreno740`, `NativeMetal`, `Sm8550Platform`, `AdrenoPM4`, `AdrenoFirmware`.

### Hardware and dependencies {#gpu-inputs}

- Qualcomm Adreno 740 \(0x03D00000\), GMU 740.1 \(0x03D6A000 / live DTB gmu@3d69000\), GPU SMMU \(0x03DA0000\), gpu\_micro\_code\_region@9b09a000+0x2000, OnePlus-signed a740\_zap.mbn \(12088 B, SHA-256 e9c73115... supplied out-of-tree via XUEYING\_GPU\_ZAP\).

### Configuration {#gpu-configuration}

- Adreno740 + NativeMetal selected \(gpu\_backend = native\); board.toml runs fetch-sheng-dts.py, fetch-adreno-inputs.py, prepare-sheng-gmu.py, prepare-sheng-gpu-smmu.py, prepare-sheng-gmu-votes.py, build-adreno740-kits.py, build-adreno740-accelerator.py, and build-gop-legacy-display-27.py.
- kernel\_args enable gpu-power=9, gpu-metal=1, fb-gpu=1, fb-bgra=1, gpu-dcvs=1, gpu-addon=1.

### Procedure {#gpu-procedure}

- Pass XUEYING\_GPU\_ZAP=/path/to/a740\_zap.mbn on the M4 Mac during package.sh \(binary never enters Git\).
- Boot Wave-2 via fastboot boot and verify GMU cold start, PAS 13 ZAP authentication, and NativeMetal desktop acceleration.

### Development findings {#gpu-findings}

- Verified in live CPH2551 DTB: gpu\_micro\_code\_region@9b09a000+0x2000, kgsl-smmu@3da0000, and gmu@3d69000 match SM8550 reference addresses identically.
- scripts/build-adreno740-kits.py embeds shared GMU/SQE firmware plus OnePlus Open's own a740\_zap.mbn verified against scripts/data/xueying-gpu-inputs.json.
- Wave 4.5 raises the GPU DCVS cooldown start to 86 C and the startup gpu-perf clamp to L5 \(475 MHz\); ThermalOpen supplies the per-tier GPU ceilings L5/L4/L3/L1.
- Wave 4.6 raises only the tier-0 GPU ceiling to L6 \(550 MHz\) and the startup gpu-perf clamp to L6; tiers 1..3 keep L4/L3/L1 and gpu-dcvs-max-c stays 86 C.
- Wave 4.7.1 hardware log \(745 s, GPU peak 64.7 C, 5223 DCVS changes between 220/550 MHz, 3758 frames waited &gt;= 8 ms\) motivated Wave 4.8: raise ThermalOpen GPU ceilings to L7/L5/L3/L1 \(615/475/348/220 MHz\), startup gpu-perf clamp to L7, and gpu-dcvs-idle-ms default from 80 to 250 ms while keeping gpu-dcvs-max-c at 86 C and gpu-dcvs-cpuss-cap at 1.

### Completion criteria {#gpu-completion}

- Adreno 740 initializes with HFI votes, authenticates ZAP via TrustZone, completes PM4 submissions over 4 KiB SMMU mappings, and accelerates macOS 27.3 UI via NativeMetal.

### Current limits {#gpu-limits}

- Wave-2 GPU build has passed static checks on Windows and awaits M4 Mac build and hardware boot.

### Next action {#gpu-next_action}

- Transfer 12 KB a740\_zap.mbn to M4 Mac, build Wave-2, and verify accelerated macOS 27.3 desktop.

### Evidence {#gpu-evidence}

- `source`: [GMU/SQE/ZAP firmware embedding wired using scripts/data/xueying-gpu-inputs.json \(no binary in Git\).](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/scripts/build-adreno740-kits.py)
- `source`: [Adreno 740 GMU/SQE/ZAP/NativeMetal power &amp; bring-up probe added.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/GpuPowerProbe.cpp)

## Network {#network}

`implemented`

Components: `Ath12kWifi`, `QcaBluetooth`.

### Hardware and dependencies {#network-inputs}

- Qualcomm WCN7850 Wi-Fi 6E \(PCIe0, PERST GPIO 94, CLKREQ GPIO 95, WAKE GPIO 96, WLAN\_EN GPIO 80\) and Bluetooth 5.3 \(BT\_EN GPIO 81, SW\_CTRL GPIO 82, UART 0x898000\), PMK8550 GPIO3 32.768 kHz sleep\_clk.

### Configuration {#network-configuration}

- Wave-2 enables Ath12kWifi \(wifi=5, awdl=1\) + QcaBluetooth \(bluetooth=1\) + ShengEthernet \(en0, ethernet=1\). board.toml configures wifi\_tool/bluetooth\_tool for macos27 using pinned upstream firmware manifests \(no OEM binaries in Git\).

### Procedure {#network-procedure}

- Build Wave-2 on the M4 Mac \(build-wifi-userspace.py and build-bluetooth-userspace.py stage pinned firmware and signed daemons into the GPU addon\).
- Boot Wave-2 and verify WCN7850 Wi-Fi 6E and Bluetooth 5.3 initialization.

### Development findings {#network-findings}

- Verified in live CPH2551 DTB: PCIe0 uses GPIO 94/95/96, iommu-map maps SID 0x1401 \(identical to NativeUfs.cpp:1048\), bt\_qca6490 uses WLAN\_EN GPIO 80, BT\_EN GPIO 81, SW\_CTRL GPIO 82.
- Wave-2 hardware log \(28b5953\): Bluetooth 5.3 works fully \(state=2 error=0 phase=7, 5766 BLE scan reports\). Wi-Fi PCIe0 enumerated \(id=011317cb, ep=110717cb\) and stopped at \[wifi-mhi\] step=-11 only because sheng-wifi=5 was missing from board.toml.
- Wave-3 adds sheng-wifi=5 to allocate the 64 MiB apps\_smmu DMA window for WCN7850.
- The macOS userspace staging tool also packages a separate login keyboard helper with its own launchd job. It does not depend on Wi-Fi connectivity.

### Completion criteria {#network-completion}

- en0 unblocks clocksyncd, WCN7850 associates over 802.11ax, and Bluetooth discovers BLE devices.

### Current limits {#network-limits}

- Bluetooth 5.3 hardware-verified; WCN7850 Wi-Fi 6E DMA fix \(sheng-wifi=5\) awaits Wave-3 hardware boot.

### Next action {#network-next_action}

- Build Wave-3 on the M4 Mac and verify \[wifi-mhi\] proceeds past step=-11 on hardware.

### Evidence {#network-evidence}

- `source`: [Added sheng-wifi=5 alongside wifi=5 after verifying PCIe0 iommu-map stream ID 0x1401 in xueying\_live.dtb.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/board.toml)
- `source`: [QcaBluetooth hardware-verified on CPH2551 with 5766 BLE scan reports.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/BluetoothProbe.cpp)

## usb {#usb}

`implemented`

Components: `QcomDwc3`.

### Hardware and dependencies {#usb-inputs}

- SM8550 DWC3 core \(0x0A600000\), Synopsys eUSB2 HS PHY \(0x088E3000\), PM8550B eUSB2 repeater \(SPMI SID 7, 0xFD00\), USB QMP PHY \(0x088E8000\).

### Configuration {#usb-configuration}

- QcomDwc3 adapted for OnePlus Open: qcom,param-override-seq tuning from xueying\_live.dtb \(&\#123;0x51,0x0e&\#125;,&\#123;0x53,0x06&\#125;,&\#123;0x54,0x03&\#125;,&\#123;0x57,0x06&\#125;\), Xiaomi PS5169 retimer \(i2c@a80000 addr 0x28 is NXP NFC qcom,sn-nci on xueying\) and orientation GPIO 11 removed, symmetric USB 2.0 High-Speed host enabled with usb=1 and UCSI.

### Procedure {#usb-procedure}

- Build QcomDwc3 against usb-xdci-26C5035r.json and usb-xhci-26C5035r.json inside build-gop-legacy-display-27.py.
- Boot with a USB-C mouse/keyboard attached and confirm IOUSBHostHIDDevice enumeration on the macOS 27.3 desktop.

### Development findings {#usb-findings}

- Verified in live CPH2551 DTB: /soc/qcom,spmi@c42d000/qcom,pm8550b@7/eusb2-repeater@fd00 uses qcom,param-override-seq &lt;0xe 0x51 0x6 0x53 0x3 0x54 0x6 0x57&gt;, and /soc/qcom,qupv3\_1\_geni\_se@ac0000/i2c@a80000/nq@28 is NXP NFC \(qcom,sn-nci\), not a PS5169 retimer.
- Disabling superSpeedInit\(\) keeps bring-up safe on symmetric USB 2.0 High-Speed for HID mouse/keyboard without touching NFC I2C or Xiaomi GPIOs.
- PMIC\_RTR\_ADSP\_APPS routes charger, UCSI and DP owners. USB\_OTG\_VBUS\_REGULATOR\_ENABLE requires a firmware event, a source-role USB partner and fresh dual-gauge data. A failed xHCI start no longer marks host applied.
- Wave 4 USB role discovery and DP Alt Mode stalled before PMIC GLINK started. Split the two volatile UCSI diagnostic stores to match the successful Mac build.
- Wave 4.1 reached ADSP stage 13 and xHCI on the Open. BC notified 0x50 while PMIC flags stayed at 0x61 and no peripheral enumerated. Wave 4.2 handles completion without a value echo, bounds AP retries and records the actual SET response for verification.
- Wave 4.2 saw USB product IDs before manual unplug. Wave 4.3 separates provisional children, registered devices, interfaces and media without holding the role lock during IORegistry traversal.
- Wave 4.6 identified a mouse and iPhone but did not register their interfaces. Use the OnePlus Open Android xHCI low-then-high split-register write order instead of the inherited high-then-low sequence.
- Wave 6 enables direct QMP USB3/DP combo PHY \(0x088e8000\) SuperSpeed mode \(usb-ss=1 default, usb-ss=0 fallback to USB 2.0 UTMI\) using TLMM GPIO 11 orientation serialized with qcom\_qmp\_set\_dp\_mode\(\) under gPhyMuxLock, without touching i2c@a80000 NXP NFC.

### Completion criteria {#usb-completion}

- USB-C mouse/keyboard enumerates reliably under AppleUSBXHCI and moves the cursor on the macOS 27.3 desktop.

### Current limits {#usb-limits}

- SuperSpeed QMP USB 3.0 path \(without PS5169 retimer\) awaits Wave 6 hardware verification with DP hotplug/unplug.

### Next action {#usb-next_action}

- Build and temporarily boot Wave 6; verify qcom-dwc3 usb3 qmp=1 log, SuperSpeed SSD/hub enumeration, both plug orientations, and DP Alt Mode coexistence.

### Evidence {#usb-evidence}

- `source`: [PM8550B repeater tuning updated to match xueying\_live.dtb.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/drivers/QcomDwc3/QcomEusb2Phy.h)
- `source`: [Removed Xiaomi PS5169 retimer \(NXP NFC conflict on i2c@a80000\) and forced safe USB 2.0 HS path.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/drivers/QcomDwc3/QcomDwc3.cpp)

## Audio {#audio}

`implemented`

### Hardware and dependencies {#audio-inputs}

- ADSP AudioReach SPF Secondary TDM \(GPIO 121 BCLK 6.144 MHz, 123 FSYNC 48 kHz, 124 DATA0\), 3x NXP TFA9873 B0 amplifiers on QUPv3 SE6 I2C \(0x34/0x35/0x36, resets GPIO 50/173/56\), WCD9385 codec.

### Configuration {#audio-configuration}

- audio=1 enables XueyingAudioProbe + ShengAudioService + CoreAudio ShengAudio.driver HAL \(OnePlus Open Speakers\); Wave4Battery skips read-only amp probe when audio \!= 0.

### Procedure {#audio-procedure}

- Bring up ADSP/GLINK/AudioReach Secondary TDM \(4-slot 32-bit 48 kHz, 6.144 MHz BCLK\), configure 3x TFA9873 B0 with 0x36 phase inversion and hardware/software protection, and publish ShengAudio for CoreAudio HAL.

### Development findings {#audio-findings}

- Verified in live CPH2551 DTB: i2c@a98000/tfa98xx@&\#123;34,35,36&\#125; \(nxp,tfa98xx, status=ok\). Amplifier 0x36 \(top-right\) is wired 180 degrees out of phase relative to 0x34 and 0x35 and requires sign inversion.
- Implemented Wave 5 triple-speaker playback stack \(GPR\_MAX\_PACKET=1024, pure AudioReach Secondary TDM 520 B graph open matching OpenAudio v1.0.0.39, calibrated TFA9873 B0 init with BYHWCLIP=0 and DCVOS=47 adaptive boost, 82 Hz HPF + C1 soft limiter + 2 ms fade-in/out, ShengAudioService IOKit user client, and macOS CoreAudio ShengAudio.driver HAL plug-in\) — hardware-verified on CPH2551 in Wave 5.1 \(c64e817\) with OnePlus Open Speakers playback and volume control working.
- Wave4Battery skips probeAmps\(\) when boot-arg audio \!= 0 so XueyingAudioProbe exclusively owns QUPv3 SE6 and reset GPIOs 50/56/173.
- Wave 5.2 adds WCD9385 TX SoundWire built-in microphone capture \(ldob15 1.8 V, GPIO 108 reset, PRM LPASS\_CORE/DCODEC/TX\_CORE\_MCLK, VA+TX macros, SWR TX 0x06d30000, MICBIAS3 2.75 V -&gt; AMIC3 -&gt; ADC2 -&gt; TX DEC0, AudioReach subgraphs 0x4e07/0x4e03, disjoint DMA half at 0xD0008000\) gated by optional audio-mic=1 default.

### Completion criteria {#audio-completion}

- All three TFA9873 speaker amplifiers play clean 48 kHz audio without clipping or phase cancellation; WCD9385 built-in microphone captures clean 48 kHz mono PCM.

### Current limits {#audio-limits}

- Triple-speaker playback and volume control are hardware-verified; WCD9385 microphone capture awaits Wave 5.2 hardware verification.

### Next action {#audio-next_action}

- Build and temporarily boot Wave 5.2; check xueying-mic log \(ready dev=1 peak/mean/nz\) and test recording in macOS Voice Memos / Sound Settings via existing ShengAudio.driver.

### Evidence {#audio-evidence}

- `source`: [Implements AudioReach Secondary TDM + 3x TFA9873 B0 + ShengAudio service integration.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/XueyingAudioProbe.cpp)

## Power {#power}

`implemented`

### Hardware and dependencies {#power-inputs}

- Dual ZY0602 fuel gauges, PMIC/RPMh rails, USB-C PD charging, EPSS CPU frequency scaling.

### Configuration {#power-configuration}

- board.toml \[adt.defaults.u32\] sets sleep-disabled = 1 until power management is implemented.

### Procedure {#power-procedure}

- Keep sleep-disabled = 1 during bring-up; read battery telemetry after ADSP/SMEM/GLINK bring-up.

### Development findings {#power-findings}

- OnePlus Open uses dual ZY0602 battery fuel gauges \(unlike single-gauge straight phones\).
- Added ShengPowerPolicy.cpp defining sheng\_power\_mode and IOPMrootDomain PM settings for Wave-2 CpuFreq/GpuPower/WifiNet probes; suspend remains disabled.
- Read ZY0602 registers at 0x55 on 0x880000 and 0x98c000. The macOS power source uses 69:31 weighting and registers after both gauges validate.
- Wave4Battery includes IOPlatformExpert.h so the compiler can convert the platform provider to IOService for attach and detach.
- The AP retry path keeps OTG dependent on a BC request, a safe gauge pair and UCSI source role. An ambiguous late enable response requires another disable transaction.
- Wave 4.10 fixes frozen battery percentage by adding GENI I2C recovery and a 6 ms per-phase poll window on both ZY0602 buses, reading mAh registers 0x10/0x12, publishing macOS 27.3 powerd keys \(AppleRawExternalConnected, AppleRawCurrentCapacity, BatteryData, ChargerData, AdapterDetails, Serial, BatteryHealth\), syncing IOPMrootDomain AC state, fixing temperature scale to 0.01 C, and removing the GaugeDataValid property that triggered dasd sandbox denials.
- Wave 7 adds safe ADSP PMIC GLINK standard USB-PD 9V / QC 2.0 9V + stepped ICL/FCC fast charging \(fastchg=1 default\) bounded by live CPH2551 DTB thermal/SOC/AICL limits \(pd\_input\_current\_charger\_ma=2000, pd\_temp\_normal\_fastchg\_current\_ma=3600, tbatt\_pdqc\_to\_5v\_thr=420, warm 35 C step-down, cold &lt; 5 C cap, hot &gt;= 45 C cap, non-standard QC 5V fallback\), reports real adapter V/I/W/family to macOS AdapterDetails, keeps charger errors strictly isolated from OTG state, and removes runtime kernel diagnostic boot arguments and sysctls for the milestone release.

### Completion criteria {#power-completion}

- Accurate combined battery percentage, voltage, current, safe ADSP PMIC GLINK standard PD/QC fast charging, and clean diagnostic-free milestone boot.

### Current limits {#power-limits}

- Fuel gauge and power-role behavior need hardware verification. Suspend stays disabled.

### Next action {#power-next_action}

- Cross-check both raw readings, mode and weighted SOC against stock telemetry.

### Evidence {#power-evidence}

- `source`: [Provides sheng\_power\_mode and IOPMrootDomain PM settings controller for Wave-2 kernel link.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/ShengPowerPolicy.cpp)

## video {#video}

`implemented`

Components: `QcomIris`.

### Hardware and dependencies {#video-inputs}

- Qualcomm SM8550 Iris VPU30 \(0x0AA00000, SPI 174, SIDs 0x1940/0x1947, video\_region@9bb00000+0x700000, TZ SCM PAS\_ID=9\) and OEM-signed vpu30\_4v.mbn \(supplied out-of-tree via /Users/Shared/unixnu-fw/vpu30\_4v.mbn or /private/var/ngpu/firmware/qcom/sm8550/sheng/vpu30\_4v.mbn\).

### Configuration {#video-configuration}

- QcomIris included in board.toml \[components\]; sheng-video=1 default \(sheng-video=0 disables\); C++23 volatile-safe VideoProbe.cpp + VideoToolboxProbe.cpp linked via build-gop-legacy-display-27.py.

### Procedure {#video-procedure}

- Stage out-of-tree vpu30\_4v.mbn \(SHA-256 recorded in proprietary-files.txt\) to /Users/Shared/unixnu-fw/vpu30\_4v.mbn on the macOS Data volume, build Wave 6, and boot via fastboot boot.

### Development findings {#video-findings}

- Verified in live CPH2551 DTB: /soc/qcom,vidc@aa00000 \(qcom,msm-vidc-iris3, SPI 0xae, pas-id=9\), video\_region@9bb00000+0x700000, aop\_cmd\_db\_region@81c60000+0x20000, non\_secure\_cb 0x1940, and non\_secure\_pixel\_cb 0x1947 match SM8550 reference identically.

### Completion criteria {#video-completion}

- Hardware H.264/HEVC decode plays cleanly through VideoToolbox.

### Current limits {#video-limits}

- Implemented in Wave 6; awaits build and hardware verification with out-of-tree vpu30\_4v.mbn.

### Next action {#video-next_action}

- Build and temporarily boot Wave 6; verify xueying-video ready/fw loaded logs and test VideoToolbox H.264/HEVC playback.

### Evidence {#video-evidence}

- `source`: [Wave 6 enables SM8550 Iris VPU30 with fallback firmware path /Users/Shared/unixnu-fw/vpu30\_4v.mbn and C++23 volatile fixes.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/VideoProbe.cpp)

## foldable {#foldable}

`implemented`

### Hardware and dependencies {#foldable-inputs}

- Cover display panel \(AC052 S 3 A0001, 1116x2484 on DSI1 @ 0x0AE96000 + VIG2/VIG3 @ 0x0AE09000/0x0AE0B000 scanning 0xB951C400\), cover touch controller, hinge hall sensor, and electrical panel-off controls.

### Configuration {#foldable-configuration}

- Initial bring-up targets the unfolded inner display; OpenPanel.cpp turns off the outer cover display automatically on boot \(cover-off=1 default, cover-off=0 disables\).

### Procedure {#foldable-procedure}

- Boot unfolded; open\_cover\_panel\_off\(\) verifies DISP\_CC gates and VIG2/VIG3 non-overlapping cover FB geometry, zeros the cover FB using volatile WC stores, and sends DSI1 DCS 0x51 0x00 0x00 + 0x28 + 0x10.

### Development findings {#foldable-findings}

- iPadOS/XNU has no native foldable dual-panel dynamic switching; booting unfolded keeps ABL output fixed on the inner 2440x2268 panel.
- Wave 5.1 \(c64e817, hardware-verified\) completely turns off the garbled outer cover display via cover FB clear + DSI1 DCS 0x51/0x28/0x10 sleep.

### Completion criteria {#foldable-completion}

- Cover panel safely turned off when unfolded.

### Current limits {#foldable-limits}

- Dynamic fold-state switching and hinge hall sensor remain deferred.

### Next action {#foldable-next_action}

- Keep cover-off=1 default for unfolded daily-driver use.

### Evidence {#foldable-evidence}

- `source`: [Wave 5.1 \(c64e817\) hardware-verified outer cover display turned off cleanly via cover FB clear + DSI1 DCS 0x51/0x28/0x10.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/package/OpenPanel.cpp)

## Image assembly {#packaging}

`implemented`

Components: `XnuPrelink`.

### Hardware and dependencies {#packaging-inputs}

- UniXNU scripts/package.sh template, XnuPrelink kit, XNU 12377 device patch series, and board kit metadata.

### Configuration {#packaging-configuration}

- board.toml \[package\] unixnu = ../UniXNU, \[package.defconfig\] maps ipados-27.0.1-24A446 to xueying\_ipados27\_defconfig.

### Procedure {#packaging-procedure}

- Run scripts/package.sh --dry-run --os 27 --page-size 16k --gpu-backend native on a Linux or macOS host with Python 3.11+.

### Development findings {#packaging-findings}

- scripts/package.sh is copied verbatim from UniXNU/templates/package.sh as required by UniXNU packaging rules.
- A Linux job checks the macOS package inputs before requesting the macOS host. The separate root disk stays local.
- Wave-2 \(28b5953 + boot-init.img\) passed all arm64e PAC vtable checks and booted to the live macOS 27.3 desktop on hardware.
- Wave-3 adds scripts/build-xueying-source-drivers.py, scripts/hid-device-26C5035r.json, and embeds ShengHidInput \(Goodix GT9966 + ButtonProbe + GeniSpi\) inside build-gop-legacy-display-27.py; check-package.py updated to verify all Wave-3 inputs.
- The package source check includes ADSP, GENI, PMIC, UCSI, QMP and external display sources. The display archive checks the external PAC vtable against 26C5035r.
- Wave 4.3 preflight checks ButtonChord.h and scripts/login-keyboard.c. Verify the signed helper and its launch daemon are included in the macOS addon along with the updated HID object.

### Completion criteria {#packaging-completion}

- Dry-run resolves paths and defconfig cleanly; full build produces kernel.macho, payload.img, and boot.img.

### Current limits {#packaging-limits}

- Wave-3 changes have passed static checks on Windows and await incremental rebuild on the rented M4 Mac with private XUEYING\_GPU\_ZAP.

### Next action {#packaging-next_action}

- Pull origin/main on the M4 Mac, run incremental Wave-3 rebuild reusing UniXNU/out/, and test fastboot boot \(no data-reset=1\).

### Evidence {#packaging-evidence}

- `source`: [Wave-3 builder adds HID/GT9966/buttons build and PAC vtable audit against hid-device-26C5035r.json.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/scripts/build-gop-legacy-display-27.py)
- `source`: [Expanded preflight checks for Wave-3 input files, scripts, archive ordering, and &lt;= 1000B cmdline.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/scripts/check-package.py)

## Diagnostics {#diagnostics}

`implemented`

### Hardware and dependencies {#diagnostics-inputs}

- Hardware reference dossier in docs/HARDWARE.md, repository README.md, AGENTS.md, and future fastboot/log outputs.

### Configuration {#diagnostics-configuration}

- Stage-A kernel\_args include -v, serial=3, debug=0x14e, and panic\_screen = true.

### Procedure {#diagnostics-procedure}

- Use fastboot boot for all testing; capture photos of UEFI/XNU framebuffer output and compare against HARDWARE.md checklists.

### Development findings {#diagnostics-findings}

- Documented differences between xueying, sheng, and aston in docs/HARDWARE.md so bring-up debugging starts from verified facts.
- BootLog and the associated diagnostics are sourced through the device package for the storage build.
- Use single-line BootLog imports for the UniXNU weak defaults generator and omit Sheng-only control sysctls and PMU sampling without their providers. BootOptional.h supplies typed fallbacks for the static link, with unsupported GOP handoff.
- USB logging is independent of battery publication. DP, PMIC and amplifier identity rows supplement raw battery and ADSP rows.
- The host suite now checks the Open modem FAT16 root, read limits, and invalid cluster links with synthetic data.
- Wave 4.2 reports PMIC SET completion and failure cause, plus DP switch probe, serial engine state and AUX progress.
- The usb enum row latches progress for each new host session. Bits 0 through 4 mean device, vendor ID, registered, interface and media. Bit 5 indicates the traversal budget was exhausted.
- Wave 4.7 extends scripts/test-wave4.sh with package/tests/cpufreq\_host.cpp; the reproducible host suite covers the new HID boost renewal policy in addition to the prior Wave-4 cases.

### Completion criteria {#diagnostics-completion}

- Reproducible logs and commands captured for each hardware milestone.

### Current limits {#diagnostics-limits}

- No hardware logs or unixnu.lock exist yet.

### Next action {#diagnostics-next_action}

- Run ./unixnu fetch on Linux/macOS to generate unixnu.lock and start logging bring-up milestones.

### Evidence {#diagnostics-evidence}

- `source`: [OnePlus Open hardware dossier and SM8550 diff table written.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/docs/HARDWARE.md)
- `source`: [Wave 4.7 host test entry point compiles and runs cpufreq\_host.cpp with the existing Wave-4 cases.](https://github.com/semmmlee/UniXNU-xueying/blob/700eae7d52b1ae3b6db7218d6a33ea6646b87b4e/scripts/test-wave4.sh)

</div>
