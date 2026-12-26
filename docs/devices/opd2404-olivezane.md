# OnePlus Pad Pro OPD2404 / OP5D77L1, native 16 KiB macOS port \(olivezane\)

[olivezane/UniXNU-caihong](https://github.com/olivezane/UniXNU-caihong)

<div v-pre>

OnePlus Pad Pro OPD2404 with Android 17 firmware 17.0.0.101\(CN01\), macOS only. The port of breezeczz \(83d6ea5, v519\) runs macOS 27.3.1 \(26C91\) from the stock userdata partition; the partition table is unchanged. Desktop, touch, magnetic keyboard, Wi-Fi, Bluetooth, sound, cameras, web video, charging and standby work on the tablet.

Source record: [porting.toml](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/porting.toml), `f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f`.

This page is generated from the device record.

| Area | Status |
| --- | --- |
| [Configuration](#configuration) | `device-verified` |
| [Firmware and boot](#firmware) | `device-verified` |
| [CPU and interrupts](#cpu) | `device-verified` |
| [Memory and DMA](#memory) | `device-verified` |
| [Storage and root](#storage) | `device-verified` |
| [Display](#display) | `device-verified` |
| [Input](#input) | `device-verified` |
| [keystore-state](#keystore-state) | `device-verified` |
| [GPU](#gpu) | `device-verified` |
| [Network](#network) | `device-verified` |
| [cellular](#cellular) | `not-applicable` |
| [Audio](#audio) | `device-verified` |
| [Power](#power) | `device-verified` |
| [video](#video) | `device-verified` |
| [camera](#camera) | `device-verified` |
| [usb](#usb) | `device-verified` |
| [Image assembly](#packaging) | `device-verified` |
| [Diagnostics](#diagnostics) | `device-verified` |

## Configuration {#configuration}

`device-verified`

Components: `ArmDTPlatform`, `ArmCpu`, `SoftwareAES`, `XnuPrelink`, `DarwinBoot`, `ShengUfs`, `VirtioMmioBlock`, `VerifiedRoot`, `RamBlock`, `GopFramebuffer`, `AppleKeyStoreState`.

### Hardware and dependencies {#configuration-inputs}

- UniXNU 429d337ca53c8f88759710c4daf35bd6ff502f5f, UniXNU-sheng cf36bb5d5086fda3b2e82a2c1682475118b3e7b0, UniXNU-sm8550-common 23b2049fcd9e30356161def84231334fb55ecca9, XNU ac9718fb1af618d5ce8678d0dc6e8a58f252216f.
- macOS 27.3.1 build 26C91; image hashes in board.toml \[root\].

### Configuration {#configuration-configuration}

- Native 16 KiB CPU pages, opd2404\_macos\_defconfig, isolated Linux arm64e compiler \(toolchain/README.md\).
- The kernel command line must stay below 1000 bytes and is nearly full.
- patches/xnu/edge-series adds the official macos-gpu-bundles-sandbox-map patch, which the pinned UniXNU does not have yet.

### Procedure {#configuration-procedure}

- source private/env.sh, then bash scripts/build\_first\_boot.sh. With --kernel the firmware is kept, with --payload-only the kernel too.

### Development findings {#configuration-findings}

- Newer UniXNU revisions do not accept the edits of this port, so its own clone sources/UniXNU stays pinned.
- The arguments -v and vc-text=1 slowed the start of this tablet to minutes and are left out.
- The kernelcaches of 26C62 and 26C91 are the same except for the UUID and the property lists, so the interface tables carry over.
- LaunchServices records programs on the Data volume as /System/Volumes/Data/..., because the volume is in an APFS container apart. Started like that, Firefox's web processes ended after a second: their sandbox names the long path, the kernel compares the short one. Started from /Applications they all run. patches/xnu/opd2404-exec-firmlink-path.patch gives a started program its short path; on the tablet all of Firefox's processes then stay alive.
- The kernel can show a directory of the add-on over one of the sealed system read-only \(macos-addon-sbin.patch\); opd2404-video-plugin-view.patch adds the video plug-ins to that list. check\_first\_boot.py compares the plug-in and looks for the path in the kernel.
- Apple account login needs three things: the profile's Mac17,11 identity with a serial and MLB in Apple's format \(pad\_adt\_identity.py, kept in ignored private/opd2404-apple-identity.json\), MLB and ROM in a V3 NVRAM bank, and the system name Mac OS X.
- Apple's login server answers 503 to a client that names itself macOS. opd2404-os-name-view.patch shows the add-on's coreos directory, with ProductName 'Mac OS X', over both places the name is read from. Its BuildID is fixed to 26C91 and has to be updated with the macOS version.

### Completion criteria {#configuration-completion}

- The pinned sources build a kernel that starts macOS to the desktop on this tablet.

### Current limits {#configuration-limits}

- The build runs on Linux with local inputs. .github/workflows/package.yml is still the unchanged template and cannot build this board.

### Next action {#configuration-next_action}

- Move to a newer UniXNU revision when breezeczz does.

### Evidence {#configuration-evidence}

- `device`: [Image 20261224-2315-photo-volume starts macOS 27.3 to the desktop from internal storage.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>bash scripts/build_first_boot.sh --kernel</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [macOS 27.3.1 \(26C91\) starts to the desktop from internal storage.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>sw_vers</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## Firmware and boot {#firmware}

`device-verified`

Components: `DarwinBoot`.

### Hardware and dependencies {#firmware-inputs}

- Stock uefi\_a, vendor\_boot\_b and dtbo\_b, firmware 17.0.0.101\(CN01\); hashes in proprietary-files.txt.
- Mu-Silicium fb4efb37b4ac289ce83ad94c7acb73defb87955c with firmware/ applied.

### Configuration {#firmware-configuration}

- DTB record 4 and DTBO record 1 of this tablet.
- The firmware accepts the stock userdata entry \(GPT number 14\) as the boot volume \(PadProbeResetDxe.c\).
- Android boot header version 4 for the carrier, version 3 for the image that also holds the kernel \(PadInitrdDxe.c\).

### Procedure {#firmware-procedure}

- fastboot boot out/first-boot/carrier/boot.img starts from internal storage.
- fastboot boot out/first-boot/ram-boot.img starts a new build and writes nothing.

### Development findings {#firmware-findings}

- With boot header 4 this bootloader takes the ramdisk of init\_boot in place of the one in the image; version 3 avoids that.
- The bootloader erases the whole storage unit before it writes a partition table \(read in the code of abl\_b\), so fastboot flash partition must not be used.
- A start from memory sometimes hangs in the firmware: on 2026-12-26 the 16th of a series stopped in ScmDxeCompat+6FD0, which repeats its first call to the secure world without a limit. Images old and new do it. PadStuckReport.inc names the place on the screen and returns the tablet to fastboot.
- Likely cause, found by reading: the stock IPCCDxe enables its level interrupt 261 in the GIC but registers the handler only with the scheduler of XBL. Our interrupt driver has no handler for it and only ended it, so it came back for ever and every call to the secure world was interrupted. opd2404-gic-unhandled-interrupt.patch switches such an interrupt off, as the stock driver does first \(IPCCDxe+0x3b40\). With the interrupt raised on purpose \(--self-ping\) the start hung without the patch and went through with it, one start each on 2026-12-26, at the same place and with the same callers as the hang that comes by itself; the hang that comes by itself is not yet proven gone.
- The UEFI image saved from this tablet equals the one in the stock OTA package 17.0.0.101\(CN01\) up to zero padding; the saved init\_boot\_b is that of the package with KernelSU added \(compared on the computer\).

### Completion criteria {#firmware-completion}

- The firmware loads the kernel from the stock userdata partition and from memory.

### Current limits {#firmware-limits}

- Nothing of the port is written to a boot partition: every start needs fastboot boot from a computer.
- About one start from memory in 36 hung. Starts from internal storage were not tested in a series.

### Next action {#firmware-next_action}

- Many starts in a row with the fix and without --self-ping.

### Evidence {#firmware-evidence}

- `device`: [The tablet answers over the network 36 s after the start from internal storage.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>fastboot boot out/first-boot/carrier/boot.img</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [One start from internal storage on 2026-12-26 with the interrupt fix in the firmware: the owner confirms the desktop and no restart, about 80 s after the start. Not a series.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>fastboot boot out/known-good/20261226-1616-gauge-check/boot.img</code>. Revision: `2f389deaacdc0fdc1238f283166857b721e459dd`.

## CPU and interrupts {#cpu}

`device-verified`

Components: `ArmCpu`, `ArmDTPlatform`.

### Hardware and dependencies {#cpu-inputs}

- Eight cores with MPIDR 0x000 to 0x700, GICv3 and the 19.2 MHz timer from this tablet's device tree.

### Configuration {#cpu-configuration}

- smp=1 armcpu-edge=1; frequency control and idle states with the defaults of breezeczz.

### Procedure {#cpu-procedure}

- Read hw.opd2404\_cpu\_idle and hw.ncpu on the running tablet.

### Development findings {#cpu-findings}

- Idle cores lose their power without errors, but in a measurement with the screen off this made no visible difference \(1.58 to 1.61 W with and without\).
- The clusters as a whole were never off \(all8=0\). cpu7 woke about 950 times a second. PadVirtualUvc.cpp has a loop with that rate; the link is not proven.
- PadCpuFreq.cpp treats four kinds of load separately: CPU only, screen drawing with a warm GPU, games limited by the CPU and games limited by the GPU \(read in the code; the limits come from breezeczz's tablet\).

### Completion criteria {#cpu-completion}

- All eight cores run and enter their idle state without errors.

### Current limits {#cpu-limits}

- Frequencies under long load were not measured on this tablet.

### Next action {#cpu-next_action}

- Measure the idle state again: the loop in PadVirtualUvc.cpp now waits for a request.

### Evidence {#cpu-evidence}

- `device`: [Six alternating measurements with and without core power-off, no errors.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet_power.sh</code>. Revision: `70f9c181d5d245d3822745596249a4b91bccb63c`.

## Memory and DMA {#memory}

`device-verified`

### Hardware and dependencies {#memory-inputs}

- Memory banks and reserved regions of this tablet's device tree.

### Configuration {#memory-configuration}

- 16 KiB CPU pages; GPU and storage translation as in the port of breezeczz.

### Procedure {#memory-procedure}

- Start the image and use the desktop, Safari and video.

### Development findings {#memory-findings}

- The kernel changed pages to write-combined in groups without cleaning the CPU cache, and old zeros later overwrote finished pictures. His opd2404-pmap-batch-wimg-flush.patch covers this.

### Completion criteria {#memory-completion}

- macOS runs with the memory map of this tablet without display decompression errors.

### Current limits {#memory-limits}

- Use under memory pressure over a long time was not observed.

### Next action {#memory-next_action}

- Watch for panics in daily use.

### Evidence {#memory-evidence}

- `device`: [16 KiB pages \(hw.pagesize 16384\), display checks with no decompression error.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_dpu_regs</code>. Revision: `5849ab4a67f30f9008e48f82b6421da3487cf42b`.

## Storage and root {#storage}

`device-verified`

Components: `SoftwareAES`, `ShengUfs`, `VirtioMmioBlock`, `VerifiedRoot`, `RamBlock`.

### Hardware and dependencies {#storage-inputs}

- The stock userdata partition: GPT entry 14, 4096-byte blocks.

### Configuration {#storage-configuration}

- No partition is added. Inside userdata the boot volume is at 0, the root images at 1 GiB and the data volume at 18 GiB \(build\_pad\_source\_storage.py\).
- UFS multi-queue and inline encryption with the defaults of breezeczz.

### Procedure {#storage-procedure}

- New installation: fastboot flash userdata out/first-boot/userdata.img. This erases all data.
- Update: fastboot flash userdata out/first-boot/userdata-boot.img. Root and data stay.
- After a new installation grow the data volume with diskutil apfs resizeContainer &lt;container of /System/Volumes/Data&gt; 0.

### Development findings {#storage-findings}

- The data image is made at 32 GiB. Growing it in the running system to 472261935104 bytes worked, and 26 GiB written before a restart read back identical after it.
- The encryption engine passes its self-test \(4096 of 4096 bytes\), but macOS does not use it for data \(opd2404-ufs-ice-advertise is 0\).
- A sparse image without the data range updates macOS and leaves the data on the tablet alone.
- The boot trace thread reads the panic record in the last block of the boot area at the start and marks it as read \(PadLastReset.inc\). Seen on the tablet on 2026-12-25: no record since the last flash.
- The link can be parked \(UniPro hibernate\) before the main supply goes: PadUfsHibern8.h, the order of Linux ufshcd. It runs only with deep-sleep=1, which is off. Host test only, not tried on the tablet.

### Completion criteria {#storage-completion}

- macOS starts from the stock partition and data written before a restart is intact after it.

### Current limits {#storage-limits}

- Sudden loss of power was not tested. His restart after 60 s without Wi-Fi \(PadUfsBootTrace.inc\) is switched off.

### Next action {#storage-next_action}

- Try deep-sleep=1 with a wake timer after the owner agrees, and read storage\_link in hw.opd2404\_sleep\_status.

### Evidence {#storage-evidence}

- `device`: [Files written before the restart match after it; storage errors 0.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>shasum -a 256 -c before.sha</code>. Revision: `fbd0226ff0468979ed6d16dc378c9b4500aeea54`.
- `device`: [About 245000 requests in four queues, all completed, errors 0.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_ufs_stats</code>. Revision: `70f9c181d5d245d3822745596249a4b91bccb63c`.
- `device`: [Boot volume and macOS replaced in 387 s, data kept, 0 storage errors afterwards.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>fastboot flash userdata userdata-system.img</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## Display {#display}

`device-verified`

Components: `GopFramebuffer`.

### Hardware and dependencies {#display-inputs}

- CSOT NT36532 dual-DSI panel, 3000 x 2120, KTZ8866 backlight.
- Colour calibration from /etc/display of this tablet's vendor partition.

### Configuration {#display-configuration}

- dpu-scanout 2, vblank, 120 Hz, frame queue \(--dpu-commit-active\) and fence gate; without the first three the screen goes black.

### Procedure {#display-procedure}

- perl screen\_on\_log.pl SECONDS on the tablet records frames, panel, touch and backlight around a change of the screen.

### Development findings {#display-findings}

- WindowServer resends a refused frame forever, so one refused video layer froze the screen. A layer the display cannot show is now left out, and the layouts of the software decoder are accepted \(PadDpuPlanes.h, PadDpuVideo.inc\).
- After the power key turned the screen off and on it stayed black for about a second. macOS did not know the panel was off and sent only 2 frames in 8 s, while the driver had cleared the picture. The driver now keeps the last picture and shows it at once \(padBlankForSleep\); it stays black if the session was locked meanwhile.
- scripts/tablet\_rotate\_check.sh asks macOS to turn the built-in display and goes back by itself. It has only been compiled; whether picture and touch follow is not known.

### Completion criteria {#display-completion}

- Desktop and web video are shown without garbling, and the picture is back as soon as the panel is lit.

### Current limits {#display-limits}

- Colours and full screen of movies and external displays were not checked.

### Next action {#display-next_action}

- Check the colours and the full screen of a movie.

### Evidence {#display-evidence}

- `device`: [Cause of the black second: panel lit after about 0.25 s, 2 frames in the first 8 s.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>perl /tmp/screen_on_log.pl 3000</code>. Revision: `5849ab4a67f30f9008e48f82b6421da3487cf42b`.
- `device`: [The owner turned the screen off and on with the power key and confirmed the picture as normal.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>fastboot boot out/first-boot/ram-boot.img</code>. Revision: `434a43fc93bf5cb5300275ece765b3d42b599cdf`.
- `device`: [The owner sees a clean desktop and web video.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_dpu_regs</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [The desktop is shown on macOS 26C91, confirmed by the owner.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>pgrep -lx WindowServer</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## Input {#input}

`device-verified`

Components: `QcomGeniSpi`.

### Hardware and dependencies {#input-inputs}

- Touch firmware FW\_NT36532\_HUAXING.img, version byte 0x1d, from this tablet's odm partition.
- OnePlus magnetic keyboard on QUP1 SE7.

### Configuration {#input-configuration}

- --touch-transport --pogo-keyboard; without the second the driver of the keyboard never starts.

### Procedure {#input-procedure}

- Use fingers, not mouse events: macOS enlarges controls only for touch.

### Development findings {#input-findings}

- On 2026-12-26 the first start of the kernel with the DMA transfer of the touch chip stopped about 6 s after the kernel start, and a second one that recorded every step stopped in the first transfer. Its data use SMMU stream 0xa3 of the QUP wrapper, its rings 0xb6 of the DMA engine; only 0xb6 was attached, and the SMMU refuses unknown streams. With both attached, touch-streams \(2c1825d3\) reached the desktop. Sector 112 at 40367 ms recorded 425 transfers at 12 MHz, 0 failures, 0 bad packets and 172 ms firmware load. The tablet restarted afterwards \(HANDOFF.md\).
- The touch controller needs its firmware again after every panel reset, about 3.1 s. When the panel stops it also reports watchdog packets, which start one more, useless load while the screen is off.
- While the power key is held no volume key is reported; a forced restart used to set the volume to 100.
- PadTouchGpi.h moves the touch traffic over QUP1 SE4 with GPI DMA at 12 MHz, as the stock modules do, and returns to the pins at any error. The useless firmware load at screen off is skipped. On log-steps the owner confirmed prompt touch after two screen wakes. By minute 5 the log showed 7890 transfers, 0 failures, 2 resumes, 0 resume errors and 2 reloads spared. The 173 ms firmware load does not measure total wake latency.

### Completion criteria {#input-completion}

- Touch, keyboard, trackpad, power key and cover work.

### Current limits {#input-limits}

- Touch answers about 4 s after the screen is turned on. Writing with the pen was not tried; pen charging is off \(opd2404-pencil=0\).

### Next action {#input-next_action}

- After isolating the restart, compare gpi\_failures, fw\_load\_ms and reloads\_spared across two screen wakeups.

### Evidence {#input-evidence}

- `device`: [905 trackpad touches, 4 clicks, errors 0; the owner confirmed typing.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_input_status</code>. Revision: `7da643ae3f1233e759a209c04398b87888d1c918`.

## keystore-state {#keystore-state}

`device-verified`

Components: `AppleKeyStoreState`.

### Hardware and dependencies {#keystore-state-inputs}

- The macOS data volume is not encrypted. The tablet has no Apple security processor.

### Configuration {#keystore-state-configuration}

- offline-key-events=1 aks=1 aks-sls=3 acm\_fastsim=1.

### Procedure {#keystore-state-procedure}

- Read hw.opd2404\_aks\_status and look at the desktop widgets.

### Development findings {#keystore-state-findings}

- Without the three key store arguments every program is told that the device is locked: widgets stay empty and the keychain stores nothing. Without acm\_fastsim=1 the start stays at the Apple logo.
- The key of the software key store derives from /chosen/unique-chip-id. The Apple identity leaves that value unchanged, so existing keychain items stay readable.
- The random seed in the image is the same at every start, and prngseedd needs a Secure Enclave. PadRandom.inc feeds the kernel once at startup. The touch-streams trace reported 256 bytes and result=good. Numbers drawn before that still start from the fixed seed and the clock.

### Completion criteria {#keystore-state-completion}

- Widgets show content and the keychain works.

### Current limits {#keystore-state-limits}

- After the screen was off macOS may ask for the login password \(aks-screen-lock\).

### Next action {#keystore-state-next_action}

- Check the status after another start without logging any random data.

### Evidence {#keystore-state-evidence}

- `device`: [The service answers, no keychain errors after the first minute, the owner sees widgets with content.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_aks_status</code>. Revision: `edc484dfbf5fee7cb509e3a218898b719c80c2bd`.

## GPU {#gpu}

`device-verified`

Components: `ArmSmmu4K`, `AdrenoFirmware`, `AdrenoPM4`, `Adreno740`, `AdrenoMetal`.

### Hardware and dependencies {#gpu-inputs}

- Adreno 750 v2, chip 0x43051401. SQE, AQE, GMU and ZAP files of firmware 17.0.0.101\(CN01\).
- Adreno740 0bd6c5e; NativeMetal 1328ceaf2095e8eb6b78bd2a3021e637f9a56e92 of breezeczz.

### Configuration {#gpu-configuration}

- --gpu-stock-dvfs is required: without it the GPU firmware refuses the clock table.
- patches/native-metal: shader-writes-before-render-target, surface-read-after-scheduled, caihong-cache-revision. patches/mesa: opd2404-a7xx-ir3-quirks.

### Procedure {#gpu-procedure}

- scripts/tablet\_heap\_check.sh and scripts/tablet\_surface\_check.sh test a driver on the tablet; HEAP\_CHECK\_DRIVER loads another driver without a restart.
- scripts/tablet\_gl\_depth\_check.sh \[BUNDLE\] checks the depth of OpenGL, also of a driver that is not installed.

### Development findings {#gpu-findings}

- Window buttons garbled under a finger because data written by a compute shader stayed in a GPU cache and later covered new pictures in reused memory. Upstream has the same fault; see shader-writes-before-render-target.patch.
- Photo Booth saved pictures with black parts because it reads the surface before the GPU has finished; the driver now waits in that case.
- Safari drew without the GPU: the sandbox of com.apple.WebKit.GPU blocked loading the driver from /Library/GPUBundles. The official patch macos-gpu-bundles-sandbox-map solves it.
- Firefox flickered while scrolling: on macOS the depth of OpenGL was converted from \[-1, 1\] twice, in Apple's vertex shader and in the viewport, so depth took only \[0.5, 1\] and neighbouring layers tied. patches/native-metal/opengl-depth-once.patch leaves the second one out. scripts/tablet\_gl\_depth\_check.sh on the tablet: 57 of 60 checks wrong before, none with the new driver.
- HDR movies were black: HDRProcessing reads them in Apple's private pixel formats 540 and 543, which the Metal driver did not know. hdr-movie-formats.patch adds them; scripts/tablet\_hdr\_check.sh compares the colours.

### Completion criteria {#gpu-completion}

- The tests on the tablet find no wrong pixel, and WindowServer and Safari run on the GPU without faults.

### Current limits {#gpu-limits}

- The benchmarks of docs/gpu-acceptance-criteria.md were not run on this tablet; its numbers are those of breezeczz.

### Next action {#gpu-next_action}

- Drop each driver patch when upstream has the fix.

### Evidence {#gpu-evidence}

- `device`: [3023 checks, 0 wrong.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet_heap_check.sh 150 A=1</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [0 of 1382 pictures incomplete; before the patch 2016 of 2016.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet_surface_check.sh</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [On macOS 26C91: 2985 pictures read after scheduled or completed, 0 incomplete; 150 submissions, 0 errors.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet_surface_check.sh; scripts/tablet_heap_check.sh 150</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.
- `device`: [Depth of OpenGL: 0 of 60 checks wrong, 57 before. 3051 pictures read after scheduled or completed, 0 incomplete. 12 pictures of a scrolling Firefox page without a missing block.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet_gl_depth_check.sh; scripts/tablet_surface_check.sh</code>. Revision: `7e03f5062d272447657da7c61e75268e28097b5c`.

## Network {#network}

`device-verified`

Components: `Ath12kWifi`, `QcaBluetooth`.

### Hardware and dependencies {#network-inputs}

- WCN7850 on PCIe 0. Wi-Fi and Bluetooth firmware of 17.0.0.101\(CN01\).

### Configuration {#network-configuration}

- --wifi-pcie 4 --stock-amss.
- Remote login accepts only the key .cache/ssh/tablet of this checkout.

### Procedure {#network-procedure}

- scripts/tablet\_ssh.sh COMMAND runs a command on the tablet.
- python3 scripts/pad\_wifi\_module.py runs wpa\_supplicant against an offline access point and original mac80211 with a simulated radio.
- scripts/tablet/wifi\_record.sh keeps the driver's messages \(hw.opd2404\_wifi\_log\) on the tablet while networks are changed.

### Development findings {#network-findings}

- Some elements of web pages do not load because the network blocks their hosts; a computer in the same network sees the same.
- An open network could not be joined after an encrypted one: wpa\_supplicant keeps the protocol of the network before it and the kernel refuses an association with a protocol but no cipher. patches/wifi/module/10-open-after-wpa.patch leaves it out. Reproduced and fixed with the offline test.
- WPA/WPA2 Enterprise was missing. patches/wifi/module/20-login.patch lets macOS's eapolclient log in over en0 and takes the master key from it for the key handshake. A WPA2 network with PEAP works on the tablet; WPA \(1\) Enterprise was seen with the offline tests only.
- The radio never saved power: nothing turned the original mac80211 power saving on. It is on now, ends by itself after three lost links in ten minutes, and can be switched with hw.opd2404\_wifi\_ps or opd2404-wifi-ps=0. All three full samples on log-steps reported power\_save=1 and lost=0. Automatic fallback was only simulated.
- hw.opd2404\_wifi\_status names what the access point offers next to what is in use, and on log-steps the access point offered Wi-Fi 5 at 40 MHz and the link used 40 MHz.

### Completion criteria {#network-completion}

- Internet access after a start and after standby, and a Bluetooth device that connects.

### Current limits {#network-limits}

- Bluetooth sound and the link of the keyboard without the magnetic contacts were not tried with this version.
- WPA3 Enterprise with 192 bits is not supported.

### Next action {#network-next_action}

- Try Bluetooth headphones.
- Read the link line of hw.opd2404\_wifi\_status on a 5 GHz network, and compare the speed and the idle power with hw.opd2404\_wifi\_ps 0 and 1.

### Evidence {#network-evidence}

- `device`: [Wi-Fi connects by itself after the start and after a standby of 415 s.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet_ssh.sh uptime</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [Joined in turn on 2026-12-25: a WPA2 Enterprise network \(PEAP\), an open network after it, a WPA3 network. Each got an address; the owner says both new ones work.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet/wifi_record.sh 5400</code>. Revision: `0824185dde48bdc42fefc5961fc1335d88a3b842`.

## cellular {#cellular}

`not-applicable`

### Hardware and dependencies {#cellular-inputs}

- OPD2404 is sold as a Wi-Fi tablet.

### Configuration {#cellular-configuration}

- No modem component is selected.

### Procedure {#cellular-procedure}

- None.

### Development findings {#cellular-findings}

- The firmware has a modem partition; the port reads only the firmware of the audio DSP from it.

### Completion criteria {#cellular-completion}

- Not applicable.

### Current limits {#cellular-limits}

- The tablet has no mobile network.

### Next action {#cellular-next_action}

- None.

### Evidence {#cellular-evidence}

Collect evidence using the next action.

## Audio {#audio}

`device-verified`

### Hardware and dependencies {#audio-inputs}

- Audio DSP firmware, read at every start from this tablet's modem\_b.
- Six AW88261 amplifiers; aw882xx\_acf.bin of this tablet.

### Configuration {#audio-configuration}

- PadAdsp.cpp starts the DSP, which battery level, charging and speakers need.

### Procedure {#audio-procedure}

- scripts/tablet\_camera\_mic.sh DIRECTORY counts the gaps of the microphone and stores no recording.

### Development findings {#audio-findings}

- The microphone had 326 gaps in 8 s because macOS read 192 frames behind a kernel that delivers 480 at a time. The input now waits 1440 frames: one gap, at the start.
- The speakers get up to 6 dB more above half volume, with a limiter \(PadAudioLoudness.h\). The value is an estimate; the gain of Android's own processing could not be read.

### Completion criteria {#audio-completion}

- Speakers and microphone work at a level the owner accepts.

### Current limits {#audio-limits}

- Sound over USB and Bluetooth was not tried.

### Next action {#audio-next_action}

- None planned.

### Evidence {#audio-evidence}

- `device`: [1 gap in 8 s instead of 326.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet_camera_mic.sh out/logs/camera-mic</code>. Revision: `7da643ae3f1233e759a209c04398b87888d1c918`.
- `host`: [The limiter never exceeds full scale.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/tests/pad_audio_loudness.c)
  Command: <code>clang -O2 -fsanitize=address,undefined -I drivers/PadAudioHal tests/pad_audio_loudness.c -lm</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.

## Power {#power}

`device-verified`

### Hardware and dependencies {#power-inputs}

- PMIC and battery through the audio DSP. Cover sensor on INTID 240, power key on INTID 513.

### Configuration {#power-configuration}

- 9 V charging and 5 V for USB devices with the defaults of breezeczz.
- deep-sleep=0: his deepest standby takes the main supply away while the storage link still runs, so it stays off. 1 parks the link first \(PadUfsHibern8.h, not tried on the tablet\), 2 is his original.

### Procedure {#power-procedure}

- scripts/tablet/standby\_log.sh SECONDS records a standby on the tablet; scripts/tablet\_power.sh measures the power.

### Development findings {#power-findings}

- The gauge of this tablet reports 0 charge cycles. In the same answer the remaining charge \(4925.3 mAh\), the full charge \(9492 mAh\) and the health \(100 %\) agree with the other battery values, so the field is read at the right place; the stock interface shows the same count.
- The interrupt target of the cover is at bit 8 on this chip, and the interrupt of the power key has to be switched on; without this neither wakes the tablet.
- macOS wakes with a dark screen first and tells the driver to light it only when somebody asks, 10 s later after the power key. The driver now asks itself.
- Closing the cover over a sleeping tablet woke it: any change of the sensor counted. Now only opening does.
- macOS does not power off with an empty battery; package/power-guard does it and lets the kernel wake the tablet to look at the level.
- Battery property 15 was valid but zero in touch-streams. The stock oplus\_chg\_v2.ko reads raw CC at payload offset 28 of the 0x10000 OEM response. The gauge candidate uses this read instead of property 15, with fallback on failure. Host decoder tests passed. After the gauge RAM boot, only sectors 165 to 172 of that boot survived. In sectors 165 and 169, polls 26 and 27 both showed valid=3ffffff, published=1, batt\_cycles=0 and cc\_source=oem. The newer hardware log lacks the source field and belongs to another boot. The independent UI count function 0x1dc is absent from both stock gauge function groups.

### Completion criteria {#power-completion}

- Standby starts by itself, the cover and the power key end it at once, and the tablet charges.

### Current limits {#power-limits}

- The last three changes \(revision 5849ab4\) passed host tests; on the tablet only the timer of power-guard was seen to be set.
- Low battery, a long standby and sleep chosen by hand with a charger connected were not observed.

### Next action {#power-next_action}

- Test the cover wake independently.

### Evidence {#power-evidence}

- `device`: [Asleep 2 min 15 s after the cover was closed, 415 s of standby at about 0.6 W, awake in the second the cover was opened.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet/standby_log.sh 3600</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `host`: [All cases right with an imitated battery.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/tests/power_guard.sh)
  Command: <code>bash tests/power_guard.sh</code>. Revision: `5849ab4a67f30f9008e48f82b6421da3487cf42b`.
- `device`: [macOS 26C91 stays up with the watchdog and power drivers of this build; standby was not repeated on it.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>uptime</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## video {#video}

`device-verified`

Components: `QcomIris`.

### Hardware and dependencies {#video-inputs}

- vpu33\_4v.mbn of firmware 17.0.0.101\(CN01\).

### Configuration {#video-configuration}

- --iris33 for the kernel and --video-firmware for the add-on; without the second every hardware decode fails.

### Procedure {#video-procedure}

- Play a movie on a web page.
- scripts/tablet\_sandbox\_decode.sh decodes four codecs in software, as an ordinary program and in a sandbox.
- scripts/tablet\_movie\_jump.sh MOVIE repeats a jump and stops in a 4K movie and prints lost pictures and memory.

### Development findings {#video-findings}

- Two messages of the decoder could overtake each other: 401 of 3 million lost in a host model, 0 with caihong-message-race.patch.
- Programs in a sandbox \(Firefox\) got no hardware decoding: VTDecoderXPCService leaves out the paravirtualized decoders of the kernel unless one is asked for by name. drivers/PadVideoService asks by name.
- VideoToolbox takes plug-ins from /Library/Video/Plug-Ins only with Apple's signature; the kernel therefore shows the add-on's directory over /System/Library/Video/Plug-Ins.
- A movie played again in the same session kept six more pictures each time \(4.8 GB after 36 s of a looping 4K movie\), and one failed surface lookup made all later ones fail. The message that gives unused pictures back \(Dfub\) named its value ,uu+ where VideoToolbox reads ,ui+; opd2404-guest-surfaces.patch corrects it, renews the client that looks pictures up and tries the usual way again. On the tablet a repeated 4K movie then stays at 299 MB \(3 GB before\). After a jump in a 4K movie the pictures it no longer used stayed for up to ten seconds \(4.7 GB\), and AV1 lost 50 pictures when it went on after the drain that followed a stop. The patch now renews the client when eight pictures were not used for a second and leaves AV1 out of that drain: on the tablet no picture is lost, and the memory of one jump in Firefox is back after about five seconds. Jumps in quick succession still reach 5.9 GB.

### Completion criteria {#video-completion}

- Movies on web pages play with sound.

### Current limits {#video-limits}

- Hardware encoding and local 4K files were not tried on this tablet.
- The first start of the image with PadVideoService ended in a restart after about 40 s, without a panic text. Later starts of the same image did not, and 192 sessions did not repeat it. The cause is open; the image is installed since 2026-12-25 21:11.

### Next action {#video-next_action}

- If the tablet restarts by itself, read the boot record with pad\_reader.py before the next start.
- Play a 4K HEVC file.

### Evidence {#video-evidence}

- `device`: [The owner watches web video in Safari; decoder errors 0.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_iris33_status</code>. Revision: `edc484dfbf5fee7cb509e3a218898b719c80c2bd`.
- `device`: [A sandboxed program decodes H.264, HEVC, VP9 and AV1 in hardware, 120 of 120 pictures each, the same checksums as an ordinary program. Firefox names the hardware decoder for all four and drops no frame.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet_sandbox_decode.sh</code>. Revision: `0953c3097c1c9e89b4df99c9bd211be6337f0be0`.
- `device`: [4K AV1 and H.264: 400 of 400 pictures after a jump, 270 of 270 with three stops, 369 and 208 MB afterwards, no firmware error.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet_movie_jump.sh MOVIE</code>. Revision: `6c2f37f6ad29c9c836c11a3b32b9b54175b76991`.

## camera {#camera}

`device-verified`

### Hardware and dependencies {#camera-inputs}

- Front SC820CS, rear SC1320CS.

### Configuration {#camera-configuration}

- PadCameraPicture.h replaces his picture conversion, exposure and white balance.

### Procedure {#camera-procedure}

- scripts/tablet\_camera\_mic.sh DIRECTORY takes a picture with each camera. macOS asks for permission on the screen.

### Development findings {#camera-findings}

- In a dim room pictures were green, dark and noisy: the white balance saw only 8-bit averages of 1 to 4, and the exposure was limited to one frame at 30 Hz. Now metering uses 10 bits and the frame may double in the dark.
- The virtual camera also offers 1920x1080 at 30 pictures a second \(opd2404-camera-1080=0 removes it\). Host test only; whether the tablet converts fast enough is in the line convert: of hw.opd2404\_camera\_status.

### Completion criteria {#camera-completion}

- Both cameras give pictures with natural colours.

### Current limits {#camera-limits}

- Bright light and recorded movies were not checked.

### Next action {#camera-next_action}

- Take pictures outdoors, and one in 1920x1080.

### Evidence {#camera-evidence}

- `device`: [Pictures of both cameras without the green cast, 16 frames/s at about 6 lux.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>scripts/tablet_camera_mic.sh out/logs/camera-mic</code>. Revision: `7da643ae3f1233e759a209c04398b87888d1c918`.
- `device`: [macOS 26C91 lists 2 cameras; no picture was taken on it yet.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>system_profiler SPCameraDataType</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## usb {#usb}

`device-verified`

### Hardware and dependencies {#usb-inputs}

- DWC31 controller with QMP and eUSB2 PHYs of this tablet's device tree.

### Configuration {#usb-configuration}

- hw.opd2404\_usb\_otg=1: devices get 5 V.

### Procedure {#usb-procedure}

- Connect a USB drive, then the charger again.

### Development findings {#usb-findings}

- The power vote of an earlier request kept its slot, so the video driver sometimes got no power; votes now free their slot.

### Completion criteria {#usb-completion}

- A USB drive works and the tablet charges afterwards.

### Current limits {#usb-limits}

- Docks and external displays were not tried.

### Next action {#usb-next_action}

- Try a dock with a display.

### Evidence {#usb-evidence}

- `device`: [The owner used a USB drive and charged the tablet after it.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_usb_otg</code>. Revision: `7da643ae3f1233e759a209c04398b87888d1c918`.

## Image assembly {#packaging}

`device-verified`

Components: `XnuPrelink`.

### Hardware and dependencies {#packaging-inputs}

- macOS 26C91 images, the add-ons of the other areas and an owner trust bundle.

### Configuration {#packaging-configuration}

- 32 GiB data image, 256 MiB boot volume.

### Procedure {#packaging-procedure}

- scripts/build\_first\_boot.sh ends with stage\_pad\_dualmode.py, build\_userdata\_image.py and build\_ram\_boot.py.

### Development findings {#packaging-findings}

- ram-boot.img and userdata-boot.img come from the same boot volume, so an image tried from memory is the one that is flashed later.
- The trust lists must come from the macOS build that is installed; the boot volume starts only the system it was signed for.
- package/KernelSupport.c publishes the last 512 messages of the Wi-Fi driver as hw.opd2404\_wifi\_log. hw.opd2404\_wifi\_status holds about 20 lines, fewer than one join writes. Read on the tablet on 2026-12-25.
- UniXNU's kernel refuses to start mobileactivationd and cryptexd. Seen on the tablet on 2026-12-25: launchd tried each again every 10 s. unixnu-absentd, UniXNU's stand-in that closes their clients' connections, stopped the retries, but only because AMFI ends it for a launch constraint and launchd then removes both services. launchctl disable was tried instead and does not work here: a timer starts prngseedd all the same and launchd refuses bootout while System Integrity Protection is on. seputil, the program of prngseedd, must not be denied: launchd runs it for the boot task data-protection and panics without it \(seen on the tablet\). prngseedd therefore stays as it is.
- Fastboot.app restarts the tablet into fastboot: it sets hw.opd2404\_restart\_to\_fastboot and asks macOS for an ordinary restart; the kernel writes the mark of Linux's reboot bootloader \(pmk8550 SDAM 0x7100 + 0x48\) in the last step \(PadFastboot.inc\).
- The Apple identity is made once for each tablet and reused by every build; the ECID and the Wi-Fi address stay the same.
- After the change of identity the old Anisette state \(/private/var/db/fpsd/adi/adi.pb\) no longer matched and had to be renamed so that macOS made a new one; the old file is kept as adi.pb.old.

### Completion criteria {#packaging-completion}

- One build gives the image to try, the update and the new installation.

### Current limits {#packaging-limits}

- scripts/package.sh of the template was not used for this board.

### Next action {#packaging-next_action}

- None planned.

### Evidence {#packaging-evidence}

- `device`: [Update installed, data kept.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>fastboot flash userdata out/first-boot/userdata-boot.img</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [macOS 26C91 installed over 26C62, data kept.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>fastboot flash userdata userdata-system.img</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.
- `device`: [No refused starts of mobileactivationd and cryptexd after the first one, 12 per minute before.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>fastboot boot ram-boot.img; log show --predicate 'eventMessage CONTAINS "status=78"'</code>. Revision: `c6e45d567a9517e0a8b04e375da297de9fc42d50`.

## Diagnostics {#diagnostics}

`device-verified`

### Hardware and dependencies {#diagnostics-inputs}

- The kernel writes a record of the first 160 s, and the text of a panic, to the end of the boot area.

### Configuration {#diagnostics-configuration}

- scripts/pad\_reader.py starts the stock Linux kernel from memory with all storage read-only.

### Procedure {#diagnostics-procedure}

- In fastboot: scripts/pad\_reader.py start, then trace DIRECTORY, then fastboot.
- In macOS: hw.opd2404\_last\_reset, or /private/var/log/unixnu-last-reset.log for earlier starts.
- scripts/tablet\_logs.sh copies the records of package/hardware-log over SSH and names the new functions that did not work.

### Development findings {#diagnostics-findings}

- The boot reader must use boot header version 3 on this tablet. The last durable sample of touch-streams was at 40367 ms. The stock pmic-pon-log driver reported PS\_HOLD and HARD\_RESET, with no panic text in sector 255. scripts/pad\_hardware\_log.py found no hardware log directory in the saved Data checkpoint over read-only USB. log-steps delays driver reads to 75 s after service launch and syncs a marker before each first-round read. One RAM boot reached the desktop and passed two screen wakes. The trace ran to 160004 ms. Read-only USB recovered the initial, minute 1, 3 and 5 samples. The first round finished at 15:25:55. A launchd shutdown stall report was saved at 15:34:55, then fastboot appeared at 15:35:00 before the minute 10 sample was due. The owner entered fastboot intentionally and reported no hang. No panic record. This does not identify the cause of the earlier restart.
- On 2026-12-24 at 07:53:29 tablet time the kernel restarted suddenly, together with the command ioreg -l -w0. The same command had run many times before, so the cause is open.
- The Wi-Fi module and wpa\_supplicant can be tested without the tablet: scripts/pad\_wifi\_module.py builds the patched copy for this computer and runs 16 supplicant cases and one simulated radio in 5 s. The messages of a join on the tablet are in hw.opd2404\_wifi\_log.
- The power chip PMK8550 keeps a log of every start and stop in its memory blocks 0x7400 and 0x7500 \(/soc/pmic-pon-log in this tablet's device tree\). It tells a held power key, a watchdog, a restart and a power fault apart. The kernel only reads it \(hw.opd2404\_last\_reset\). A restart forced with the power key empties this log, which then begins with the loss of power.
- tests/test\_pad\_video\_service.py compares the names the video plug-in asks for with those the kernel offers; a difference would only show as software decoding.
- tests/test\_pad\_apple\_identity.py checks the persisted Apple identity, ADT property upsert, V3 NVRAM layout/CRC and unchanged output on re-apply; check\_first\_boot.py now also checks the ADT Apple identity and NVRAM MLB/ROM.
- On the tablet 2026-12-26, sw\_vers and AKDevice report Mac OS X, Accounts4.sqlite lists iCloud account entries and cloudd CloudKit requests return HTTP 200 after login.
- scripts/pad\_device\_lease.py and systemd/ are for breezeczz's computer; nothing here uses them.

### Completion criteria {#diagnostics-completion}

- A failed start can be explained without a photo of the screen.

### Current limits {#diagnostics-limits}

- pad\_device\_\* and systemd/ serve the computer of breezeczz and his tablet; they are not used here.

### Next action {#diagnostics-next_action}

- On a restart save the trace and compare its last current sector against the first-round markers in the hardware log before another normal boot.

### Evidence {#diagnostics-evidence}

- `device`: [Boot records read over USB in about 8 s.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>python3 scripts/pad_reader.py trace out/logs/trace</code>. Revision: `082e65d975a6387cb7d2bff60e9dbf963b30a6da`.
- `device`: [The log of the power chip, the same bytes as the stock Linux kernel reads; after a panic of a test image its text at the next start.](https://github.com/olivezane/UniXNU-caihong/blob/f74e49e8e29a8fb62b9418cb1e47b5f0e7611a9f/HANDOFF.md)
  Command: <code>sysctl -n hw.opd2404_last_reset</code>. Revision: `98607fcea7140f504ef873ec8b3dbe73e3df3f34`.

</div>
