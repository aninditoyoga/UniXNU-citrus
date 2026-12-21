# OnePlus Pad Pro OPD2404 / OP5D77L1, native 16 KiB macOS port \(olivezane\)

[olivezane/UniXNU-caihong](https://github.com/olivezane/UniXNU-caihong)

<div v-pre>

OnePlus Pad Pro \(OPD2404 / OP5D77L1, caihong, SM8650, 16 GB / 512 GB\) native 16 KiB macOS 27.3 port. 16 KiB kernel and first console payload build on Linux; hardware probes so far black-screen before any console output.

源记录: [porting.toml](https://github.com/olivezane/UniXNU-caihong/blob/92abcf877f0ad0003233876335f7f6f4e4c0176c/porting.toml), `92abcf877f0ad0003233876335f7f6f4e4c0176c`.

本页按设备记录自动生成。

| 部分 | 状态 |
| --- | --- |
| [配置](#configuration) | `implemented` |
| [固件与启动](#firmware) | `host-verified` |
| [CPU 与中断](#cpu) | `planned` |
| [内存与 DMA](#memory) | `planned` |
| [存储与根卷](#storage) | `planned` |
| [显示](#display) | `planned` |
| [输入](#input) | `planned` |
| [GPU](#gpu) | `planned` |
| [网络](#network) | `planned` |
| [音频](#audio) | `planned` |
| [电源](#power) | `planned` |
| [镜像组装](#packaging) | `planned` |
| [诊断](#diagnostics) | `planned` |

## 配置 {#configuration}

`implemented`

组件: `ArmDTPlatform`, `ArmCpu`, `SoftwareAES`, `AppleKeyStoreState`, `DarwinBoot`, `XnuPrelink`.

### 硬件与依赖 {#configuration-inputs}

- SM8650 / OPD2404 board, official UniXNU main 733ec93c, macOS 27.3 profile macos-27.3-26C5035r, board package derived from breezeczz/UniXNU-caihong \(BSD-2-Clause-Patent\).

### 配置 {#configuration-configuration}

- \[arch\] page\_size=16384; target unified on official profile macos-27.3-26C5035r: official IPSW \(kernelcache d1003b51...\), official \[root\] digests/UUIDs and signed root policies copied from UniXNU-sheng scripts/policies/macos-27.3-26C5035r.
- opd2404\_macos\_defconfig enables XNU\_SOURCE\_STORAGE, OWNER\_ROOT\_AUDIT/TRUST, NATIVE\_RAM\_BLOCK, OWNER\_CACHE/BOOT\_MANIFEST/DATA\_MOUNT/UNION\_SYSTEMOS and SHENG\_PMGR; links libPadKernelSupport.a and libShengSourceStorage.a.
- Upstream uefi-caihong pin: Project-Silicium Mu-Silicium fb4efb37.

### 操作步骤 {#configuration-procedure}

- ./unixnu defconfig opd2404\_macos\_defconfig -D ../UniXNU-caihong --os macos-27; ./unixnu fetch; ./unixnu tree; scripts/run\_kernel.sh.

### 开发经验 {#configuration-findings}

- Kernel now builds end to end on Linux with the padded arm64e LLVM: 142,180,352 bytes, sha256 0235ee570f18112aa60b4bd257de4a13607cbd411de066af06c6b812b30b0d34, page\_size 16384, mapping\_complete=true, missing=&\#123;&\#125;, stubbed=&\#123;&\#125;, kernel member subtype 0xc0000002.
- Board patches superseded by upstream main were disabled: pmap-remove-batch, outside-RAM twig placement, board user-va/16K hunks, workloop active-event-source, CCIDX, library-validation. Optional 26C62 patches skipped: music-bridge, launch-constraint-26C62, NECP-signing-id.
- Baseline platform-hook stubs were added to package/KernelSupport.c; display/GPU archive is skipped unless UNIXNU\_PAD\_DISPLAY\_ARCHIVE=1.

### 完成条件 {#configuration-completion}

- A clean checkout reproduces the 16 KiB kernel and boot image on Linux.

### 当前范围 {#configuration-limits}

- Kernel is not yet runtime-qualified; no hardware boot has reached console.

### 下一步 {#configuration-next_action}

- Proceed from console bring-up to real Data seed and userdata images.

### 证据 {#configuration-evidence}

- `source`: [format-2 board configuration for opd2404](https://github.com/olivezane/UniXNU-caihong/blob/92abcf877f0ad0003233876335f7f6f4e4c0176c/board.toml)
- `host`: [kernel.macho 142,180,352 bytes sha256 0235ee570f18112aa60b4bd257de4a13607cbd411de066af06c6b812b30b0d34, mapping\_complete=true, missing/stubbed empty](https://github.com/olivezane/UniXNU-caihong/blob/92abcf877f0ad0003233876335f7f6f4e4c0176c/scripts/build_pad_source_storage.py)
  Command: <code>scripts/run_kernel.sh</code>. Revision: `bbfed42a3f924bed112fdd30cae0b98c467ddc7e`.

## 固件与启动 {#firmware}

`host-verified`

组件: `DarwinBoot`.

### 硬件与依赖 {#firmware-inputs}

- Mu-Silicium fb4efb37, caihongPkg overlay, stock uefi\_a sha256 48d9af01..., stock vendor\_boot\_b and dtbo\_b, live FDT.

### 配置 {#firmware-configuration}

- 4 MiB FD at 0xA7100000, header v4; Binaries/caihong generated from this tablet uefi\_a; composed DTB dtb\_idx=4 dtbo\_idx=1.

### 操作步骤 {#firmware-procedure}

- CLANG\_BIN=/usr/bin ./unixnu build firmware -D ../UniXNU-caihong --os macos-27 --uefi ../UniXNU-caihong/sources/uefi-caihong.
- python3 scripts/compose\_caihong\_dtb.py --vendor-boot vendor\_boot\_b.img --dtbo dtbo\_b.img --live-fdt stock-fdt.bin --output .cache/firmware/caihong.dtb.

### 开发经验 {#firmware-findings}

- Host firmware builds succeeded with own stock DXE modules, SEC live-FDT patch and BootShim size patch; last clean console firmware hash must be reconfirmed after diagnostic builds.
- Composed DTB 1,187,316 bytes sha256 0d726be3... matches live FDT root identity.
- Hardware probes: empty UEFI \(sha 949ae1d4\), USB-log-only \(sha 9a2bada8\) and full console boot image \(sha 5a809963, 170 MB with 16 KiB kernel payload\) all produced a black screen and loss of USB until manual power-cycle. No UniXNU menu or kernel log observed yet.
- Diagnostic firmware with PAD\_PROBE\_USB\_LOG=1, PAD\_PROBE\_RESET=1, PAD\_PROBE\_EXCEPTION\_RESET=1 was built \(FD sha 54f9a28b..., boot image sha d77b4005...\) and awaits testing.

### 完成条件 {#firmware-completion}

- Firmware boots to UniXNU menu / kernel on the tablet.

### 当前范围 {#firmware-limits}

- Imported DarwinBoot OPD2404 patches do not apply to current UniXNU DarwinBoot and are not included. Two optional late-display vendor sections are not imported.
- Black-screen cause is not localized; no serial/UART log path available.

### 下一步 {#firmware-next_action}

- Capture a USB bulk log from the PAD\_PROBE USB-log+reset diagnostic; if still absent, isolate BootShim/early UEFI versus menu/display with reference probe defines.

### 证据 {#firmware-evidence}

- `host`: [4,194,304-byte debug FD; PAD probe build and clean build hashes recorded in docs/status.md](https://github.com/olivezane/UniXNU-caihong/blob/92abcf877f0ad0003233876335f7f6f4e4c0176c/scripts/prepare_firmware.py)
  Command: <code>CLANG_BIN=/usr/bin ./unixnu build firmware -D ../UniXNU-caihong --os macos-27 --uefi ../UniXNU-caihong/sources/uefi-caihong</code>. Revision: `bbfed42a3f924bed112fdd30cae0b98c467ddc7e`.

## CPU 与中断 {#cpu}

`planned`

组件: `ArmCpu`.

### 硬件与依赖 {#cpu-inputs}

- SM8650 8 cores; GICv3 and generic timer from stock firmware.

### 配置 {#cpu-configuration}

- Pending a visible kernel console and real root images.

### 操作步骤 {#cpu-procedure}

- No device procedure executed.

### 开发经验 {#cpu-findings}

- Kernel links with ArmCpu and baseline hook stubs; PSCI idle not enabled.

### 完成条件 {#cpu-completion}

- Subsystem passes its documented host and device checks.

### 当前范围 {#cpu-limits}

- Not started; hardware unverified.

### 下一步 {#cpu-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### 证据 {#cpu-evidence}

按下一步操作收集证据。

## 内存与 DMA {#memory}

`planned`

### 硬件与依赖 {#memory-inputs}

- 16 GiB LPDDR5X from stock FDT/ddr-regions.

### 配置 {#memory-configuration}

- Pending a visible kernel console and real root images.

### 操作步骤 {#memory-procedure}

- No device procedure executed.

### 开发经验 {#memory-findings}

- Official 16 KiB twig-aligned outside-memory adoption in upstream patches.

### 完成条件 {#memory-completion}

- Subsystem passes its documented host and device checks.

### 当前范围 {#memory-limits}

- Not started; hardware unverified.

### 下一步 {#memory-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### 证据 {#memory-evidence}

按下一步操作收集证据。

## 存储与根卷 {#storage}

`planned`

组件: `ShengUfs`, `RamBlock`, `VirtioMmioBlock`, `VerifiedRoot`.

### 硬件与依赖 {#storage-inputs}

- UFS 4.0 LUN0, userdata sda14 LBA 3769068..123786234 at 4096 bytes; user approved overwriting userdata.

### 配置 {#storage-configuration}

- Pending a visible kernel console and real root images.

### 操作步骤 {#storage-procedure}

- No device procedure executed.

### 开发经验 {#storage-findings}

- Source-storage archive builds with shipped 26C5035r root policies; boot image currently carries a 4 KiB dummy Data file only.

### 完成条件 {#storage-completion}

- Subsystem passes its documented host and device checks.

### 当前范围 {#storage-limits}

- Not started; hardware unverified.

### 下一步 {#storage-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### 证据 {#storage-evidence}

按下一步操作收集证据。

## 显示 {#display}

`planned`

组件: `GopFramebuffer`.

### 硬件与依赖 {#display-inputs}

- 3000x2120 dual-DSI CSOT NT36532 panel with DSC.

### 配置 {#display-configuration}

- Pending a visible kernel console and real root images.

### 操作步骤 {#display-procedure}

- No device procedure executed.

### 开发经验 {#display-findings}

- Board display archive skipped in baseline kernel; no hardware display output observed yet.

### 完成条件 {#display-completion}

- Subsystem passes its documented host and device checks.

### 当前范围 {#display-limits}

- Not started; hardware unverified.

### 下一步 {#display-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### 证据 {#display-evidence}

按下一步操作收集证据。

## 输入 {#input}

`planned`

### 硬件与依赖 {#input-inputs}

- Novatek NT36532 touch/stylus, PMIC keys, official keyboard/trackpad.

### 配置 {#input-configuration}

- Pending a visible kernel console and real root images.

### 操作步骤 {#input-procedure}

- No device procedure executed.

### 开发经验 {#input-findings}

- Reference sources imported, not compiled or validated.

### 完成条件 {#input-completion}

- Subsystem passes its documented host and device checks.

### 当前范围 {#input-limits}

- Not started; hardware unverified.

### 下一步 {#input-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### 证据 {#input-evidence}

按下一步操作收集证据。

## GPU {#gpu}

`planned`

组件: `Adreno740`, `NativeMetal`.

### 硬件与依赖 {#gpu-inputs}

- Adreno 750, stock GPU firmware, 16 KiB CPU + 4 KiB GPU SMMU.

### 配置 {#gpu-configuration}

- Pending a visible kernel console and real root images.

### 操作步骤 {#gpu-procedure}

- No device procedure executed.

### 开发经验 {#gpu-findings}

- Not enabled in baseline kernel or payload.

### 完成条件 {#gpu-completion}

- Subsystem passes its documented host and device checks.

### 当前范围 {#gpu-limits}

- Not started; hardware unverified.

### 下一步 {#gpu-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### 证据 {#gpu-evidence}

按下一步操作收集证据。

## 网络 {#network}

`planned`

### 硬件与依赖 {#network-inputs}

- WCN7850 Wi-Fi and Bluetooth.

### 配置 {#network-configuration}

- Pending a visible kernel console and real root images.

### 操作步骤 {#network-procedure}

- No device procedure executed.

### 开发经验 {#network-findings}

- Reference sources imported, not selected.

### 完成条件 {#network-completion}

- Subsystem passes its documented host and device checks.

### 当前范围 {#network-limits}

- Not started; hardware unverified.

### 下一步 {#network-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### 证据 {#network-evidence}

按下一步操作收集证据。

## 音频 {#audio}

`planned`

### 硬件与依赖 {#audio-inputs}

- ADSP AudioReach, six AW88261 amplifiers, WCD939x, CoreAudio HAL.

### 配置 {#audio-configuration}

- Pending a visible kernel console and real root images.

### 操作步骤 {#audio-procedure}

- No device procedure executed.

### 开发经验 {#audio-findings}

- Reference sources imported, not selected.

### 完成条件 {#audio-completion}

- Subsystem passes its documented host and device checks.

### 当前范围 {#audio-limits}

- Not started; hardware unverified.

### 下一步 {#audio-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### 证据 {#audio-evidence}

按下一步操作收集证据。

## 电源 {#power}

`planned`

### 硬件与依赖 {#power-inputs}

- PM8550 PMIC GLINK, TSENS thermal, battery, charging.

### 配置 {#power-configuration}

- Pending a visible kernel console and real root images.

### 操作步骤 {#power-procedure}

- No device procedure executed.

### 开发经验 {#power-findings}

- Reference sources imported; sleep disabled in board ADT defaults.

### 完成条件 {#power-completion}

- Subsystem passes its documented host and device checks.

### 当前范围 {#power-limits}

- Not started; hardware unverified.

### 下一步 {#power-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### 证据 {#power-evidence}

按下一步操作收集证据。

## 镜像组装 {#packaging}

`planned`

### 硬件与依赖 {#packaging-inputs}

- BootShim, UniXNU payload, 16 KiB kernel, trust caches, optional Data seed and GPU addon; public GitHub repository olivezane/UniXNU-caihong.

### 配置 {#packaging-configuration}

- board payload size temporarily 160 MiB for console bring-up; \[payload.runtime\] enabled=false; console boot image 170,258,432 bytes sha256 5a809963... built with dummy 4 KiB Data file.

### 操作步骤 {#packaging-procedure}

- Host: unixnu build payload --data-ramdisk dummy --trust-cache profile-trust.bundle --unique-chip-id 4f504432; unixnu bootimg.

### 开发经验 {#packaging-findings}

- First boot image containing the real 16 KiB kernel was accepted by fastboot boot but showed black screen.
- Linux Data seed, userdata image and GPU addon are not built yet; package workflow still template.

### 完成条件 {#packaging-completion}

- A fresh checkout reproduces boot.img and userdata and the tablet reaches a visible UniXNU menu/console.

### 当前范围 {#packaging-limits}

- Only host build verified.

### 下一步 {#packaging-next_action}

- After UEFI diagnostics, build real Data seed/userdata and rewrite GitHub Actions workflow.

### 证据 {#packaging-evidence}

按下一步操作收集证据。

## 诊断 {#diagnostics}

`planned`

### 硬件与依赖 {#diagnostics-inputs}

- Framebuffer vc-text console, PadUsbLogDxe USB bulk log, UFS trace and Sahara recovery notes from reference package.

### 配置 {#diagnostics-configuration}

- Fastboot and ADB root verified; raw backup verified.

### 操作步骤 {#diagnostics-procedure}

- scripts/capture\_caihong\_usblog.py polls USB 1209:0001 and reads the PADLOG01 bulk-IN stream.

### 开发经验 {#diagnostics-findings}

- No diagnostic channel from our UEFI has produced output yet; three probe boots black-screened.

### 完成条件 {#diagnostics-completion}

- A failed probe can be diagnosed or the tablet returned to Android/fastboot.

### 当前范围 {#diagnostics-limits}

- Reference trace/recovery scripts still target another serial and private artifacts.

### 下一步 {#diagnostics-next_action}

- Test the USB-log+probe-reset firmware with capture running before boot.

### 证据 {#diagnostics-evidence}

按下一步操作收集证据。

</div>
