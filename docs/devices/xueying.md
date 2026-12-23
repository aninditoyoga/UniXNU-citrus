# OnePlus Open \(CPH2551 / xueying\) SM8550 — macOS 27.3

[semmmlee/UniXNU-xueying](https://github.com/semmmlee/UniXNU-xueying)

<div v-pre>

Format 2 UniXNU port for OnePlus Open \(CPH2551 / xueying, SM8550\) targeting macOS 27.3 \(26C5035r, Mac17,11\) on unfolded inner display \(2440x2268\) with a dedicated 150 GiB unixnu GPT partition.

Source record: [porting.toml](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/porting.toml), `529c30e9a72c0dbd1e4e06bbac5757547533190b`.

This page is generated from the device record.

| Area | Status |
| --- | --- |
| [Configuration](#configuration) | `implemented` |
| [Firmware and boot](#firmware) | `planned` |
| [CPU and interrupts](#cpu) | `planned` |
| [Memory and DMA](#memory) | `planned` |
| [Storage and root](#storage) | `planned` |
| [Display](#display) | `planned` |
| [Input](#input) | `planned` |
| [GPU](#gpu) | `planned` |
| [Network](#network) | `planned` |
| [Audio](#audio) | `planned` |
| [Power](#power) | `planned` |
| [video](#video) | `planned` |
| [foldable](#foldable) | `planned` |
| [Image assembly](#packaging) | `implemented` |
| [Diagnostics](#diagnostics) | `implemented` |

## Configuration {#configuration}

`implemented`

Components: `AppleKeyStoreState`.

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

### Completion criteria {#configuration-completion}

- All source pins resolve cleanly; unixnu status reports macos-27.3-26C5035r and the expected patch order.

### Current limits {#configuration-limits}

- Configured on a Windows host; macOS 27.3 build runs on GitHub Actions macos-26 or a macOS host.

### Next action {#configuration-next_action}

- Check the workflow for the exact revision before testing any image.

### Evidence {#configuration-evidence}

- `source`: [Format 2 board configuration updated to macos-27.3-26C5035r \(Mac17,11\) default.](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/board.toml)
- `source`: [Pinned UniXNU-sm8550-common source commit.](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/feeds.toml)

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

### Completion criteria {#firmware-completion}

- SILICIUM\_UEFI.fd builds at 0xA7100000/0x300000 and boots the UniXNU menu on the unfolded inner display via fastboot boot.

### Current limits {#firmware-limits}

- Firmware build has not yet been executed on macOS/Linux host or CI.

### Next action {#firmware-next_action}

- Run .github/workflows/package.yml on macos-26 \(or build locally in WSL2\) to produce SILICIUM\_UEFI.fd and boot.img, then test with fastboot boot.

### Evidence {#firmware-evidence}

- `source`: [FD base/size updated to 0xA7100000/0x300000 matching dumped OEM uefiplat.cfg window.](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/uefi-overlay/Resources/Configs/xueying.toml)

## CPU and interrupts {#cpu}

`planned`

Components: `ArmDTPlatform`, `ArmCpu`.

### Hardware and dependencies {#cpu-inputs}

- SM8550 8-core topology \(cpu0-2 Cortex-A510 E, cpu3-4 A715 P, cpu5-6 A710 P, cpu7 X3 P\), GICv3 at 0x17100000/0x17180000, 19.2 MHz generic timer, PSCI 1.0 SMC.

### Configuration {#cpu-configuration}

- dts/xueying.dts inherits sm8550.dtsi and sets unixnu,cluster-type E/P for cpu0-2 and cpu3-7.
- ArmDTPlatform and ArmCpu selected in board.toml; smp=1, armcpu-spi-ipi=1, armcpu-self-ipi=1 in kernel\_args.

### Procedure {#cpu-procedure}

- Confirm MPIDR affinities, GICv3 ranges, and PSCI method match the dumped OnePlus Open DTB.
- Boot Stage-A kernel via fastboot boot and verify all 8 CPUs, timer ticks, and IPIs.

### Development findings {#cpu-findings}

- SM8550 CPU topology and GICv3 layout are shared via UniXNU-sm8550-common dts/sm8550.dtsi.
- CpuFreqSnapshot.h provides diagnostic declarations only. Hardware frequency control remains untested.

### Completion criteria {#cpu-completion}

- All 8 CPU cores reach kernel entry and generic timer/IPI handling runs without stalls.

### Current limits {#cpu-limits}

- Not yet built or executed on hardware.

### Next action {#cpu-next_action}

- Verify CPU topology and GIC ranges against dumped device DTB during Stage-A bring-up.

### Evidence {#cpu-evidence}

- `source`: [SM8550 E/P cluster tags configured for cpu0-cpu7.](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/dts/xueying.dts)

## Memory and DMA {#memory}

`planned`

Components: `ArmSmmu4K`.

### Hardware and dependencies {#memory-inputs}

- Reconciled CPH2551\_16.0.5.1301\(EX01\) uefiplat.cfg and live Android DTB /memory \(16 GiB\) and /reserved-memory; apps\_smmu at 0x15000000 and gpu\_smmu at 0x03DA0000; 16 KiB CPU + 4 KiB GPU hybrid page tables.

### Configuration {#memory-configuration}

- \[arch\] page\_size = 16384 and CONFIG\_XNU\_ARM64\_16K\_PAGES=y \(4 KiB optional in xueying\_ipados27\_4k\_defconfig\).
- uefi-overlay MemoryMapLib.c and dts/xueying.dts declare contiguous 0x80000000..0x100000000 regions, all verified no-map carveouts, and 16 GiB high banks \(0x880000000+0x35700000, 0x8C0000000+0x340000000\).

### Procedure {#memory-procedure}

- Validate MemoryMapLib.c contiguity/alignment programmatically.
- Confirm XNU skips all firmware-owned carveouts and ArmSmmu4K handles 4 KiB GPU translations during Stage-A boot.

### Development findings {#memory-findings}

- Live CPH2551 dump showed PIL Reserved = 0x8A800000+0x18280000 \(8 MiB smaller than initial draft\), adspslpi tail at 0xA2A80000+0x00800000, mpss\_dsm at 0xD4D00000+0x03300000, hwfence-shmem at 0xE6440000+0x002DD000, trust\_ui\_vm/oem\_vm under 0xF3800000+0x0C000000, and llcc\_lpi at 0xFF800000+0x00600000.

### Completion criteria {#memory-completion}

- All reserved memory carveouts match the target device DTB and no CrashDump or translation fault occurs during kernel boot.

### Current limits {#memory-limits}

- Reconciled statically against device dump; not yet executed under XNU on hardware.

### Next action {#memory-next_action}

- Verify memory handoff and free-range map during Stage-1 UEFI / Stage-A XNU boot.

### Evidence {#memory-evidence}

- `source`: [Silicon-verified CPH2551 memory map and carveouts reconciled against live DTB and uefiplat.cfg.](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/docs/HARDWARE.md)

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

### Completion criteria {#storage-completion}

- UFS enumerates with correct capacity, reads the unixnu partition GPT cleanly, mounts rootfs, and persists Data writes across reboots.

### Current limits {#storage-limits}

- GPT split verified on Android/Fastboot; UniXNU ShengUfs has not yet booted on hardware.

### Next action {#storage-next_action}

- Verify the generated root image report and the dedicated unixnu geometry before any device test.

### Evidence {#storage-evidence}

- `source`: [Verified sda15 unixnu LBAs \(84491008..123812607, 4096 B/sector\) recorded.](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/board.toml)

## Display {#display}

`planned`

Components: `GopFramebuffer`.

### Hardware and dependencies {#display-inputs}

- Unfolded inner display: 2440x2268 @ 120 Hz, MDSS/MDP 0x0AE00000 \(hw 0x90000001\), dual VIG0 \(+0x5000\) + VIG1 \(+0x7000\) pipes, CTL0 \(+0x16000\), ABL framebuffer SRC0\_ADDR 0xB8000000 \(stride 9760, 0x02B00000\), apps\_smmu stream 0x1C00 \(CB4\), MIPI DCS 0x51 brightness.

### Configuration {#display-configuration}

- board.toml sets offline-legacy-gop=1 and fb-bgra=1; uefi-xueying sets PcdFrameBufferWidth=2440, PcdFrameBufferHeight=2268, PcdFrameBufferColorDepth=32.

### Procedure {#display-procedure}

- Boot with the phone unfolded so ABL initializes the inner panel.
- Verify UEFI SimpleFbDxe menu and early XNU verbose framebuffer text render with correct stride and colors.

### Development findings {#display-findings}

- Inner panel uses dual-pipe split \(two 1220 px halves\) with stride 9760 bytes \(2440 \* 4\). Reading unmapped MDP blocks outside the stock DT can hard-hang the SoC.

### Completion criteria {#display-completion}

- UEFI menu and XNU verbose console render cleanly on the unfolded inner panel at 2440x2268, followed by userland scanout and DCS 0x51 brightness control.

### Current limits {#display-limits}

- Single unfolded inner display only; cover display and fold switching are deferred to the foldable area.

### Next action {#display-next_action}

- Validate GOP framebuffer width, height, stride, and pixel format on hardware during Stage-1 UEFI bring-up.

### Evidence {#display-evidence}

- `source`: [Inner display MDP/pipe/framebuffer parameters documented.](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/docs/HARDWARE.md)

## Input {#input}

`planned`

### Hardware and dependencies {#input-inputs}

- Inner touchscreen: Goodix GT9966 over SPI \(QUPv3/GENI SE4, GPIO 44..47\). Physical power and volume buttons.

### Configuration {#input-configuration}

- board.toml \[adt.buttons\] defines hold, voldown, volup, home-button-type = 2. No touch driver component is selected yet.

### Procedure {#input-procedure}

- Use a USB-C hub with wired USB keyboard/mouse for initial bring-up.
- Later, confirm exact GT9966 SPI bus, interrupt/reset GPIOs, and PMIC supply from dumped xueying DTS and implement a clean XNU HID touch driver using QcomGeniSpi.

### Development findings {#input-findings}

- Verified in live CPH2551 DTB: inner touch is /soc/qcom,qupv3\_1\_geni\_se@ac0000/spi@a90000/goodix\_gt9966@0 \(goodix-gt9966, status=ok\); cover touch is /soc/qcom,qupv3\_2\_geni\_se@8c0000/spi@888000/goodix\_gt9916@0. ShengNovatekTouch is NOT compatible.
- The touch diagnostic headers do not supply a Goodix input driver.

### Completion criteria {#input-completion}

- Physical buttons report cleanly and GT9966 multitouch contacts map accurately to the 2440x2268 inner display with clean release events.

### Current limits {#input-limits}

- No GT9966 XNU touch driver exists yet; ShengNovatekTouch is intentionally excluded.

### Next action {#input-next_action}

- Extract GT9966 DTS node, IRQ/reset GPIOs, and rail names from the OnePlus Open Android DT.

### Evidence {#input-evidence}

Collect evidence using the next action.

## GPU {#gpu}

`planned`

Components: `Adreno740`, `NativeMetal`, `Sm8550Platform`, `AdrenoPM4`, `AdrenoFirmware`.

### Hardware and dependencies {#gpu-inputs}

- Qualcomm Adreno 740 \(0x03D00000\), GMU 740.1 \(0x03D6A000\), GPU SMMU \(0x03DA0000\), OnePlus-signed a740\_zap.mbn extracted from device vendor firmware.

### Configuration {#gpu-configuration}

- Adreno740 + NativeMetal selected \(gpu\_backend = native\); Sm8550Platform, AdrenoPM4, AdrenoFirmware, and ArmSmmu4K pulled in as dependencies.

### Procedure {#gpu-procedure}

- Pull OnePlus-signed a740\_zap.\* from the device's /vendor/firmware \(never commit it\).
- After Stage-A framebuffer boot works, enable GPU archive recipes and verify GMU HFI boot and NativeMetal rendering.

### Development findings {#gpu-findings}

- OnePlus Open uses the same SM8550 Adreno 740 silicon as sheng and aston; OEM-signed a740\_zap.\* binaries have been backed up locally outside Git.
- The source archive adds the Adreno submission, GMU context, SMMU and PM4 implementations before staging the accelerator. No Xiaomi firmware or board-specific voltage tables are embedded.

### Completion criteria {#gpu-completion}

- Adreno 740 initializes with HFI votes, completes PM4 submissions over 4 KiB SMMU mappings, and presents via NativeMetal.

### Current limits {#gpu-limits}

- Not yet wired into board archive recipes or tested on hardware; ZAP firmware must be extracted from device.

### Next action {#gpu-next_action}

- Validate OnePlus-specific power, firmware and display handoff on hardware before enabling acceleration.

### Evidence {#gpu-evidence}

- `source`: [SM8550 gpu, gmu, and gpu\_smmu nodes enabled from sm8550.dtsi.](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/dts/xueying.dts)

## Network {#network}

`planned`

### Hardware and dependencies {#network-inputs}

- Qualcomm WCN7850 Wi-Fi 6E \(PCIe0\) and Bluetooth 5.3 \(GENI UART\), PMK8550 GPIO3 32.768 kHz sleep\_clk, device board data / firmware extracted independently.

### Configuration {#network-configuration}

- dts/xueying.dts declares wlan \(qcom,wcn7850\) and bluetooth \(qcom,wcn7850-bt\) ADT nodes. Ath12kWifi and QcaBluetooth are deferred until post-Stage-A bring-up.

### Procedure {#network-procedure}

- Verify PCIe0 rails, PERST/wake GPIOs, and PMK8550 GPIO3 32.768 kHz sleep\_clk enablement before enabling Ath12kWifi.

### Development findings {#network-findings}

- On OnePlus Open, WCN7850 requires PMK8550 GPIO3 32.768 kHz sleep\_clk to avoid firmware credit stalls \(documented in oneplus-open-windows\).
- The source storage recipe uses the Wi-Fi and Bluetooth firmware interfaces without bundling OEM firmware.

### Completion criteria {#network-completion}

- WCN7850 enumerates, loads firmware, associates over 802.11ax, and Bluetooth discovers BLE devices.

### Current limits {#network-limits}

- Deferred until Stage-A boot, storage, display, and USB are working.

### Next action {#network-next_action}

- Extract WCN7850 board-2.bin/firmware metadata from device vendor image after Stage-A boot.

### Evidence {#network-evidence}

Collect evidence using the next action.

## Audio {#audio}

`planned`

### Hardware and dependencies {#audio-inputs}

- ADSP AudioReach SPF Secondary TDM \(GPIO 121 BCLK 6.144 MHz, 123 FSYNC 48 kHz, 124 DATA0\), 3x NXP TFA9873 B0 amplifiers on QUPv3 SE6 I2C \(0x34/0x35/0x36, resets GPIO 50/173/56\), WCD9385 codec.

### Configuration {#audio-configuration}

- Deferred; NativeIOA2Audio is not selected yet.

### Procedure {#audio-procedure}

- Bring up ADSP/GLINK/AudioReach first, then configure 4-slot 32-bit 48 kHz Secondary TDM and TFA9873 init.

### Development findings {#audio-findings}

- Verified in live CPH2551 DTB: i2c@a98000/tfa98xx@&\#123;34,35,36&\#125; \(nxp,tfa98xx, status=ok\). Amplifier 0x36 \(top-right\) is wired 180 degrees out of phase relative to 0x34 and 0x35 and requires sign inversion.
- ShengAudioAbi.h supplies declarations only. No audio output has been verified.

### Completion criteria {#audio-completion}

- All three TFA9873 speaker amplifiers play clean 48 kHz audio without clipping or phase cancellation.

### Current limits {#audio-limits}

- Deferred; not implemented for xueying yet.

### Next action {#audio-next_action}

- Document exact I2C/reset/ADSP routing from dumped xueying DTS after Stage-A boot.

### Evidence {#audio-evidence}

Collect evidence using the next action.

## Power {#power}

`planned`

### Hardware and dependencies {#power-inputs}

- Dual ZY0602 fuel gauges, PMIC/RPMh rails, USB-C PD charging, EPSS CPU frequency scaling.

### Configuration {#power-configuration}

- board.toml \[adt.defaults.u32\] sets sleep-disabled = 1 until power management is implemented.

### Procedure {#power-procedure}

- Keep sleep-disabled = 1 during bring-up; read battery telemetry after ADSP/SMEM/GLINK bring-up.

### Development findings {#power-findings}

- OnePlus Open uses dual ZY0602 battery fuel gauges \(unlike single-gauge straight phones\).
- ShengPowerPolicy.h is available to the diagnostic sources. Suspend remains disabled.

### Completion criteria {#power-completion}

- Accurate combined battery percentage, voltage, current, and safe thermal/charging behavior.

### Current limits {#power-limits}

- Power management and sleep are disabled during initial bring-up.

### Next action {#power-next_action}

- Keep sleep disabled through Stage-A and Stage-B bring-up.

### Evidence {#power-evidence}

Collect evidence using the next action.

## video {#video}

`planned`

### Hardware and dependencies {#video-inputs}

- Qualcomm SM8550 Iris VPU30 \(0x0AA00000, apps\_smmu CB12, SIDs 0x1940/0x1947, VIDEO\_CC\_PLL0 720 MHz, TZ SCM PAS\_ID=9\) and OEM-signed vpu30\_4v.mbn.

### Configuration {#video-configuration}

- Deferred; QcomIris is not selected in board.toml yet.

### Procedure {#video-procedure}

- After Stage-A and GPU bring-up, extract vpu30\_4v.mbn and integrate QcomIris.

### Development findings {#video-findings}

- OnePlus Open Iris VPU30 hardware matches the SM8550 reference block; vpu30\_4v.mbn has been backed up locally outside Git.

### Completion criteria {#video-completion}

- Hardware H.264/HEVC decode plays cleanly through VideoToolbox.

### Current limits {#video-limits}

- Deferred; not enabled yet.

### Next action {#video-next_action}

- Extract vpu30\_4v.mbn and validate VPU carveout address after Stage-A boot.

### Evidence {#video-evidence}

Collect evidence using the next action.

## foldable {#foldable}

`planned`

### Hardware and dependencies {#foldable-inputs}

- Cover display panel, cover touch controller, hinge hall sensor, and electrical panel-off controls.

### Configuration {#foldable-configuration}

- Initial bring-up strictly targets the unfolded inner display only.

### Procedure {#foldable-procedure}

- Always boot unfolded during Stages 0-3. Defer cover display, electrical panel-off, and fold-state switching to a later milestone.

### Development findings {#foldable-findings}

- iPadOS/XNU has no native foldable dual-panel dynamic switching; booting unfolded keeps ABL output fixed on the inner 2440x2268 panel.

### Completion criteria {#foldable-completion}

- Cover panel safely powered off when unfolded, or clean fold-state switching if implemented later.

### Current limits {#foldable-limits}

- Cover display and hinge sensor are out of scope for initial bring-up.

### Next action {#foldable-next_action}

- Confirm unfolded inner display behavior during Stage-1 UEFI testing before touching cover panel hardware.

### Evidence {#foldable-evidence}

Collect evidence using the next action.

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
- The 26C5035r XnuPrelink fixture requires \_unixnu\_kernel\_stack\_shift. Follow UniXNU-sheng stack\_init to derive it from the final allocation mask, keeping the original 16 KiB alignment and including guard pages for 4 KiB.

### Completion criteria {#packaging-completion}

- Dry-run resolves paths and defconfig cleanly; full build produces kernel.macho, payload.img, and boot.img.

### Current limits {#packaging-limits}

- Run 14 passed the final kernel link but stopped during prelink. Full image creation and device boot remain unconfirmed.

### Next action {#packaging-next_action}

- Confirm kernel, firmware and payload build together on the macOS host.

### Evidence {#packaging-evidence}

- `source`: [Standard UniXNU device packaging script installed.](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/scripts/package.sh)
- `source`: [Board kit metadata created for xueying.](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/package/Kit.toml)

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

### Completion criteria {#diagnostics-completion}

- Reproducible logs and commands captured for each hardware milestone.

### Current limits {#diagnostics-limits}

- No hardware logs or unixnu.lock exist yet.

### Next action {#diagnostics-next_action}

- Run ./unixnu fetch on Linux/macOS to generate unixnu.lock and start logging bring-up milestones.

### Evidence {#diagnostics-evidence}

- `source`: [OnePlus Open hardware dossier and SM8550 diff table written.](https://github.com/semmmlee/UniXNU-xueying/blob/529c30e9a72c0dbd1e4e06bbac5757547533190b/docs/HARDWARE.md)

</div>
