# OnePlus Pad Pro OPD2404 / OP5D77L1, native 16 KiB macOS port \(olivezane\)

[olivezane/UniXNU-caihong](https://github.com/olivezane/UniXNU-caihong)

<div v-pre>

OnePlus Pad Pro \(OPD2404 / OP5D77L1, caihong, SM8650, 16 GB / 512 GB\) native 16 KiB macOS 27.3 port. 16 KiB kernel and first console payload build on Linux; hardware probes so far black-screen before any console output.

Source record: [porting.toml](https://github.com/olivezane/UniXNU-caihong/blob/92abcf877f0ad0003233876335f7f6f4e4c0176c/porting.toml), `92abcf877f0ad0003233876335f7f6f4e4c0176c`.

This page is generated from the device record.

| Area | Status |
| --- | --- |
| [Configuration](#configuration) | `implemented` |
| [Firmware and boot](#firmware) | `host-verified` |
| [CPU and interrupts](#cpu) | `planned` |
| [Memory and DMA](#memory) | `planned` |
| [Storage and root](#storage) | `planned` |
| [Display](#display) | `planned` |
| [Input](#input) | `planned` |
| [GPU](#gpu) | `planned` |
| [Network](#network) | `planned` |
| [Audio](#audio) | `planned` |
| [Power](#power) | `planned` |
| [Image assembly](#packaging) | `planned` |
| [Diagnostics](#diagnostics) | `planned` |

## Configuration {#configuration}

`implemented`

Components: `ArmDTPlatform`, `ArmCpu`, `SoftwareAES`, `AppleKeyStoreState`, `DarwinBoot`, `XnuPrelink`.

### Hardware and dependencies {#configuration-inputs}

- SM8650 / OPD2404 board, official UniXNU main 733ec93c, macOS 27.3 profile macos-27.3-26C5035r, board package derived from breezeczz/UniXNU-caihong \(BSD-2-Clause-Patent\).

### Configuration {#configuration-configuration}

- \[arch\] page\_size=16384; target unified on official profile macos-27.3-26C5035r: official IPSW \(kernelcache d1003b51...\), official \[root\] digests/UUIDs and signed root policies copied from UniXNU-sheng scripts/policies/macos-27.3-26C5035r.
- opd2404\_macos\_defconfig enables XNU\_SOURCE\_STORAGE, OWNER\_ROOT\_AUDIT/TRUST, NATIVE\_RAM\_BLOCK, OWNER\_CACHE/BOOT\_MANIFEST/DATA\_MOUNT/UNION\_SYSTEMOS and SHENG\_PMGR; links libPadKernelSupport.a and libShengSourceStorage.a.
- Upstream uefi-caihong pin: Project-Silicium Mu-Silicium fb4efb37.

### Procedure {#configuration-procedure}

- ./unixnu defconfig opd2404\_macos\_defconfig -D ../UniXNU-caihong --os macos-27; ./unixnu fetch; ./unixnu tree; scripts/run\_kernel.sh.

### Development findings {#configuration-findings}

- Kernel now builds end to end on Linux with the padded arm64e LLVM: 142,180,352 bytes, sha256 0235ee570f18112aa60b4bd257de4a13607cbd411de066af06c6b812b30b0d34, page\_size 16384, mapping\_complete=true, missing=&\#123;&\#125;, stubbed=&\#123;&\#125;, kernel member subtype 0xc0000002.
- Board patches superseded by upstream main were disabled: pmap-remove-batch, outside-RAM twig placement, board user-va/16K hunks, workloop active-event-source, CCIDX, library-validation. Optional 26C62 patches skipped: music-bridge, launch-constraint-26C62, NECP-signing-id.
- Baseline platform-hook stubs were added to package/KernelSupport.c; display/GPU archive is skipped unless UNIXNU\_PAD\_DISPLAY\_ARCHIVE=1.

### Completion criteria {#configuration-completion}

- A clean checkout reproduces the 16 KiB kernel and boot image on Linux.

### Current limits {#configuration-limits}

- Kernel is not yet runtime-qualified; no hardware boot has reached console.

### Next action {#configuration-next_action}

- Proceed from console bring-up to real Data seed and userdata images.

### Evidence {#configuration-evidence}

- `source`: [format-2 board configuration for opd2404](https://github.com/olivezane/UniXNU-caihong/blob/92abcf877f0ad0003233876335f7f6f4e4c0176c/board.toml)
- `host`: [kernel.macho 142,180,352 bytes sha256 0235ee570f18112aa60b4bd257de4a13607cbd411de066af06c6b812b30b0d34, mapping\_complete=true, missing/stubbed empty](https://github.com/olivezane/UniXNU-caihong/blob/92abcf877f0ad0003233876335f7f6f4e4c0176c/scripts/build_pad_source_storage.py)
  Command: <code>scripts/run_kernel.sh</code>. Revision: `bbfed42a3f924bed112fdd30cae0b98c467ddc7e`.

## Firmware and boot {#firmware}

`host-verified`

Components: `DarwinBoot`.

### Hardware and dependencies {#firmware-inputs}

- Mu-Silicium fb4efb37, caihongPkg overlay, stock uefi\_a sha256 48d9af01..., stock vendor\_boot\_b and dtbo\_b, live FDT.

### Configuration {#firmware-configuration}

- 4 MiB FD at 0xA7100000, header v4; Binaries/caihong generated from this tablet uefi\_a; composed DTB dtb\_idx=4 dtbo\_idx=1.

### Procedure {#firmware-procedure}

- CLANG\_BIN=/usr/bin ./unixnu build firmware -D ../UniXNU-caihong --os macos-27 --uefi ../UniXNU-caihong/sources/uefi-caihong.
- python3 scripts/compose\_caihong\_dtb.py --vendor-boot vendor\_boot\_b.img --dtbo dtbo\_b.img --live-fdt stock-fdt.bin --output .cache/firmware/caihong.dtb.

### Development findings {#firmware-findings}

- Host firmware builds succeeded with own stock DXE modules, SEC live-FDT patch and BootShim size patch; last clean console firmware hash must be reconfirmed after diagnostic builds.
- Composed DTB 1,187,316 bytes sha256 0d726be3... matches live FDT root identity.
- Hardware probes: empty UEFI \(sha 949ae1d4\), USB-log-only \(sha 9a2bada8\) and full console boot image \(sha 5a809963, 170 MB with 16 KiB kernel payload\) all produced a black screen and loss of USB until manual power-cycle. No UniXNU menu or kernel log observed yet.
- Diagnostic firmware with PAD\_PROBE\_USB\_LOG=1, PAD\_PROBE\_RESET=1, PAD\_PROBE\_EXCEPTION\_RESET=1 was built \(FD sha 54f9a28b..., boot image sha d77b4005...\) and awaits testing.

### Completion criteria {#firmware-completion}

- Firmware boots to UniXNU menu / kernel on the tablet.

### Current limits {#firmware-limits}

- Imported DarwinBoot OPD2404 patches do not apply to current UniXNU DarwinBoot and are not included. Two optional late-display vendor sections are not imported.
- Black-screen cause is not localized; no serial/UART log path available.

### Next action {#firmware-next_action}

- Capture a USB bulk log from the PAD\_PROBE USB-log+reset diagnostic; if still absent, isolate BootShim/early UEFI versus menu/display with reference probe defines.

### Evidence {#firmware-evidence}

- `host`: [4,194,304-byte debug FD; PAD probe build and clean build hashes recorded in docs/status.md](https://github.com/olivezane/UniXNU-caihong/blob/92abcf877f0ad0003233876335f7f6f4e4c0176c/scripts/prepare_firmware.py)
  Command: <code>CLANG_BIN=/usr/bin ./unixnu build firmware -D ../UniXNU-caihong --os macos-27 --uefi ../UniXNU-caihong/sources/uefi-caihong</code>. Revision: `bbfed42a3f924bed112fdd30cae0b98c467ddc7e`.

## CPU and interrupts {#cpu}

`planned`

Components: `ArmCpu`.

### Hardware and dependencies {#cpu-inputs}

- SM8650 8 cores; GICv3 and generic timer from stock firmware.

### Configuration {#cpu-configuration}

- Pending a visible kernel console and real root images.

### Procedure {#cpu-procedure}

- No device procedure executed.

### Development findings {#cpu-findings}

- Kernel links with ArmCpu and baseline hook stubs; PSCI idle not enabled.

### Completion criteria {#cpu-completion}

- Subsystem passes its documented host and device checks.

### Current limits {#cpu-limits}

- Not started; hardware unverified.

### Next action {#cpu-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### Evidence {#cpu-evidence}

Collect evidence using the next action.

## Memory and DMA {#memory}

`planned`

### Hardware and dependencies {#memory-inputs}

- 16 GiB LPDDR5X from stock FDT/ddr-regions.

### Configuration {#memory-configuration}

- Pending a visible kernel console and real root images.

### Procedure {#memory-procedure}

- No device procedure executed.

### Development findings {#memory-findings}

- Official 16 KiB twig-aligned outside-memory adoption in upstream patches.

### Completion criteria {#memory-completion}

- Subsystem passes its documented host and device checks.

### Current limits {#memory-limits}

- Not started; hardware unverified.

### Next action {#memory-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### Evidence {#memory-evidence}

Collect evidence using the next action.

## Storage and root {#storage}

`planned`

Components: `ShengUfs`, `RamBlock`, `VirtioMmioBlock`, `VerifiedRoot`.

### Hardware and dependencies {#storage-inputs}

- UFS 4.0 LUN0, userdata sda14 LBA 3769068..123786234 at 4096 bytes; user approved overwriting userdata.

### Configuration {#storage-configuration}

- Pending a visible kernel console and real root images.

### Procedure {#storage-procedure}

- No device procedure executed.

### Development findings {#storage-findings}

- Source-storage archive builds with shipped 26C5035r root policies; boot image currently carries a 4 KiB dummy Data file only.

### Completion criteria {#storage-completion}

- Subsystem passes its documented host and device checks.

### Current limits {#storage-limits}

- Not started; hardware unverified.

### Next action {#storage-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### Evidence {#storage-evidence}

Collect evidence using the next action.

## Display {#display}

`planned`

Components: `GopFramebuffer`.

### Hardware and dependencies {#display-inputs}

- 3000x2120 dual-DSI CSOT NT36532 panel with DSC.

### Configuration {#display-configuration}

- Pending a visible kernel console and real root images.

### Procedure {#display-procedure}

- No device procedure executed.

### Development findings {#display-findings}

- Board display archive skipped in baseline kernel; no hardware display output observed yet.

### Completion criteria {#display-completion}

- Subsystem passes its documented host and device checks.

### Current limits {#display-limits}

- Not started; hardware unverified.

### Next action {#display-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### Evidence {#display-evidence}

Collect evidence using the next action.

## Input {#input}

`planned`

### Hardware and dependencies {#input-inputs}

- Novatek NT36532 touch/stylus, PMIC keys, official keyboard/trackpad.

### Configuration {#input-configuration}

- Pending a visible kernel console and real root images.

### Procedure {#input-procedure}

- No device procedure executed.

### Development findings {#input-findings}

- Reference sources imported, not compiled or validated.

### Completion criteria {#input-completion}

- Subsystem passes its documented host and device checks.

### Current limits {#input-limits}

- Not started; hardware unverified.

### Next action {#input-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### Evidence {#input-evidence}

Collect evidence using the next action.

## GPU {#gpu}

`planned`

Components: `Adreno740`, `NativeMetal`.

### Hardware and dependencies {#gpu-inputs}

- Adreno 750, stock GPU firmware, 16 KiB CPU + 4 KiB GPU SMMU.

### Configuration {#gpu-configuration}

- Pending a visible kernel console and real root images.

### Procedure {#gpu-procedure}

- No device procedure executed.

### Development findings {#gpu-findings}

- Not enabled in baseline kernel or payload.

### Completion criteria {#gpu-completion}

- Subsystem passes its documented host and device checks.

### Current limits {#gpu-limits}

- Not started; hardware unverified.

### Next action {#gpu-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### Evidence {#gpu-evidence}

Collect evidence using the next action.

## Network {#network}

`planned`

### Hardware and dependencies {#network-inputs}

- WCN7850 Wi-Fi and Bluetooth.

### Configuration {#network-configuration}

- Pending a visible kernel console and real root images.

### Procedure {#network-procedure}

- No device procedure executed.

### Development findings {#network-findings}

- Reference sources imported, not selected.

### Completion criteria {#network-completion}

- Subsystem passes its documented host and device checks.

### Current limits {#network-limits}

- Not started; hardware unverified.

### Next action {#network-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### Evidence {#network-evidence}

Collect evidence using the next action.

## Audio {#audio}

`planned`

### Hardware and dependencies {#audio-inputs}

- ADSP AudioReach, six AW88261 amplifiers, WCD939x, CoreAudio HAL.

### Configuration {#audio-configuration}

- Pending a visible kernel console and real root images.

### Procedure {#audio-procedure}

- No device procedure executed.

### Development findings {#audio-findings}

- Reference sources imported, not selected.

### Completion criteria {#audio-completion}

- Subsystem passes its documented host and device checks.

### Current limits {#audio-limits}

- Not started; hardware unverified.

### Next action {#audio-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### Evidence {#audio-evidence}

Collect evidence using the next action.

## Power {#power}

`planned`

### Hardware and dependencies {#power-inputs}

- PM8550 PMIC GLINK, TSENS thermal, battery, charging.

### Configuration {#power-configuration}

- Pending a visible kernel console and real root images.

### Procedure {#power-procedure}

- No device procedure executed.

### Development findings {#power-findings}

- Reference sources imported; sleep disabled in board ADT defaults.

### Completion criteria {#power-completion}

- Subsystem passes its documented host and device checks.

### Current limits {#power-limits}

- Not started; hardware unverified.

### Next action {#power-next_action}

- Wait for console/storage bring-up before enabling this subsystem.

### Evidence {#power-evidence}

Collect evidence using the next action.

## Image assembly {#packaging}

`planned`

### Hardware and dependencies {#packaging-inputs}

- BootShim, UniXNU payload, 16 KiB kernel, trust caches, optional Data seed and GPU addon; public GitHub repository olivezane/UniXNU-caihong.

### Configuration {#packaging-configuration}

- board payload size temporarily 160 MiB for console bring-up; \[payload.runtime\] enabled=false; console boot image 170,258,432 bytes sha256 5a809963... built with dummy 4 KiB Data file.

### Procedure {#packaging-procedure}

- Host: unixnu build payload --data-ramdisk dummy --trust-cache profile-trust.bundle --unique-chip-id 4f504432; unixnu bootimg.

### Development findings {#packaging-findings}

- First boot image containing the real 16 KiB kernel was accepted by fastboot boot but showed black screen.
- Linux Data seed, userdata image and GPU addon are not built yet; package workflow still template.

### Completion criteria {#packaging-completion}

- A fresh checkout reproduces boot.img and userdata and the tablet reaches a visible UniXNU menu/console.

### Current limits {#packaging-limits}

- Only host build verified.

### Next action {#packaging-next_action}

- After UEFI diagnostics, build real Data seed/userdata and rewrite GitHub Actions workflow.

### Evidence {#packaging-evidence}

Collect evidence using the next action.

## Diagnostics {#diagnostics}

`planned`

### Hardware and dependencies {#diagnostics-inputs}

- Framebuffer vc-text console, PadUsbLogDxe USB bulk log, UFS trace and Sahara recovery notes from reference package.

### Configuration {#diagnostics-configuration}

- Fastboot and ADB root verified; raw backup verified.

### Procedure {#diagnostics-procedure}

- scripts/capture\_caihong\_usblog.py polls USB 1209:0001 and reads the PADLOG01 bulk-IN stream.

### Development findings {#diagnostics-findings}

- No diagnostic channel from our UEFI has produced output yet; three probe boots black-screened.

### Completion criteria {#diagnostics-completion}

- A failed probe can be diagnosed or the tablet returned to Android/fastboot.

### Current limits {#diagnostics-limits}

- Reference trace/recovery scripts still target another serial and private artifacts.

### Next action {#diagnostics-next_action}

- Test the USB-log+probe-reset firmware with capture running before boot.

### Evidence {#diagnostics-evidence}

Collect evidence using the next action.

</div>
