# Lenovo Legion Tab Y700 Gen 5 \(TB323FU / baldur, SM8850P\): iPadOS 27.0.1 bring-up merging y700g5-macos UEFI/storage with UniXNU-wuji iPadOS 27 support \(PiPiGaui\)

[PiPiGaui/UniXNU-baldur](https://github.com/PiPiGaui/UniXNU-baldur)

<div v-pre>

Lenovo Legion Tab Y700 Gen 5 \(TB323FU, SM8850P\). This fork focuses on macOS 27.3 \(26C5035r\) and retains iPadOS 27.0.1 \(24A446\) as the default profile. One local macOS image displayed the desktop without working pointer input. A later image panicked. Neither test establishes a reproducible boot from the published revision.

Source record: [porting.toml](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/porting.toml), `6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e`.

This page is generated from the device record.

| Area | Status |
| --- | --- |
| [Configuration](#configuration) | `host-verified` |
| [Firmware and boot](#firmware) | `implemented` |
| [CPU and interrupts](#cpu) | `implemented` |
| [Memory and DMA](#memory) | `planned` |
| [Storage and root](#storage) | `implemented` |
| [Display](#display) | `implemented` |
| [Input](#input) | `implemented` |
| [GPU](#gpu) | `implemented` |
| [Network](#network) | `implemented` |
| [Audio](#audio) | `implemented` |
| [Power](#power) | `implemented` |
| [usb](#usb) | `implemented` |
| [camera](#camera) | `implemented` |
| [Image assembly](#packaging) | `implemented` |
| [Diagnostics](#diagnostics) | `implemented` |
| [cellular](#cellular) | `not-applicable` |

## Configuration {#configuration}

`host-verified`

Components: `SoftwareAES`, `XnuPrelink`, `AppleKeyStoreState`.

### Hardware and dependencies {#configuration-inputs}

- The framework at 24d4779e28a6536f18d42bdcb1ea5ce8f5a09009 resolved both profiles. unixnu.lock pins XNU 12377.121.6 at ac9718fb1af618d5ce8678d0dc6e8a58f252216f.
- The TB323FU test unit reported ZUXOS 2.0.12.043. The upstream inventory and GPU firmware hashes describe 2.0.12.088. The platform has 16 GiB RAM, 512 GB UFS and a 1904 x 3040 dual-DSI LCD.

### Configuration {#configuration-configuration}

- Format 2 uses local feeds soc/sm8850 and package. Both profiles set 4096-byte CPU pages.
- ipados-27.0.1-24A446 selects baldur\_ipados27\_defconfig and iPad17,3 \(J820AP\). Patches run in arch, SoC, OS and device order.
- macos-27.3-26C5035r selects baldur\_macos\_defconfig and Mac17,11 \(K114cAP\). The pre-OS device patches follow the architecture series. The OS series precedes patches/xnu/core/series.

### Procedure {#configuration-procedure}

- From the framework checkout, run unixnu status --json with -D ../UniXNU-baldur and each full --os profile. Compare the resolved component graph, kernel archives, page size, patch paths and target partition.
- Run python3 scripts/porting-record.py check --device ../UniXNU-baldur and repeat with --base origin/main on committed changes.

### Development findings {#configuration-findings}

- With device revision 4d5d1c8 the macOS override resolves 10 components and 186 patches. The iPadOS default resolves 16 components and 111 patches. Each listed patch file was present.
- The macOS profile inserts native\_owner\_macos\_materialize\_library\_apple before patch 0013 adds the board hook. That call is part of the required kern\_exec.c context.
- Patch 0009 touches serial\_console.c on both systems. Check the console\_mirror context separately when changing the shared hunk.

### Completion criteria {#configuration-completion}

- Both profiles resolve their intended dependencies and apply all patches in order on a clean source tree. The device record covers all selected components and changed paths.

### Current limits {#configuration-limits}

- Configuration resolution does not apply patches. The P0 report records an earlier iPadOS build plan and predates the macOS changes in this fork.

### Next action {#configuration-next_action}

- Replay both patch series against the pinned XNU tree and retain the first failure with its framework and device commits.

### Evidence {#configuration-evidence}

- `host`: [Resolved macOS 26C5035r with the standalone userdata layout and 21 kernel archive entries.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/records/2026-12-23-host.md)
  Command: <code>python -B unixnu status --json --os macos-27.3-26C5035r -D ../UniXNU-baldur</code>. Revision: `4d5d1c84eede23c2b9b778871a1766c41430d6fb`.
- `host`: [Resolved iPadOS 24A446 with the unixnu partition and 13 kernel archive entries.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/records/2026-12-23-host.md)
  Command: <code>python -B unixnu status --json --os ipados-27.0.1-24A446 -D ../UniXNU-baldur</code>. Revision: `4d5d1c84eede23c2b9b778871a1766c41430d6fb`.
- `source`: [Selects profile-specific patch series, archive plans and storage layouts.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/board.toml)
- `source`: [Matches the macOS library materialization call before the board-specific code.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/patches/xnu/core/0013-baldur-source-storage-and-services-hooks.patch)
- `source`: [Upstream P0 and P1 build history, including the earlier iPadOS archive and display fixture changes.](https://github.com/buhuisi/UniXNU-baldur/blob/79c035eeaf789785fc4566c6850cba1ce188f8ed/porting.toml)

## Firmware and boot {#firmware}

`implemented`

Components: `DarwinBoot`.

### Hardware and dependencies {#firmware-inputs}

- Project-Silicium/Mu-Silicium at 08e225dcf92bf954fae48ac6eda3d2d572191d12 with its submodules.
- The TB323FU xbl\_config\_a layout specifies FD\_BASE 0xc6900000, FD\_SIZE 0x300000, UEFI stack 0xC6E0D000 \(0x40000\), framebuffer 0xFC800000 + 0x2B00000 \(1904x3040, stride 7616, a8r8g8b8\), boot\_a limit 100663296 bytes.

### Configuration {#firmware-configuration}

- The board.toml firmware section sets config = "baldur", dsc = "Platforms/Lenovo/baldurPkg/baldur.dsc", fd = "Build/baldurPkg/&\#123;target&\#125;\_CLANGPDB/FV/SILICIUM\_UEFI.fd", fd\_base = "0xc6900000", fd\_size = "0x00300000", boot\_partition\_max\_bytes = 100663296, preflight = \["scripts/sync-uefi-baldur.py"\].
- The firmware build selects BALDUR\_PHASE=2 and BUILDID\_STRING=baldur-macos27. The FD occupies 0x300000 bytes at 0xc6900000.

### Procedure {#firmware-procedure}

- Use scripts/sync-uefi-baldur.py to copy the open board overlay into the firmware checkout. The package preflight also runs this step.
- Record the resulting FD size and digest, BootShim output, GOP geometry and DarwinBoot handoff for the selected profile.

### Development findings {#firmware-findings}

- The platform package preserves the existing panel scanout. Stock Qualcomm DXE binaries can disable the clocks that sustain it.
- The local macOS 27.3 \(26C5035r\) image b1051d1ff14ed438 reached a visible desktop. Image identifiers in this record are boot image SHA-256 prefixes.

### Completion criteria {#firmware-completion}

- Firmware image builds from a clean format-2 checkout, enters UniXNU through BootShim/DarwinBoot, publishes the framebuffer and preserves the documented memory reservations inside the 3 MiB FD window.

### Current limits {#firmware-limits}

- A matching clean source revision and full firmware handoff log are missing for the local images. The gen80200 digests in proprietary-files.txt refer to the upstream 2.0.12.088 extraction. The 2.0.12.043 files require independent verification.

### Next action {#firmware-next_action}

- Build the FD from pinned checkouts and save its hash with the exact boot image, profile and menu parameters.

### Evidence {#firmware-evidence}

- `source`: [Defines the board-specific UEFI modules.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/firmware/Platforms/Lenovo/baldurPkg/baldur.dsc)
- `source`: [Stages the overlay in the Mu-Silicium checkout.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/scripts/sync-uefi-baldur.py)
- `source`: [Names the additional local touchscreen and audio firmware inputs.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/scripts/inject-baldur-firmware.py)

## CPU and interrupts {#cpu}

`implemented`

Components: `ArmDTPlatform`, `ArmCpu`.

### Hardware and dependencies {#cpu-inputs}

- The eight Oryon cores use cluster 0 MPIDRs 0x0, 0x100, 0x200, 0x300, 0x400, 0x500 \(6 cores\) and cluster 1 MPIDR 0x10000, 0x10100 \(2 cores, Aff2 = 1\).
- PSCI method smc, GICv3 distributor 0x17000000 \(0x10000\), redistributors 0x17080000 \(0x200000, stride 0x40000\), arch timer 19.2 MHz \(scaled macOS timebase 24 MHz\), IPI SGI 1.

### Configuration {#cpu-configuration}

- soc/sm8850/configs/sm8850.config enables ARM\_DT\_PLATFORM, ARMCPU, NATIVE\_ARCH\_TIMER and NATIVE\_PAN. sm8850.dtsi defines the 19.2 MHz timer and GIC.
- The default iPadOS series uses the SoC virtual timer and power-context patches. The macOS series supplies its own board patches and uses timebase-hz=24000000.

### Procedure {#cpu-procedure}

- Compile the board DTS and check each affinity against the MPIDR map. Record per-core scheduler, timer and IPI events during boot.

### Development findings {#cpu-findings}

- The architecture series already includes the AFF2 mask change. Reapplying the original SoC patch caused a context conflict in machine\_routines.c. The two remaining SoC patches are specific to the iPadOS build plan.
- Both board profiles select the local ArmCpu archive. A desktop image alone cannot confirm that every core reached the scheduler.

### Completion criteria {#cpu-completion}

- All 8 CPUs reach the scheduler checkpoint and timer/IPI handling works on every enabled core. All patches apply in order without conflicts.

### Current limits {#cpu-limits}

- No complete per-core interrupt and timer log is available for either profile.

### Next action {#cpu-next_action}

- Compare the observed affinity and timer rate for CPUs 6 and 7 with the low cluster, then check IPI delivery on all cores.

### Evidence {#cpu-evidence}

- `source`: [Provides the board CPU implementation.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurArmCpu/ArmCpu.cpp)
- `source`: [Lists the two SoC patches in the iPadOS chain.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/soc/sm8850/patches/xnu-12377/series)

## Memory and DMA {#memory}

`planned`

Components: `ArmSmmu4K`.

### Hardware and dependencies {#memory-inputs}

- The 16 GiB model has a contiguous 13 GiB high bank at 0x8c0000000..0xc0000000. The lower banks contain firmware reservations listed in device/memory-map-baseline.txt.
- splash\_region 0xfc800000..0xff300000 \(0x2b00000\), APPS SMMU 0x15000000 \(0x200000\), UFS SID 0x60, USB SID 0x40, GMU SID 0x5.

### Configuration {#memory-configuration}

- The board.hardware table sets dram\_base = "0x8c0000000", apps\_smmu = "0x15000000", apps\_smmu\_size = "0x200000", framebuffer\_base = "0xfc800000", framebuffer\_aperture = "0x2b00000".
- The payload.adt table sets owned\_memory\_size = "0x200000000" \(8 GiB inside the 13 GiB high bank\), owned\_memory\_excluded\_ranges = 64, owned\_memory\_outside\_ranges = 64.
- Component ArmSmmu4K provides 4 KiB GPU/IOMMU page tables beside the 4 KiB CPU pages. The memory section of hardware.toml describes the high DDR bank.

### Procedure {#memory-procedure}

- Cross-check dts/baldur.dts memory and reserved-memory nodes against device/memory-map-baseline.txt and hardware.toml.
- On device, dump the UEFI memory map to confirm the owned-memory window stays inside 0x8c0000000..0xc0000000 and avoids lcp\_dare.

### Development findings {#memory-findings}

- On y700g5-macos M2 the kernel ran with 13 GiB mapped and owned\_memory\_size = 0x200000000 \(8 GiB\). The baseline file confirms the high bank 0x8c0000000..0xc0000000 has no holes.
- The macOS override reserves low DMA windows at 0xb0000000 for Wi-Fi and 0xd0000000 for audio. The 8 GiB owned-memory range remains in the high bank.

### Completion criteria {#memory-completion}

- The DTS compiles and XNU boots with the documented carve-outs preserved and every declared DMA master reaches its buffer through the configured SMMU stream.

### Current limits {#memory-limits}

- Per-master DMA translation and isolation have yet to be measured. A successful root mount cannot validate the Wi-Fi, GPU or USB mappings.

### Next action {#memory-next_action}

- Compare the UEFI map and ADT reservations for the exact image, then check each stream ID against observed DMA addresses.

### Evidence {#memory-evidence}

Collect evidence using the next action.

## Storage and root {#storage}

`implemented`

Components: `VerifiedRoot`.

### Hardware and dependencies {#storage-inputs}

- UFS host ufshc@1d84000, PHY 0x1d80000, IRQ SPI 265, APPS SMMU SID 0x60, LUN 0 with 4 KiB logical blocks.
- Compare the device GPT to the selected profile before using the generated image. The two profiles use incompatible layouts.

### Configuration {#storage-configuration}

- The default iPadOS profile targets unixnu at LBAs 39216128 through 123871226 with 64 GiB of Data.
- The macOS 27.3 \(26C5035r\) override targets userdata at LBAs 5661480 through 123346687 with 128 GiB of Data. The kernel argument baldur-root-partition=userdata matches that target. Both layouts use 4096-byte LBAs.

### Procedure {#storage-procedure}

- Compare the resolved partition, block size and bounds to the test device. Check UFS link and read results before examining APFS mount messages and launchd.

### Development findings {#storage-findings}

- The local macOS image 4be16839ccac55da showed APFS mounting and launchd before the platform abort. This confirms progress past the mount stage for that image only.

### Completion criteria {#storage-completion}

- The intended root mounts, the expected userland starts and a Data file persists over a clean reboot.

### Current limits {#storage-limits}

- The standalone macOS layout overlaps Android user data. Neither Data persistence nor the default iPadOS root has a matching full test log.

### Next action {#storage-next_action}

- Capture the root volume selection and mount result with the image hash on a clean build. Check Data persistence separately.

### Evidence {#storage-evidence}

- `source`: [Defines separate target partitions for the default and override profiles.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/board.toml)
- `source`: [Implements UFS access.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurUfs/NativeUfs.cpp)
- `source`: [Provides the macOS storage startup path.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurSourceStorage/SourceStorage.cpp)

## Display {#display}

`implemented`

Components: `GopFramebuffer`.

### Hardware and dependencies {#display-inputs}

- CSOT 1904 x 3040 dual-DSI panel. The GOP framebuffer uses 7616 bytes per row in a8r8g8b8 format at 0xfc800000 with a 0x2b00000 aperture.

### Configuration {#display-configuration}

- The macOS 27.3 \(26C5035r\) profile includes GOP and DPU archives. Both published profiles request dpu-scanout=2. Refresh-rate arguments describe requests only.

### Procedure {#display-procedure}

- Record the chosen menu entry and actual kernel parameters. Check the firmware menu, console output and desktop independently. Keep the framebuffer mapped write-combine.

### Development findings {#display-findings}

- Local boot image b1051d1ff14ed438 displayed the macOS desktop with dpu-scanout=1. The screen responded to the power button. An earlier dpu-scanout=2 attempt left the screen black.
- The previous iPadOS archive audit found 168 IOService slots and 211 legacy slots. The macOS fixture uses a different base prefix, so the build script checks relative slots.

### Completion criteria {#display-completion}

- A known frame appears with correct geometry and colors through GOP, then the OS console/boot UI renders and backlight/brightness control works.

### Current limits {#display-limits}

- A clean build has yet to reproduce the local result. Hardware composition, refresh rate, brightness levels and external output need separate measurements.

### Next action {#display-next_action}

- Compare scanout modes with the same kernel and capture the last visible frame and vblank counters. Keep MDSS reads gated on active display clocks.

### Evidence {#display-evidence}

- `source`: [Implements the board DPU path.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurDpuDisplay/BaldurDpu13.cpp)
- `source`: [Builds the GOP archive and validates the display interface against the OS fixture.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/scripts/build-baldur-gop-display.py)
- `source`: [Provides the early and late legacy display probes.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurGopDisplay/GopDisplayProbe.cpp)

## Input {#input}

`implemented`

Components: `QcomGeniSpi`.

### Hardware and dependencies {#input-inputs}

- NT36536 on QUP4 SE0 \(SPI19\) with GPIOs 48 through 51 for SPI, GPIO 158 for IRQ and GPIO 66 for reset. The controller uses novatek\_ts\_fw.bin.
- Volume up uses TLMM GPIO 101. Power and volume down use PMK8850 PON. Use TLMM at 0x0f100000 on TB323FU. Reads at 0x0f000000 can reset the board.

### Configuration {#input-configuration}

- The macOS override includes build-baldur-touch.py and touch=1. The default iPadOS configuration selects QcomGeniSpi separately.

### Procedure {#input-procedure}

- Capture the SPI clock state, firmware transfer, controller ID and first contact frame. Trace one contact through HID to pointer movement. Test the physical keys separately.

### Development findings {#input-findings}

- The local macOS 27.3 \(26C5035r\) desktop build b1051d1ff14ed438 responded to volume and display buttons but did not respond to touch.
- A later local build 4be16839ccac55da logged SPI19 DMA startup and NT36536 probe rc=0 before a panic. No valid contact report was confirmed.

### Completion criteria {#input-completion}

- All three buttons produce the expected HID/PMU events and touches map to the 1904x3040 panel with stable contact IDs.

### Current limits {#input-limits}

- The two images included local changes. No verified touch gestures, pen events or iPadOS input reports are available.

### Next action {#input-next_action}

- With the USB host worker disabled, check raw tap, drag and lift reports and compare their coordinates with the 1904 x 3040 panel.

### Evidence {#input-evidence}

- `source`: [Configures SPI19 and starts touch and button processing.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurTouch/BaldurTouch.cpp)
- `source`: [Publishes board input to HID.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurTouch/BaldurHidInput.cpp)

## GPU {#gpu}

`implemented`

Components: `ArmSmmu4K`, `AdrenoPM4`, `AdrenoMetal`, `Adreno740`, `AdrenoFirmware`, `Sm8550Platform`.

### Hardware and dependencies {#gpu-inputs}

- SM8850P with Adreno 840v2 \(gen80200\). The four board-specific GMU, SQE, AQE and ZAP firmware inputs are identified by SHA-256 in proprietary-files.txt.

### Configuration {#gpu-configuration}

- AdrenoMetal depends on Adreno740 and AdrenoPM4. Adreno740 also pulls in Sm8550Platform, AdrenoFirmware and ArmSmmu4K. feeds.toml pins the platform kit path.
- Both profiles map the Adreno740 archive requirement to build-baldur-a840.py. The macOS 27.3 \(26C5035r\) runtime selects m2v with gpu\_addon=true. The default iPadOS profile keeps gpu\_addon and appsync disabled.

### Procedure {#gpu-procedure}

- Match local gen80200 files against the TB323FU hashes. Stage the Turnip inputs in the framework checkout, then check the GPU archive, firmware load, submission and fence results.

### Development findings {#gpu-findings}

- The dependency graph includes Adreno740 for the shared interface. The device archive supplies the A840 implementation. An on-screen desktop does not establish Metal acceleration.
- A device-local patches/mesa directory previously shadowed the framework patch module. The staging script uses the framework checkout.

### Completion criteria {#gpu-completion}

- GPU firmware loads through the addon, PM4 submissions complete over 4 KiB GPU SMMU mappings, fences signal and a known frame renders and presents.

### Current limits {#gpu-limits}

- GPU initialization, clock votes, command completion and hardware presentation are unverified on the public revision.

### Next action {#gpu-next_action}

- Capture a known GPU submission, its fence completion and the displayed result on the same boot.

### Evidence {#gpu-evidence}

- `source`: [Provides A840 hardware setup and GPU clock requests.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurA840/BaldurA840Core.c)
- `source`: [Maps the catalog archive to the A840 builder.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/board.toml)
- `source`: [Records the TB323FU firmware source and four SHA-256 digests.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/proprietary-files.txt)
- `source`: [Stages Turnip inputs for m2v.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/scripts/stage-baldur-a840-mesa.py)

## Network {#network}

`implemented`

Components: `QcaBluetooth`.

### Hardware and dependencies {#network-inputs}

- WCN7860 Wi-Fi on PCIe0 with a 128 MiB DMA pool at 0xb0000000. Bluetooth uses QUP3 SE5 HSUART \(SPI 587, SID 0x04c3\).

### Configuration {#network-configuration}

- macOS 27.3 \(26C5035r\) sets wifi=3 and bluetooth=1 and includes both userspace builders. iPadOS 27 selects QcaBluetooth but leaves the runtime hooks unset.

### Procedure {#network-procedure}

- Check PCIe link, firmware reads, DMA and interrupt counts before testing Wi-Fi traffic.
- Check UART initialization and HCI responses before pairing.

### Development findings {#network-findings}

- The Wi-Fi loader searches modem\_a then modem\_b on UFS LUN 4 through the read-only board adapter.

### Completion criteria {#network-completion}

- Wi-Fi associates and passes traffic in both directions. A Bluetooth peripheral pairs and reconnects.

### Current limits {#network-limits}

- Firmware loading, interface registration, packet transfer and pairing remain unverified on TB323FU.

### Next action {#network-next_action}

- Capture the PCIe endpoint ID, selected firmware files and first HCI response on the same boot.

### Evidence {#network-evidence}

- `source`: [Connects the Wi-Fi and Bluetooth startup calls to the board and exports LUN 4 reads.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurWireless/BaldurWirelessGlue.cpp)
- `source`: [Selects the modem slot and reads the firmware store.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurWireless/wuji_wifi_stage2.cpp)

## Audio {#audio}

`implemented`

### Hardware and dependencies {#audio-inputs}

- ADSP AudioReach, primary MI2S clocks, two AW882xx speaker amplifiers and the WCD9395 microphone codec.

### Configuration {#audio-configuration}

- macOS 27.3 \(26C5035r\) requests adsp=2 and audio=2 and packages BaldurAudio.driver for CoreAudio. The iPadOS 27 runtime omits the HAL builder.

### Procedure {#audio-procedure}

- Check ADSP firmware startup and GLINK registration, then verify MI2S clocks and amplifier IDs.
- Test stereo playback and microphone capture separately.

### Development findings {#audio-findings}

- The board releases the codec reset on GPIO 161 and starts the audio worker before ADSP startup to register the adsp\_apps channel in time.

### Completion criteria {#audio-completion}

- Both speaker channels reproduce the 48 kHz test signal, the microphone records a sample, and streams restart cleanly.

### Current limits {#audio-limits}

- No confirmed DSP handshake, audible playback or microphone recording on this device.

### Next action {#audio-next_action}

- Record the GLINK handshake and AudioReach graph result, then compare speaker output with CoreAudio stream activity.

### Evidence {#audio-evidence}

- `source`: [Orders codec reset, audio worker startup and ADSP startup.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurAudio/BaldurAudioGlue.cpp)
- `source`: [Builds the CoreAudio plug-in from hal/.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/scripts/build-baldur-audio-hal.py)

## Power {#power}

`implemented`

### Hardware and dependencies {#power-inputs}

- RPMh regulator votes, SPMI v8 PMIC access, TLMM, and SCMI performance domains for the two Oryon clusters.

### Configuration {#power-configuration}

- The board sets vmm-present=1 and sleep-disabled=1. macOS 27.3 \(26C5035r\) includes BaldurPlatformIpc. The iPadOS 27 archive list omits it.

### Procedure {#power-procedure}

- Check platform IPC initialization, then compare requested and reported performance levels for each cluster. Track display blanking separately from system sleep.

### Development findings {#power-findings}

- board.toml supplies cpufreq=1. The board governor reads baldur-cpufreq and initializes its mode to 2 before parsing that argument.

### Completion criteria {#power-completion}

- Confirm regulator requests and CPU frequency changes, validate battery units and charger state, and record each supported sleep transition.

### Current limits {#power-limits}

- A local macOS build responded to the screen button. Battery reporting, thermal control and system suspend remain unverified.

### Next action {#power-next_action}

- Log the parsed governor mode and SCMI domain readings under idle and load. Identify the firmware source and units for battery readings.

### Evidence {#power-evidence}

- `source`: [Starts platform IPC and schedules CPU frequency control.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurPlatformIpc/BaldurPowerMgr.cpp)
- `source`: [Parses the board governor mode and accesses SCMI performance domains.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurPlatformIpc/BaldurScmiCpufreq.cpp)

## usb {#usb}

`implemented`

### Hardware and dependencies {#usb-inputs}

- DWC3 at 0x0a600000, SPI 133, SMMU SID 0x40, GPIO 30 USB 2.0 port mux, dual FSA4480 switches and PMIC UCSI.

### Configuration {#usb-configuration}

- Both profiles include early USB CDC. macOS 27.3 \(26C5035r\) also selects BaldurUsbDp with usb=1 and dp=3.

### Procedure {#usb-procedure}

- Check UCSI role and mux state on each connector, then trace PHY startup, xHCI enumeration and pointer events. Test DisplayPort separately on the bottom port.

### Development findings {#usb-findings}

- A docked mouse produced no pointer response on either USB-C port in local image b1051d1ff14ed438. Image 4be16839ccac55da logged DWC3 ready before a panic. Both identifiers are boot image SHA-256 prefixes.
- The usb argument controls the USB worker independently of early CDC and DisplayPort startup.

### Completion criteria {#usb-completion}

- A mouse enumerates and generates pointer events on each port. A bottom-port DisplayPort sink produces an image after reconnect.

### Current limits {#usb-limits}

- The local images include uncommitted changes. The panic cause, host enumeration and external display output remain unconfirmed.

### Next action {#usb-next_action}

- Compare boots with the USB worker enabled and disabled while keeping touch and DisplayPort settings fixed. Capture the fault PC and LR if the panic recurs.

### Evidence {#usb-evidence}

- `source`: [Controls DWC3 role selection and starts the USB worker separately from DisplayPort.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurUsbDp/BaldurUsb.cpp)
- `source`: [Implements DisplayPort startup and link handling.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurUsbDp/BaldurDp.cpp)

## camera {#camera}

`implemented`

### Hardware and dependencies {#camera-inputs}

- Rear S5KJNS on CCI0 and CSIPHY3, front GC08A8 on CCI2 and CSIPHY2, sensor reset lines and 19.2 MHz master clocks.

### Configuration {#camera-configuration}

- macOS 27.3 \(26C5035r\) sets cam=1 and includes BaldurCamera. The default iPadOS 27 profile omits this archive.

### Procedure {#camera-procedure}

- Read both sensor IDs over CCI, check changing RAW10 frames on each CAMSS path, then test YUY2 capture through virtual UVC.

### Development findings {#camera-findings}

- The RAW10 conversion selects GRBG for the rear sensor and RGGB for the front sensor. Each stream needs its own color check.

### Completion criteria {#camera-completion}

- Both cameras deliver changing frames with correct colors and can restart after closing the capture application.

### Current limits {#camera-limits}

- Sensor detection, frame DMA and macOS camera capture remain unverified.

### Next action {#camera-next_action}

- Record CCI reads for the expected rear ID 0x38ee and front ID 0x08a8 before testing streaming.

### Evidence {#camera-evidence}

- `source`: [Handles sensor startup and RAW10 to YUY2 conversion.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurCamera/BaldurCamss.cpp)
- `source`: [Defines the virtual UVC interface for macOS.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurCamera/BaldurVirtualUvc.cpp)

## Image assembly {#packaging}

`implemented`

### Hardware and dependencies {#packaging-inputs}

- A recursive UniXNU checkout, Mu-Silicium, matching OS inputs and a local platform seed. The firmware preflight copies this device overlay.

### Configuration {#packaging-configuration}

- scripts/package.sh maps --os macos to macos-27.3-26C5035r and --os 27 to ipados-27.0.1-24A446. The workflow passes the selected GPU backend explicitly.
- The macOS image uses a 256 MiB payload budget and UEFI chunks for the ramdisk. The board boot image limit is 100663296 bytes. The iPadOS payload budget is 176 MiB.

### Procedure {#packaging-procedure}

- Run the command previews in records/2026-12-23-host.md. For the macOS m2v target, stage the Mesa inputs as shown in README.md.
- Use the package workflow or scripts/package.sh on a prepared build host. Record all revisions and the payload and boot image hashes.

### Development findings {#packaging-findings}

- The dry runs selected the expected profiles. The wrapper prints 16k for both OS aliases unless explicitly overridden, while both base defconfigs disable CONFIG\_XNU\_ARM64\_16K\_PAGES. The parsed board page size is 4096.

### Completion criteria {#packaging-completion}

- A clean build produces the payload and a boot image within the partition limit. Verify the generated kernel page size and archive set.

### Current limits {#packaging-limits}

- The 2026-12-23 host checks covered command selection. The local desktop and panic images cannot be reproduced from these checks alone.

### Next action {#packaging-next_action}

- Build the macOS override on a supported host from a clean revision. Keep the build log, final kernel config and image hashes together.

### Evidence {#packaging-evidence}

- `host`: [Preview selected macos-27 and m2v. No image was built.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/records/2026-12-23-host.md)
  Command: <code>bash scripts/package.sh --dry-run --os macos --gpu-backend m2v --unixnu ../UniXNU --uefi ../uefi-baldur</code>. Revision: `4d5d1c84eede23c2b9b778871a1766c41430d6fb`.
- `source`: [Specifies the firmware checkout, staging and package arguments.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/.github/workflows/package.yml)
- `source`: [Resolves the profile and invokes unixnu release.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/scripts/package.sh)

## Diagnostics {#diagnostics}

`implemented`

### Hardware and dependencies {#diagnostics-inputs}

- Stock serial console disabled. Diagnostics rely on the UniXNU/DarwinBoot/BaldurEarlyConsole paths \(USB CDC console via DWC3 0x0a600000, qscratch 0x0a6f8800, GCC page 0x139000, IRQ 133, SMMU SID 0x40\).
- The stock device baseline is in device/host-probe-20261220.txt. scripts/win-edl-readonly.py is the read-only helper.

### Configuration {#diagnostics-configuration}

- board.toml \[payload\] kernel\_args carry baldur-early-console=1, baldur-usb-cdc=1, stderr-log=1, debug=0x14e.
- tools/ci\_audit.py performs offline repo checks. The M2, M3 and M4 documents under docs/ describe logging and handoff.

### Procedure {#diagnostics-procedure}

- python3 tools/ci\_audit.py \(offline\).
- Run scripts/probe-device.sh for the Android baseline. Capture the boot arguments and exception registers on the target OS.

### Development findings {#diagnostics-findings}

- Local macOS 27.3 \(26C5035r\) boot image 4be16839ccac55da logged APFS, launchd, NT36536 probe rc=0 and DWC3 ready before ESR 0x96000010. The visible caller identifies the panic path. The offending instruction remains unknown.
- The local panic image had early CDC disabled while the USB host worker remained enabled. These are separate controls.
- The later local boot image 9103401debbc2dad returned to Fastboot before the UniXNU menu. This result provides no evidence about kernel driver behavior.

### Completion criteria {#diagnostics-completion}

- Each claimed milestone has a reproducible command, a matching source/image revision and an accessible result. Firmware and kernel logs are captured from first boot.

### Current limits {#diagnostics-limits}

- These observations refer to local images by SHA-256 prefix. They lack a clean matching source commit and a full public capture, so no device-verified status is assigned.

### Next action {#diagnostics-next_action}

- Record the exception PC, LR, ESR and FAR alongside the kernel revision. Change one input path at a time to isolate the regression.

### Evidence {#diagnostics-evidence}

- `source`: [Provides the board early console.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/package/BaldurEarlyConsole/baldur_early_console.c)
- `source`: [Collects baseline Android device information.](https://github.com/PiPiGaui/UniXNU-baldur/blob/6731bcf2aaf54d67d1605c7ed7d73453a9f6b78e/scripts/probe-device.sh)

## cellular {#cellular}

`not-applicable`

### Hardware and dependencies {#cellular-inputs}

- TB323FU is a Wi-Fi tablet with no SIM in the test configuration.

### Configuration {#cellular-configuration}

- No baseband component is selected in board.toml components.include. The modem region 0x8aa00000 seen in the stock /memory map belongs to the SoC firmware layout and is not used by this port.

### Procedure {#cellular-procedure}

- Check the model before selecting radio components.

### Development findings {#cellular-findings}

- The stock firmware still reserves modem-related carve-outs \(mpss\_region 0x8aa00000, q6\_mpss\_dtb\). Keep these firmware regions reserved.

### Completion criteria {#cellular-completion}

- The Wi-Fi variant needs no cellular service.

### Current limits {#cellular-limits}

- No modem firmware extraction, QRTR/QMI, SIM or data session work is planned for TB323FU.

### Next action {#cellular-next_action}

- No cellular bring-up is planned for this model.

### Evidence {#cellular-evidence}

Collect evidence using the next action.

</div>
