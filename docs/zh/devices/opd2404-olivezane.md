# OnePlus Pad Pro OPD2404 / OP5D77L1, native 16 KiB macOS port \(olivezane\)

[olivezane/UniXNU-caihong](https://github.com/olivezane/UniXNU-caihong)

<div v-pre>

OnePlus Pad Pro OPD2404 with Android 17 firmware 17.0.0.101\(CN01\), macOS only. The port of breezeczz \(83d6ea5, v519\) runs macOS 27.3.1 \(26C91\) from the stock userdata partition; the partition table is unchanged. Desktop, touch, magnetic keyboard, Wi-Fi, Bluetooth, sound, cameras, web video, charging and standby work on the tablet.

源记录: [porting.toml](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/porting.toml), `46d390f6d54c618c5bd670820618e4372927970f`.

本页按设备记录自动生成。

| 部分 | 状态 |
| --- | --- |
| [配置](#configuration) | `device-verified` |
| [固件与启动](#firmware) | `device-verified` |
| [CPU 与中断](#cpu) | `device-verified` |
| [内存与 DMA](#memory) | `device-verified` |
| [存储与根卷](#storage) | `device-verified` |
| [显示](#display) | `device-verified` |
| [输入](#input) | `device-verified` |
| [keystore-state](#keystore-state) | `device-verified` |
| [GPU](#gpu) | `device-verified` |
| [网络](#network) | `device-verified` |
| [cellular](#cellular) | `not-applicable` |
| [音频](#audio) | `device-verified` |
| [电源](#power) | `device-verified` |
| [video](#video) | `device-verified` |
| [camera](#camera) | `device-verified` |
| [usb](#usb) | `device-verified` |
| [镜像组装](#packaging) | `device-verified` |
| [诊断](#diagnostics) | `device-verified` |

## 配置 {#configuration}

`device-verified`

组件: `ArmDTPlatform`, `ArmCpu`, `SoftwareAES`, `XnuPrelink`, `DarwinBoot`, `ShengUfs`, `VirtioMmioBlock`, `VerifiedRoot`, `RamBlock`, `GopFramebuffer`, `AppleKeyStoreState`.

### 硬件与依赖 {#configuration-inputs}

- UniXNU 429d337ca53c8f88759710c4daf35bd6ff502f5f, UniXNU-sheng cf36bb5d5086fda3b2e82a2c1682475118b3e7b0, UniXNU-sm8550-common 23b2049fcd9e30356161def84231334fb55ecca9, XNU ac9718fb1af618d5ce8678d0dc6e8a58f252216f.
- macOS 27.3.1 build 26C91; image hashes in board.toml \[root\].

### 配置 {#configuration-configuration}

- Native 16 KiB CPU pages, opd2404\_macos\_defconfig, isolated Linux arm64e compiler \(toolchain/README.md\).
- The kernel command line must stay below 1000 bytes and is nearly full.
- patches/xnu/edge-series adds the official macos-gpu-bundles-sandbox-map patch, which the pinned UniXNU does not have yet.

### 操作步骤 {#configuration-procedure}

- source private/env.sh, then bash scripts/build\_first\_boot.sh. With --kernel the firmware is kept, with --payload-only the kernel too.

### 开发经验 {#configuration-findings}

- Newer UniXNU revisions do not accept the edits of this port, so its own clone sources/UniXNU stays pinned.
- The arguments -v and vc-text=1 slowed the start of this tablet to minutes and are left out.
- The kernelcaches of 26C62 and 26C91 are the same except for the UUID and the property lists, so the interface tables carry over.

### 完成条件 {#configuration-completion}

- The pinned sources build a kernel that starts macOS to the desktop on this tablet.

### 当前范围 {#configuration-limits}

- The build runs on Linux with local inputs. .github/workflows/package.yml is still the unchanged template and cannot build this board.

### 下一步 {#configuration-next_action}

- Move to a newer UniXNU revision when breezeczz does.

### 证据 {#configuration-evidence}

- `device`: [Image 20261224-2315-photo-volume starts macOS 27.3 to the desktop from internal storage.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>bash scripts/build_first_boot.sh --kernel</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [macOS 27.3.1 \(26C91\) starts to the desktop from internal storage.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>sw_vers</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## 固件与启动 {#firmware}

`device-verified`

组件: `DarwinBoot`.

### 硬件与依赖 {#firmware-inputs}

- Stock uefi\_a, vendor\_boot\_b and dtbo\_b, firmware 17.0.0.101\(CN01\); hashes in proprietary-files.txt.
- Mu-Silicium fb4efb37b4ac289ce83ad94c7acb73defb87955c with firmware/ applied.

### 配置 {#firmware-configuration}

- DTB record 4 and DTBO record 1 of this tablet.
- The firmware accepts the stock userdata entry \(GPT number 14\) as the boot volume \(PadProbeResetDxe.c\).
- Android boot header version 4 for the carrier, version 3 for the image that also holds the kernel \(PadInitrdDxe.c\).

### 操作步骤 {#firmware-procedure}

- fastboot boot out/first-boot/carrier/boot.img starts from internal storage.
- fastboot boot out/first-boot/ram-boot.img starts a new build and writes nothing.

### 开发经验 {#firmware-findings}

- With boot header 4 this bootloader takes the ramdisk of init\_boot in place of the one in the image; version 3 avoids that.
- The bootloader erases the whole storage unit before it writes a partition table \(read in the code of abl\_b\), so fastboot flash partition must not be used.

### 完成条件 {#firmware-completion}

- The firmware loads the kernel from the stock userdata partition and from memory.

### 当前范围 {#firmware-limits}

- Nothing of the port is written to a boot partition: every start needs fastboot boot from a computer.

### 下一步 {#firmware-next_action}

- None planned.

### 证据 {#firmware-evidence}

- `device`: [The tablet answers over the network 36 s after the start from internal storage.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>fastboot boot out/first-boot/carrier/boot.img</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.

## CPU 与中断 {#cpu}

`device-verified`

组件: `ArmCpu`, `ArmDTPlatform`.

### 硬件与依赖 {#cpu-inputs}

- Eight cores with MPIDR 0x000 to 0x700, GICv3 and the 19.2 MHz timer from this tablet's device tree.

### 配置 {#cpu-configuration}

- smp=1 armcpu-edge=1; frequency control and idle states with the defaults of breezeczz.

### 操作步骤 {#cpu-procedure}

- Read hw.opd2404\_cpu\_idle and hw.ncpu on the running tablet.

### 开发经验 {#cpu-findings}

- Idle cores lose their power without errors, but in a measurement with the screen off this made no visible difference \(1.58 to 1.61 W with and without\).
- The clusters as a whole were never off \(all8=0\). cpu7 woke about 950 times a second. PadVirtualUvc.cpp has a loop with that rate; the link is not proven.

### 完成条件 {#cpu-completion}

- All eight cores run and enter their idle state without errors.

### 当前范围 {#cpu-limits}

- Frequencies under long load were not measured on this tablet.

### 下一步 {#cpu-next_action}

- Let the loop in PadVirtualUvc.cpp wait for a request and measure the idle state again.

### 证据 {#cpu-evidence}

- `device`: [Six alternating measurements with and without core power-off, no errors.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_power.sh</code>. Revision: `70f9c181d5d245d3822745596249a4b91bccb63c`.

## 内存与 DMA {#memory}

`device-verified`

### 硬件与依赖 {#memory-inputs}

- Memory banks and reserved regions of this tablet's device tree.

### 配置 {#memory-configuration}

- 16 KiB CPU pages; GPU and storage translation as in the port of breezeczz.

### 操作步骤 {#memory-procedure}

- Start the image and use the desktop, Safari and video.

### 开发经验 {#memory-findings}

- The kernel changed pages to write-combined in groups without cleaning the CPU cache, and old zeros later overwrote finished pictures. His opd2404-pmap-batch-wimg-flush.patch covers this.

### 完成条件 {#memory-completion}

- macOS runs with the memory map of this tablet without display decompression errors.

### 当前范围 {#memory-limits}

- Use under memory pressure over a long time was not observed.

### 下一步 {#memory-next_action}

- Watch for panics in daily use.

### 证据 {#memory-evidence}

- `device`: [16 KiB pages \(hw.pagesize 16384\), display checks with no decompression error.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_dpu_regs</code>. Revision: `5849ab4a67f30f9008e48f82b6421da3487cf42b`.

## 存储与根卷 {#storage}

`device-verified`

组件: `SoftwareAES`, `ShengUfs`, `VirtioMmioBlock`, `VerifiedRoot`, `RamBlock`.

### 硬件与依赖 {#storage-inputs}

- The stock userdata partition: GPT entry 14, 4096-byte blocks.

### 配置 {#storage-configuration}

- No partition is added. Inside userdata the boot volume is at 0, the root images at 1 GiB and the data volume at 18 GiB \(build\_pad\_source\_storage.py\).
- UFS multi-queue and inline encryption with the defaults of breezeczz.

### 操作步骤 {#storage-procedure}

- New installation: fastboot flash userdata out/first-boot/userdata.img. This erases all data.
- Update: fastboot flash userdata out/first-boot/userdata-boot.img. Root and data stay.
- After a new installation grow the data volume with diskutil apfs resizeContainer &lt;container of /System/Volumes/Data&gt; 0.

### 开发经验 {#storage-findings}

- The data image is made at 32 GiB. Growing it in the running system to 472261935104 bytes worked, and 26 GiB written before a restart read back identical after it.
- The encryption engine passes its self-test \(4096 of 4096 bytes\), but macOS does not use it for data \(opd2404-ufs-ice-advertise is 0\).
- A sparse image without the data range updates macOS and leaves the data on the tablet alone.

### 完成条件 {#storage-completion}

- macOS starts from the stock partition and data written before a restart is intact after it.

### 当前范围 {#storage-limits}

- Sudden loss of power was not tested. His restart after 60 s without Wi-Fi \(PadUfsBootTrace.inc\) is switched off.

### 下一步 {#storage-next_action}

- Find a step that stops the storage link, which the deepest standby needs.

### 证据 {#storage-evidence}

- `device`: [Files written before the restart match after it; storage errors 0.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>shasum -a 256 -c before.sha</code>. Revision: `fbd0226ff0468979ed6d16dc378c9b4500aeea54`.
- `device`: [About 245000 requests in four queues, all completed, errors 0.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_ufs_stats</code>. Revision: `70f9c181d5d245d3822745596249a4b91bccb63c`.
- `device`: [Boot volume and macOS replaced in 387 s, data kept, 0 storage errors afterwards.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>fastboot flash userdata userdata-system.img</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## 显示 {#display}

`device-verified`

组件: `GopFramebuffer`.

### 硬件与依赖 {#display-inputs}

- CSOT NT36532 dual-DSI panel, 3000 x 2120, KTZ8866 backlight.
- Colour calibration from /etc/display of this tablet's vendor partition.

### 配置 {#display-configuration}

- dpu-scanout 2, vblank, 120 Hz, frame queue \(--dpu-commit-active\) and fence gate; without the first three the screen goes black.

### 操作步骤 {#display-procedure}

- perl screen\_on\_log.pl SECONDS on the tablet records frames, panel, touch and backlight around a change of the screen.

### 开发经验 {#display-findings}

- WindowServer resends a refused frame forever, so one refused video layer froze the screen. A layer the display cannot show is now left out, and the layouts of the software decoder are accepted \(PadDpuPlanes.h, PadDpuVideo.inc\).
- After the power key turned the screen off and on it stayed black for about a second. macOS did not know the panel was off and sent only 2 frames in 8 s, while the driver had cleared the picture. The driver now keeps the last picture and shows it at once \(padBlankForSleep\); it stays black if the session was locked meanwhile.

### 完成条件 {#display-completion}

- Desktop and web video are shown without garbling, and the picture is back as soon as the panel is lit.

### 当前范围 {#display-limits}

- Colours and full screen of movies and external displays were not checked.

### 下一步 {#display-next_action}

- Check the colours and the full screen of a movie.

### 证据 {#display-evidence}

- `device`: [Cause of the black second: panel lit after about 0.25 s, 2 frames in the first 8 s.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>perl /tmp/screen_on_log.pl 3000</code>. Revision: `5849ab4a67f30f9008e48f82b6421da3487cf42b`.
- `device`: [The owner turned the screen off and on with the power key and confirmed the picture as normal.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>fastboot boot out/first-boot/ram-boot.img</code>. Revision: `434a43fc93bf5cb5300275ece765b3d42b599cdf`.
- `device`: [The owner sees a clean desktop and web video.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_dpu_regs</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [The desktop is shown on macOS 26C91, confirmed by the owner.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>pgrep -lx WindowServer</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## 输入 {#input}

`device-verified`

组件: `QcomGeniSpi`.

### 硬件与依赖 {#input-inputs}

- Touch firmware FW\_NT36532\_HUAXING.img, version byte 0x1d, from this tablet's odm partition.
- OnePlus magnetic keyboard on QUP1 SE7.

### 配置 {#input-configuration}

- --touch-transport --pogo-keyboard; without the second the driver of the keyboard never starts.

### 操作步骤 {#input-procedure}

- Use fingers, not mouse events: macOS enlarges controls only for touch.

### 开发经验 {#input-findings}

- The touch controller needs its firmware again after every panel reset, about 3.1 s. When the panel stops it also reports watchdog packets, which start one more, useless load while the screen is off.
- While the power key is held no volume key is reported; a forced restart used to set the volume to 100.

### 完成条件 {#input-completion}

- Touch, keyboard, trackpad, power key and cover work.

### 当前范围 {#input-limits}

- Touch answers about 4 s after the screen is turned on. Writing with the pen was not tried; pen charging is off \(opd2404-pencil=0\).

### 下一步 {#input-next_action}

- Skip the useless firmware load at screen off.

### 证据 {#input-evidence}

- `device`: [905 trackpad touches, 4 clicks, errors 0; the owner confirmed typing.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_input_status</code>. Revision: `7da643ae3f1233e759a209c04398b87888d1c918`.

## keystore-state {#keystore-state}

`device-verified`

组件: `AppleKeyStoreState`.

### 硬件与依赖 {#keystore-state-inputs}

- The macOS data volume is not encrypted. The tablet has no Apple security processor.

### 配置 {#keystore-state-configuration}

- offline-key-events=1 aks=1 aks-sls=3 acm\_fastsim=1.

### 操作步骤 {#keystore-state-procedure}

- Read hw.opd2404\_aks\_status and look at the desktop widgets.

### 开发经验 {#keystore-state-findings}

- Without the three key store arguments every program is told that the device is locked: widgets stay empty and the keychain stores nothing. Without acm\_fastsim=1 the start stays at the Apple logo.

### 完成条件 {#keystore-state-completion}

- Widgets show content and the keychain works.

### 当前范围 {#keystore-state-limits}

- After the screen was off macOS may ask for the login password \(aks-screen-lock\).

### 下一步 {#keystore-state-next_action}

- None planned.

### 证据 {#keystore-state-evidence}

- `device`: [The service answers, no keychain errors after the first minute, the owner sees widgets with content.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_aks_status</code>. Revision: `edc484dfbf5fee7cb509e3a218898b719c80c2bd`.

## GPU {#gpu}

`device-verified`

组件: `ArmSmmu4K`, `AdrenoFirmware`, `AdrenoPM4`, `Adreno740`, `AdrenoMetal`.

### 硬件与依赖 {#gpu-inputs}

- Adreno 750 v2, chip 0x43051401. SQE, AQE, GMU and ZAP files of firmware 17.0.0.101\(CN01\).
- Adreno740 0bd6c5e; NativeMetal 1328ceaf2095e8eb6b78bd2a3021e637f9a56e92 of breezeczz.

### 配置 {#gpu-configuration}

- --gpu-stock-dvfs is required: without it the GPU firmware refuses the clock table.
- patches/native-metal: shader-writes-before-render-target, surface-read-after-scheduled, caihong-cache-revision. patches/mesa: opd2404-a7xx-ir3-quirks.

### 操作步骤 {#gpu-procedure}

- scripts/tablet\_heap\_check.sh and scripts/tablet\_surface\_check.sh test a driver on the tablet; HEAP\_CHECK\_DRIVER loads another driver without a restart.

### 开发经验 {#gpu-findings}

- Window buttons garbled under a finger because data written by a compute shader stayed in a GPU cache and later covered new pictures in reused memory. Upstream has the same fault; see shader-writes-before-render-target.patch.
- Photo Booth saved pictures with black parts because it reads the surface before the GPU has finished; the driver now waits in that case.
- Safari drew without the GPU: the sandbox of com.apple.WebKit.GPU blocked loading the driver from /Library/GPUBundles. The official patch macos-gpu-bundles-sandbox-map solves it.

### 完成条件 {#gpu-completion}

- The tests on the tablet find no wrong pixel, and WindowServer and Safari run on the GPU without faults.

### 当前范围 {#gpu-limits}

- The benchmarks of docs/gpu-acceptance-criteria.md were not run on this tablet; its numbers are those of breezeczz.

### 下一步 {#gpu-next_action}

- Drop each driver patch when upstream has the fix.

### 证据 {#gpu-evidence}

- `device`: [3023 checks, 0 wrong.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_heap_check.sh 150 A=1</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [0 of 1382 pictures incomplete; before the patch 2016 of 2016.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_surface_check.sh</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [On macOS 26C91: 2985 pictures read after scheduled or completed, 0 incomplete; 150 submissions, 0 errors.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_surface_check.sh; scripts/tablet_heap_check.sh 150</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## 网络 {#network}

`device-verified`

组件: `Ath12kWifi`, `QcaBluetooth`.

### 硬件与依赖 {#network-inputs}

- WCN7850 on PCIe 0. Wi-Fi and Bluetooth firmware of 17.0.0.101\(CN01\).

### 配置 {#network-configuration}

- --wifi-pcie 4 --stock-amss.
- Remote login accepts only the key .cache/ssh/tablet of this checkout.

### 操作步骤 {#network-procedure}

- scripts/tablet\_ssh.sh COMMAND runs a command on the tablet.

### 开发经验 {#network-findings}

- Some elements of web pages do not load because the network blocks their hosts; a computer in the same network sees the same.

### 完成条件 {#network-completion}

- Internet access after a start and after standby, and a Bluetooth device that connects.

### 当前范围 {#network-limits}

- Bluetooth sound and the link of the keyboard without the magnetic contacts were not tried with this version.

### 下一步 {#network-next_action}

- Try Bluetooth headphones.

### 证据 {#network-evidence}

- `device`: [Wi-Fi connects by itself after the start and after a standby of 415 s.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_ssh.sh uptime</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.

## cellular {#cellular}

`not-applicable`

### 硬件与依赖 {#cellular-inputs}

- OPD2404 is sold as a Wi-Fi tablet.

### 配置 {#cellular-configuration}

- No modem component is selected.

### 操作步骤 {#cellular-procedure}

- None.

### 开发经验 {#cellular-findings}

- The firmware has a modem partition; the port reads only the firmware of the audio DSP from it.

### 完成条件 {#cellular-completion}

- Not applicable.

### 当前范围 {#cellular-limits}

- The tablet has no mobile network.

### 下一步 {#cellular-next_action}

- None.

### 证据 {#cellular-evidence}

按下一步操作收集证据。

## 音频 {#audio}

`device-verified`

### 硬件与依赖 {#audio-inputs}

- Audio DSP firmware, read at every start from this tablet's modem\_b.
- Six AW88261 amplifiers; aw882xx\_acf.bin of this tablet.

### 配置 {#audio-configuration}

- PadAdsp.cpp starts the DSP, which battery level, charging and speakers need.

### 操作步骤 {#audio-procedure}

- scripts/tablet\_camera\_mic.sh DIRECTORY counts the gaps of the microphone and stores no recording.

### 开发经验 {#audio-findings}

- The microphone had 326 gaps in 8 s because macOS read 192 frames behind a kernel that delivers 480 at a time. The input now waits 1440 frames: one gap, at the start.
- The speakers get up to 6 dB more above half volume, with a limiter \(PadAudioLoudness.h\). The value is an estimate; the gain of Android's own processing could not be read.

### 完成条件 {#audio-completion}

- Speakers and microphone work at a level the owner accepts.

### 当前范围 {#audio-limits}

- Sound over USB and Bluetooth was not tried.

### 下一步 {#audio-next_action}

- None planned.

### 证据 {#audio-evidence}

- `device`: [1 gap in 8 s instead of 326.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_camera_mic.sh out/logs/camera-mic</code>. Revision: `7da643ae3f1233e759a209c04398b87888d1c918`.
- `host`: [The limiter never exceeds full scale.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/tests/pad_audio_loudness.c)
  Command: <code>clang -O2 -fsanitize=address,undefined -I drivers/PadAudioHal tests/pad_audio_loudness.c -lm</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.

## 电源 {#power}

`device-verified`

### 硬件与依赖 {#power-inputs}

- PMIC and battery through the audio DSP. Cover sensor on INTID 240, power key on INTID 513.

### 配置 {#power-configuration}

- 9 V charging and 5 V for USB devices with the defaults of breezeczz.
- deep-sleep=0: his deepest standby takes the main supply away while the storage link still runs, and no step that stops the link first was found.

### 操作步骤 {#power-procedure}

- scripts/tablet/standby\_log.sh SECONDS records a standby on the tablet; scripts/tablet\_power.sh measures the power.

### 开发经验 {#power-findings}

- The interrupt target of the cover is at bit 8 on this chip, and the interrupt of the power key has to be switched on; without this neither wakes the tablet.
- macOS wakes with a dark screen first and tells the driver to light it only when somebody asks, 10 s later after the power key. The driver now asks itself.
- Closing the cover over a sleeping tablet woke it: any change of the sensor counted. Now only opening does.
- macOS does not power off with an empty battery; package/power-guard does it and lets the kernel wake the tablet to look at the level.

### 完成条件 {#power-completion}

- Standby starts by itself, the cover and the power key end it at once, and the tablet charges.

### 当前范围 {#power-limits}

- The last three changes \(revision 5849ab4\) passed host tests; on the tablet only the timer of power-guard was seen to be set.
- Low battery, a long standby and sleep chosen by hand with a charger connected were not observed.

### 下一步 {#power-next_action}

- Close the cover over the sleeping tablet and wake it with the power key on the new image.

### 证据 {#power-evidence}

- `device`: [Asleep 2 min 15 s after the cover was closed, 415 s of standby at about 0.6 W, awake in the second the cover was opened.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet/standby_log.sh 3600</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `host`: [All cases right with an imitated battery.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/tests/power_guard.sh)
  Command: <code>bash tests/power_guard.sh</code>. Revision: `5849ab4a67f30f9008e48f82b6421da3487cf42b`.
- `device`: [macOS 26C91 stays up with the watchdog and power drivers of this build; standby was not repeated on it.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>uptime</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## video {#video}

`device-verified`

组件: `QcomIris`.

### 硬件与依赖 {#video-inputs}

- vpu33\_4v.mbn of firmware 17.0.0.101\(CN01\).

### 配置 {#video-configuration}

- --iris33 for the kernel and --video-firmware for the add-on; without the second every hardware decode fails.

### 操作步骤 {#video-procedure}

- Play a movie on a web page.

### 开发经验 {#video-findings}

- Two messages of the decoder could overtake each other: 401 of 3 million lost in a host model, 0 with caihong-message-race.patch.

### 完成条件 {#video-completion}

- Movies on web pages play with sound.

### 当前范围 {#video-limits}

- Hardware encoding and local 4K files were not tried on this tablet.

### 下一步 {#video-next_action}

- Play a 4K HEVC file.

### 证据 {#video-evidence}

- `device`: [The owner watches web video in Safari; decoder errors 0.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_iris33_status</code>. Revision: `edc484dfbf5fee7cb509e3a218898b719c80c2bd`.

## camera {#camera}

`device-verified`

### 硬件与依赖 {#camera-inputs}

- Front SC820CS, rear SC1320CS.

### 配置 {#camera-configuration}

- PadCameraPicture.h replaces his picture conversion, exposure and white balance.

### 操作步骤 {#camera-procedure}

- scripts/tablet\_camera\_mic.sh DIRECTORY takes a picture with each camera. macOS asks for permission on the screen.

### 开发经验 {#camera-findings}

- In a dim room pictures were green, dark and noisy: the white balance saw only 8-bit averages of 1 to 4, and the exposure was limited to one frame at 30 Hz. Now metering uses 10 bits and the frame may double in the dark.

### 完成条件 {#camera-completion}

- Both cameras give pictures with natural colours.

### 当前范围 {#camera-limits}

- Bright light and recorded movies were not checked.

### 下一步 {#camera-next_action}

- Take pictures outdoors.

### 证据 {#camera-evidence}

- `device`: [Pictures of both cameras without the green cast, 16 frames/s at about 6 lux.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>scripts/tablet_camera_mic.sh out/logs/camera-mic</code>. Revision: `7da643ae3f1233e759a209c04398b87888d1c918`.
- `device`: [macOS 26C91 lists 2 cameras; no picture was taken on it yet.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>system_profiler SPCameraDataType</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## usb {#usb}

`device-verified`

### 硬件与依赖 {#usb-inputs}

- DWC31 controller with QMP and eUSB2 PHYs of this tablet's device tree.

### 配置 {#usb-configuration}

- hw.opd2404\_usb\_otg=1: devices get 5 V.

### 操作步骤 {#usb-procedure}

- Connect a USB drive, then the charger again.

### 开发经验 {#usb-findings}

- The power vote of an earlier request kept its slot, so the video driver sometimes got no power; votes now free their slot.

### 完成条件 {#usb-completion}

- A USB drive works and the tablet charges afterwards.

### 当前范围 {#usb-limits}

- Docks and external displays were not tried.

### 下一步 {#usb-next_action}

- Try a dock with a display.

### 证据 {#usb-evidence}

- `device`: [The owner used a USB drive and charged the tablet after it.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>sysctl hw.opd2404_usb_otg</code>. Revision: `7da643ae3f1233e759a209c04398b87888d1c918`.

## 镜像组装 {#packaging}

`device-verified`

组件: `XnuPrelink`.

### 硬件与依赖 {#packaging-inputs}

- macOS 26C91 images, the add-ons of the other areas and an owner trust bundle.

### 配置 {#packaging-configuration}

- 32 GiB data image, 256 MiB boot volume.

### 操作步骤 {#packaging-procedure}

- scripts/build\_first\_boot.sh ends with stage\_pad\_dualmode.py, build\_userdata\_image.py and build\_ram\_boot.py.

### 开发经验 {#packaging-findings}

- ram-boot.img and userdata-boot.img come from the same boot volume, so an image tried from memory is the one that is flashed later.
- The trust lists must come from the macOS build that is installed; the boot volume starts only the system it was signed for.

### 完成条件 {#packaging-completion}

- One build gives the image to try, the update and the new installation.

### 当前范围 {#packaging-limits}

- scripts/package.sh of the template was not used for this board.

### 下一步 {#packaging-next_action}

- None planned.

### 证据 {#packaging-evidence}

- `device`: [Update installed, data kept.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>fastboot flash userdata out/first-boot/userdata-boot.img</code>. Revision: `4d6e4d2cdc2f8de28f39a1e01f0ea4624ab928ab`.
- `device`: [macOS 26C91 installed over 26C62, data kept.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>fastboot flash userdata userdata-system.img</code>. Revision: `bb70612f75c80d330ccdaf80345012223b33e00a`.

## 诊断 {#diagnostics}

`device-verified`

### 硬件与依赖 {#diagnostics-inputs}

- The kernel writes a record of the first 160 s, and the text of a panic, to the end of the boot area.

### 配置 {#diagnostics-configuration}

- scripts/pad\_reader.py starts the stock Linux kernel from memory with all storage read-only.

### 操作步骤 {#diagnostics-procedure}

- In fastboot: scripts/pad\_reader.py start, then trace DIRECTORY, then fastboot.

### 开发经验 {#diagnostics-findings}

- The boot reader must use boot header version 3 on this tablet.
- On 2026-12-24 at 07:53:29 tablet time the kernel restarted suddenly, together with the command ioreg -l -w0. The same command had run many times before, so the cause is open.

### 完成条件 {#diagnostics-completion}

- A failed start can be explained without a photo of the screen.

### 当前范围 {#diagnostics-limits}

- pad\_device\_\* and systemd/ serve the computer of breezeczz and his tablet; they are not used here.

### 下一步 {#diagnostics-next_action}

- If it happens again, enter fastboot before the next start and read the last block with pad\_reader.py: the text of this restart was gone after two further starts.

### 证据 {#diagnostics-evidence}

- `device`: [Boot records read over USB in about 8 s.](https://github.com/olivezane/UniXNU-caihong/blob/46d390f6d54c618c5bd670820618e4372927970f/HANDOFF.md)
  Command: <code>python3 scripts/pad_reader.py trace out/logs/trace</code>. Revision: `082e65d975a6387cb7d2bff60e9dbf963b30a6da`.

</div>
