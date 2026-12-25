# OnePlus Pad Pro OPD2404 / OP5D77L1, native 16 KiB macOS port \(olivezane\)

[olivezane/UniXNU-caihong](https://github.com/olivezane/UniXNU-caihong)

<div v-pre>

OnePlus Pad Pro OPD2404 with Android 17 firmware 17.0.0.101\(CN01\), macOS only. The port of breezeczz \(83d6ea5, v519\) runs macOS 27.3.1 \(26C91\) from the stock userdata partition; the partition table is unchanged. Desktop, touch, magnetic keyboard, Wi-Fi, Bluetooth, sound, cameras, web video, charging and standby work on the tablet.

Source record: [porting.toml](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/porting.toml), `46d390f6d54c618c5bd670820618e4372927970f`.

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

### Completion criteria {#configuration-completion}

- The pinned sources build a kernel that starts macOS to the desktop on this tablet.

### Current limits {#configuration-limits}

- The build runs on Linux with local inputs. .github/workflows/package.yml is still the unchanged template and cannot build this board.

### Next action {#configuration-next_action}

- Move to a newer UniXNU revision when breezeczz does.

### Evidence {#configuration-evidence}

- `device`: [Image 20261224-2315-photo-volume starts macOS 27.3 to the desktop from internal storage.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>bash scripts/build_first_boot.sh --kernel</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [macOS 27.3.1 \(26C91\) starts to the desktop from internal storage.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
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

### Completion criteria {#firmware-completion}

- The firmware loads the kernel from the stock userdata partition and from memory.

### Current limits {#firmware-limits}

- Nothing of the port is written to a boot partition: every start needs fastboot boot from a computer.

### Next action {#firmware-next_action}

- None planned.

### Evidence {#firmware-evidence}

- `device`: [The tablet answers over the network 36 s after the start from internal storage.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>fastboot boot out/first-boot/carrier/boot.img</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.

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

### Completion criteria {#cpu-completion}

- All eight cores run and enter their idle state without errors.

### Current limits {#cpu-limits}

- Frequencies under long load were not measured on this tablet.

### Next action {#cpu-next_action}

- Let the loop in PadVirtualUvc.cpp wait for a request and measure the idle state again.

### Evidence {#cpu-evidence}

- `device`: [Six alternating measurements with and without core power-off, no errors.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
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

- `device`: [16 KiB pages \(hw.pagesize 16384\), display checks with no decompression error.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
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

### Completion criteria {#storage-completion}

- macOS starts from the stock partition and data written before a restart is intact after it.

### Current limits {#storage-limits}

- Sudden loss of power was not tested. His restart after 60 s without Wi-Fi \(PadUfsBootTrace.inc\) is switched off.

### Next action {#storage-next_action}

- Find a step that stops the storage link, which the deepest standby needs.

### Evidence {#storage-evidence}

- `device`: [Files written before the restart match after it; storage errors 0.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>shasum -a 256 -c before.sha</code>. Revision: `fbd0226ff0468979ed6d16dc378c9b4500aeea54`.
- `device`: [About 245000 requests in four queues, all completed, errors 0.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_ufs_stats</code>. Revision: `70f9c181d5d245d3822745596249a4b91bccb63c`.
- `device`: [Boot volume and macOS replaced in 387 s, data kept, 0 storage errors afterwards.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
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

### Completion criteria {#display-completion}

- Desktop and web video are shown without garbling, and the picture is back as soon as the panel is lit.

### Current limits {#display-limits}

- Colours and full screen of movies and external displays were not checked.

### Next action {#display-next_action}

- Check the colours and the full screen of a movie.

### Evidence {#display-evidence}

- `device`: [Cause of the black second: panel lit after about 0.25 s, 2 frames in the first 8 s.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>perl /tmp/screen_on_log.pl 3000</code>. Revision: `5849ab4a67f30f9008e48f82b6421da3487cf42b`.
- `device`: [The owner turned the screen off and on with the power key and confirmed the picture as normal.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>fastboot boot out/first-boot/ram-boot.img</code>. Revision: `434a43fc93bf5cb5300275ece765b3d42b599cdf`.
- `device`: [The owner sees a clean desktop and web video.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_dpu_regs</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [The desktop is shown on macOS 26C91, confirmed by the owner.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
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

- The touch controller needs its firmware again after every panel reset, about 3.1 s. When the panel stops it also reports watchdog packets, which start one more, useless load while the screen is off.
- While the power key is held no volume key is reported; a forced restart used to set the volume to 100.

### Completion criteria {#input-completion}

- Touch, keyboard, trackpad, power key and cover work.

### Current limits {#input-limits}

- Touch answers about 4 s after the screen is turned on. Writing with the pen was not tried; pen charging is off \(opd2404-pencil=0\).

### Next action {#input-next_action}

- Skip the useless firmware load at screen off.

### Evidence {#input-evidence}

- `device`: [905 trackpad touches, 4 clicks, errors 0; the owner confirmed typing.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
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

### Completion criteria {#keystore-state-completion}

- Widgets show content and the keychain works.

### Current limits {#keystore-state-limits}

- After the screen was off macOS may ask for the login password \(aks-screen-lock\).

### Next action {#keystore-state-next_action}

- None planned.

### Evidence {#keystore-state-evidence}

- `device`: [The service answers, no keychain errors after the first minute, the owner sees widgets with content.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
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

### Development findings {#gpu-findings}

- Window buttons garbled under a finger because data written by a compute shader stayed in a GPU cache and later covered new pictures in reused memory. Upstream has the same fault; see shader-writes-before-render-target.patch.
- Photo Booth saved pictures with black parts because it reads the surface before the GPU has finished; the driver now waits in that case.
- Safari drew without the GPU: the sandbox of com.apple.WebKit.GPU blocked loading the driver from /Library/GPUBundles. The official patch macos-gpu-bundles-sandbox-map solves it.

### Completion criteria {#gpu-completion}

- The tests on the tablet find no wrong pixel, and WindowServer and Safari run on the GPU without faults.

### Current limits {#gpu-limits}

- The benchmarks of docs/gpu-acceptance-criteria.md were not run on this tablet; its numbers are those of breezeczz.

### Next action {#gpu-next_action}

- Drop each driver patch when upstream has the fix.

### Evidence {#gpu-evidence}

- `device`: [3023 checks, 0 wrong.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_heap_check.sh 150 A=1</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [0 of 1382 pictures incomplete; before the patch 2016 of 2016.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_surface_check.sh</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [On macOS 26C91: 2985 pictures read after scheduled or completed, 0 incomplete; 150 submissions, 0 errors.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_surface_check.sh; scripts/tablet_heap_check.sh 150</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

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

### Development findings {#network-findings}

- Some elements of web pages do not load because the network blocks their hosts; a computer in the same network sees the same.

### Completion criteria {#network-completion}

- Internet access after a start and after standby, and a Bluetooth device that connects.

### Current limits {#network-limits}

- Bluetooth sound and the link of the keyboard without the magnetic contacts were not tried with this version.

### Next action {#network-next_action}

- Try Bluetooth headphones.

### Evidence {#network-evidence}

- `device`: [Wi-Fi connects by itself after the start and after a standby of 415 s.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_ssh.sh uptime</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.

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

- `device`: [1 gap in 8 s instead of 326.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_camera_mic.sh out/logs/camera-mic</code>. Revision: `7da643ae3f1233e759a209c04398b87888d1c918`.
- `host`: [The limiter never exceeds full scale.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/tests/pad_audio_loudness.c)
  Command: <code>clang -O2 -fsanitize=address,undefined -I drivers/PadAudioHal tests/pad_audio_loudness.c -lm</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.

## Power {#power}

`device-verified`

### Hardware and dependencies {#power-inputs}

- PMIC and battery through the audio DSP. Cover sensor on INTID 240, power key on INTID 513.

### Configuration {#power-configuration}

- 9 V charging and 5 V for USB devices with the defaults of breezeczz.
- deep-sleep=0: his deepest standby takes the main supply away while the storage link still runs, and no step that stops the link first was found.

### Procedure {#power-procedure}

- scripts/tablet/standby\_log.sh SECONDS records a standby on the tablet; scripts/tablet\_power.sh measures the power.

### Development findings {#power-findings}

- The interrupt target of the cover is at bit 8 on this chip, and the interrupt of the power key has to be switched on; without this neither wakes the tablet.
- macOS wakes with a dark screen first and tells the driver to light it only when somebody asks, 10 s later after the power key. The driver now asks itself.
- Closing the cover over a sleeping tablet woke it: any change of the sensor counted. Now only opening does.
- macOS does not power off with an empty battery; package/power-guard does it and lets the kernel wake the tablet to look at the level.

### Completion criteria {#power-completion}

- Standby starts by itself, the cover and the power key end it at once, and the tablet charges.

### Current limits {#power-limits}

- The last three changes \(revision 5849ab4\) passed host tests; on the tablet only the timer of power-guard was seen to be set.
- Low battery, a long standby and sleep chosen by hand with a charger connected were not observed.

### Next action {#power-next_action}

- Close the cover over the sleeping tablet and wake it with the power key on the new image.

### Evidence {#power-evidence}

- `device`: [Asleep 2 min 15 s after the cover was closed, 415 s of standby at about 0.6 W, awake in the second the cover was opened.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet/standby_log.sh 3600</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `host`: [All cases right with an imitated battery.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/tests/power_guard.sh)
  Command: <code>bash tests/power_guard.sh</code>. Revision: `5849ab4a67f30f9008e48f82b6421da3487cf42b`.
- `device`: [macOS 26C91 stays up with the watchdog and power drivers of this build; standby was not repeated on it.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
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

### Development findings {#video-findings}

- Two messages of the decoder could overtake each other: 401 of 3 million lost in a host model, 0 with caihong-message-race.patch.

### Completion criteria {#video-completion}

- Movies on web pages play with sound.

### Current limits {#video-limits}

- Hardware encoding and local 4K files were not tried on this tablet.

### Next action {#video-next_action}

- Play a 4K HEVC file.

### Evidence {#video-evidence}

- `device`: [The owner watches web video in Safari; decoder errors 0.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_iris33_status</code>. Revision: `edc484dfbf5fee7cb509e3a218898b719c80c2bd`.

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

### Completion criteria {#camera-completion}

- Both cameras give pictures with natural colours.

### Current limits {#camera-limits}

- Bright light and recorded movies were not checked.

### Next action {#camera-next_action}

- Take pictures outdoors.

### Evidence {#camera-evidence}

- `device`: [Pictures of both cameras without the green cast, 16 frames/s at about 6 lux.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_camera_mic.sh out/logs/camera-mic</code>. Revision: `7da643ae3f1233e759a209c04398b87888d1c918`.
- `device`: [macOS 26C91 lists 2 cameras; no picture was taken on it yet.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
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

- `device`: [The owner used a USB drive and charged the tablet after it.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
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

### Completion criteria {#packaging-completion}

- One build gives the image to try, the update and the new installation.

### Current limits {#packaging-limits}

- scripts/package.sh of the template was not used for this board.

### Next action {#packaging-next_action}

- None planned.

### Evidence {#packaging-evidence}

- `device`: [Update installed, data kept.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>fastboot flash userdata out/first-boot/userdata-boot.img</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [macOS 26C91 installed over 26C62, data kept.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>fastboot flash userdata userdata-system.img</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## Diagnostics {#diagnostics}

`device-verified`

### Hardware and dependencies {#diagnostics-inputs}

- The kernel writes a record of the first 160 s, and the text of a panic, to the end of the boot area.

### Configuration {#diagnostics-configuration}

- scripts/pad\_reader.py starts the stock Linux kernel from memory with all storage read-only.

### Procedure {#diagnostics-procedure}

- In fastboot: scripts/pad\_reader.py start, then trace DIRECTORY, then fastboot.

### Development findings {#diagnostics-findings}

- The boot reader must use boot header version 3 on this tablet.
- On 2026-12-24 at 07:53:29 tablet time the kernel restarted suddenly, together with the command ioreg -l -w0. The same command had run many times before, so the cause is open.

### Completion criteria {#diagnostics-completion}

- A failed start can be explained without a photo of the screen.

### Current limits {#diagnostics-limits}

- pad\_device\_\* and systemd/ serve the computer of breezeczz and his tablet; they are not used here.

### Next action {#diagnostics-next_action}

- If it happens again, enter fastboot before the next start and read the last block with pad\_reader.py: the text of this restart was gone after two further starts.

### Evidence {#diagnostics-evidence}

- `device`: [Boot records read over USB in about 8 s.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>python3 scripts/pad_reader.py trace out/logs/trace</code>. Revision: `082e65d975a6387cb7d2bff60e9dbf963b30a6da`.

</div>
