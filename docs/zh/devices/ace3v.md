# OnePlus Ace 3V \(PJF110\)

[ymnb444/UniXNU-ace3v](https://github.com/ymnb444/UniXNU-ace3v)

<div v-pre>

OnePlus Ace 3V \(PJF110\) first-pass bring-up: hardware inputs collected, fastboot boot verified, device repo skeleton resolves on host; no kernel build or device run yet.

源记录: [porting.toml](https://github.com/ymnb444/UniXNU-ace3v/blob/95e929c78849e4ef8572afa9bfd1cdab1e6eb93b/porting.toml), `95e929c78849e4ef8572afa9bfd1cdab1e6eb93b`.

本页按设备记录自动生成。

| 部分 | 状态 |
| --- | --- |
| [配置](#configuration) | `host-verified` |
| [固件与启动](#firmware) | `planned` |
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

`host-verified`

组件: `ArmDTPlatform`, `ArmCpu`, `SoftwareAES`, `XnuPrelink`.

### 硬件与依赖 {#configuration-inputs}

- OnePlus Ace 3V \(PJF110, OP5CFBL1\), SM7675 \(cliffs\), Adreno 732 0x43030b00 / gen7\_11\_0, 12 GB LPDDR5X, UFS 4.0 at 1d84000.ufshc.
- Measured device inputs recorded in docs/HARDWARE.md: CPU capacity/freq-domain map \(cpu0-2 0x400 E, cpu3-6 0x69a P, cpu7 0x733 P\), 9 GiB high DRAM window 0x8c0000000+0x240000000, userdata first\_lba 0x3d82ec last\_lba 0x3a773fa \(LBA 4096\), splash\_region 0xe3940000+0x2b00000.
- UniXNU main branch OS profile ipados-27.0.1-24A446 and UniXNU-sm7675-common SoC layer \(same as uke\).

### 配置 {#configuration-configuration}

- schema\_version = 2, name ace3v, soc\_source sm7675, os\_profile ipados-27.0.1-24A446, kit ace3v, configs/ace3v\_ipados27\_defconfig \(first-pass copy of uke\_ipados27\_defconfig\).
- dts/ace3v.dts: model OnePlus Ace 3V, compatible oneplus,ace3v + qcom,sm7675, memory@8c0000000 9 GiB, same 8-CPU E/P cluster map as measured on the Ace 3V DT.
- GPU firmware pins updated to the Ace 3V /vendor/firmware files: gmu sha 435c7bac..., sqe sha eee95622... \(67348 B\), zap sha f93b73b9... \(12088 B\) - different from uke for sqe/zap.

### 操作步骤 {#configuration-procedure}

- ./unixnu defconfig ace3v\_ipados27\_defconfig -D ../UniXNU-ace3v
- ./unixnu fetch -D ../UniXNU-ace3v &amp;&amp; ./unixnu status --json -D ../UniXNU-ace3v
- ./unixnu tree -D ../UniXNU-ace3v
- python3 scripts/porting-record.py check --device ../UniXNU-ace3v

### 开发经验 {#configuration-findings}

- First-pass skeleton derived from UniXNU-uke because the Ace 3V and uke share SM7675 + Adreno 732; device repo absent from the UniXNU device list before this work.
- fastboot boot of the stock boot\_b.img works on the Ace 3V ABL \(unlocked, current slot b\), so RAM-boot bring-up does not need partition writes.
- Ace 3V touch is Synaptics S3910 \(syna\_tcm\), not the Novatek NT36532 used by uke; panel is AA553\_P\_7\_A0001\_dsc\_cmd, not O82.
- GPU firmware from the Ace 3V vendor partition differs from uke for gen71100\_sqe.fw and gen71100\_zap.mbn; pins use the Ace 3V hashes.

### 完成条件 {#configuration-completion}

- All source pins resolve with the intended overrides; ./unixnu status/tree complete; porting-record check passes.

### 当前范围 {#configuration-limits}

- UEFI platform package \(uefi-ace3v\), kernel build and on-device bring-up are not started; \[firmware\] config/dsc/fd still carry uke placeholder values.

### 下一步 {#configuration-next_action}

- Create uefi-ace3v from uefi-uke \(Ace 3V memory map, buttons/display\), then run the kernel build in GitHub Actions.

### 证据 {#configuration-evidence}

- `host`: [defconfig, fetch, status --json and tree complete for path out/ace3v/ipados-27.0.1-24A446/ace3v\_ipados27](https://github.com/ymnb444/UniXNU-ace3v/blob/95e929c78849e4ef8572afa9bfd1cdab1e6eb93b/docs/HARDWARE.md)
  Command: <code>./unixnu defconfig ace3v_ipados27_defconfig -D ../UniXNU-ace3v &amp;&amp; ./unixnu fetch -D ../UniXNU-ace3v &amp;&amp; ./unixnu status --json -D ../UniXNU-ace3v &amp;&amp; ./unixnu tree -D ../UniXNU-ace3v</code>. Revision: `d54279f45aa8d6a9a33a77cadebb144f05eb5a38`.

## 固件与启动 {#firmware}

`planned`

组件: `DarwinBoot`.

### 硬件与依赖 {#firmware-inputs}

- Mu-Silicium UEFI checkout: uefi-ace3v does not exist yet; uefi-uke is the reference \(Platforms/Xiaomi/ukePkg\).
- fastboot variables measured on the Ace 3V: product PJF110, unlocked yes, slot-count 2, current slot b, max-download-size 805306368.

### 配置 {#firmware-configuration}

- \[firmware\] still carries uke config/dsc/fd placeholders marked TODO\(ace3v\); DEVICE\_MODEL ace3v, BUILDID\_STRING ace3v-research, payload volume ACE3VESP.

### 操作步骤 {#firmware-procedure}

- fastboot boot boot\_b.img tested \(stock image, temporary boot only\)
- TODO: build uefi-ace3v, then fastboot boot boot.img

### 开发经验 {#firmware-findings}

- Ace 3V ABL accepts fastboot boot and boots the stock v4 boot image from RAM; no partition write needed for RAM-boot tests.
- Stock DT already has /reserved-memory/splash\_region 0xe3940000+0x2b00000, same address as uke.

### 完成条件 {#firmware-completion}

- UEFI firmware builds with an Ace 3V platform, displays the UniXNU menu and hands off to DarwinBoot/XNU.

### 当前范围 {#firmware-limits}

- No Ace 3V UEFI platform or firmware image built yet.

### 下一步 {#firmware-next_action}

- Fork uefi-uke into uefi-ace3v; adapt memory map \(9 GiB high window\), GOP display and buttons; build firmware.

### 证据 {#firmware-evidence}

按下一步操作收集证据。

## CPU 与中断 {#cpu}

`planned`

组件: `ArmCpu`, `ArmDTPlatform`, `ArmVirtPlatform`.

### 硬件与依赖 {#cpu-inputs}

- 8 CPUs, MPIDR affinity 0x0..0x700; capacity-dmips-mhz/qcom,freq-domain: cpu0-2 0x400/domain0, cpu3-6 0x69a/domain1, cpu7 0x733/domain2 \(measured on Ace 3V DT, same as uke\).
- DT compatible qcom,kryo; timebase-frequency 19200000.

### 配置 {#cpu-configuration}

- dts/acev3 CPUs use arm,cortex-a720 nodes \(from uke template\) with unixnu,cluster-type E for cpu0-2 and P for cpu3-7.

### 操作步骤 {#cpu-procedure}

- ./unixnu payload \(after firmware exists\) with kernel argument armcpu-spi-ipi=1 as in uke board.toml

### 开发经验 {#cpu-findings}

- Measured Ace 3V cluster map is identical to uke; no board delta expected for CPU bring-up.

### 完成条件 {#cpu-completion}

- Every enabled CPU reaches its entry checkpoint and timer/IPI handling works on each enabled CPU.

### 当前范围 {#cpu-limits}

- Not yet built or run on the Ace 3V.

### 下一步 {#cpu-next_action}

- Verify after the first XNU payload boots.

### 证据 {#cpu-evidence}

按下一步操作收集证据。

## 内存与 DMA {#memory}

`planned`

组件: `RamBlock`.

### 硬件与依赖 {#memory-inputs}

- Ace 3V DT memory/reg high window: 0x8c0000000+0xc0000000 and 0x980000000+0x180000000 \(contiguous 9 GiB, base 0x8c0000000 size 0x240000000\).
- splash\_region 0xe3940000+0x2b00000; UFS 1d84000.ufshc.

### 配置 {#memory-configuration}

- dts/ace3v.dts memory@8c0000000 reg = &lt;8 0xc0000000 2 0x40000000&gt;; board.toml \[payload\] dram\_base 0x8C0000000 dram\_size 0x240000000 \(same as uke\).

### 操作步骤 {#memory-procedure}

- TODO after firmware build: compare UEFI memory map with dts/ace3v.dts reserved memory.

### 开发经验 {#memory-findings}

- Ace 3V high DRAM window equals uke byte-for-byte in base and size.

### 完成条件 {#memory-completion}

- All handoff regions are accounted for and DMA engines use the documented cache policy.

### 当前范围 {#memory-limits}

- UEFI MemoryMapLib for Ace 3V not written yet.

### 下一步 {#memory-next_action}

- Derive uefi-ace3v MemoryMapLib from the Ace 3V fdt.dtb reserved-memory nodes and the 9 GiB high window.

### 证据 {#memory-evidence}

按下一步操作收集证据。

## 存储与根卷 {#storage}

`planned`

组件: `ShengUfs`, `RamBlock`, `VirtioMmioBlock`, `VirtioMmioConsole`, `VerifiedRoot`.

### 硬件与依赖 {#storage-inputs}

- UFS 4.0 at 1d84000.ufshc \(same as uke\); GPT LBA 4096 on sda \(LUN0\): super 0x182ec-0x3d82eb \(15 GiB\), userdata 0x3d82ec-0x3a773fa \(218.49 GiB\).
- Backup of GPT/boot/vendor\_boot/init\_boot/dtbo/recovery/vbmeta \(a/b\) saved in project dir device-info/20261221-201054/backup.

### 配置 {#storage-configuration}

- board.toml \[userdata\] first\_lba 0x3d82ec last\_lba 0x3a773fa lba\_bytes 4096; windows OS/SystemOS as in uke for ipados-27.0.1-24A446.

### 操作步骤 {#storage-procedure}

- TODO: ShengUfs bring-up and, much later, dual-system partition creation \(not to be done without explicit user approval; never erase userdata\).

### 开发经验 {#storage-findings}

- Partition layout differs from uke \(uke userdata was 0x1549800..0x1d496ff\); Ace 3V userdata is 218.49 GiB and its tail is free for the future unixnu partition.

### 完成条件 {#storage-completion}

- Reads: SCSI capacity, GPT and OS/SystemOS windows match; Root: launchd starts from the root volume.

### 当前范围 {#storage-limits}

- Not started; no partition or userdata writes are allowed without explicit user instruction.

### 下一步 {#storage-next_action}

- After UEFI: validate UFS register base and clock/PHY bring-up on the Ace 3V.

### 证据 {#storage-evidence}

按下一步操作收集证据。

## 显示 {#display}

`planned`

组件: `GopFramebuffer`, `NativeUfs`.

### 硬件与依赖 {#display-inputs}

- Panel: qcom,mdss\_dsi\_panel\_AA553\_P\_7\_A0001\_dsc\_cmd \(DSC command mode\), 2772x1240, density 560, 120 Hz class; cmdline msm\_drm.dsi\_display0=qcom,mdss\_dsi\_panel\_AA553\_P\_7\_A0001\_dsc\_cmd:PanelID-0x00810401.
- splash\_region 0xe3940000+0x2b00000 present in stock DT.

### 配置 {#display-configuration}

- GopFramebuffer component selected as in uke; panel timing/DPU config from uke O82 is NOT valid for AA553.

### 操作步骤 {#display-procedure}

- TODO: capture panel timing and DSI PHY/ctrl registers from the Ace 3V stock DT and vendor driver, then port GopFramebuffer.

### 开发经验 {#display-findings}

- Ace 3V panel is different from uke's O82; this is expected to be the hardest display delta for first light.

### 完成条件 {#display-completion}

- A known frame appears with correct geometry and colors, then userland presentation and backlight controls work.

### 当前范围 {#display-limits}

- No panel timings captured yet beyond the compatible string and splash region.

### 下一步 {#display-next_action}

- Extract the AA553\_P\_7\_A0001 DSI timing/DPU nodes from the stock DT and/or vendor kernel source.

### 证据 {#display-evidence}

按下一步操作收集证据。

## 输入 {#input}

`planned`

组件: `ShengHidInput`, `ShengNovatekTouch`, `QcomGeniSpi`.

### 硬件与依赖 {#input-inputs}

- Touch IC: Synaptics S3910 \(syna\_tcm\), input device touchpanel, Phys synaptics\_tcm/touch\_input; cmdline touch\_panel0=0:synaptics-s3910.
- uke used ShengNovatekTouch \(NT36532\) - not applicable here.

### 配置 {#input-configuration}

- Component list still includes ShengNovatekTouch from uke template \(TODO: replace with a Synaptics S3910 touch driver\); QcomGeniSpi selected.

### 操作步骤 {#input-procedure}

- TODO: dump S3910 firmware, DT touch node \(SPI/I2C address, IRQ GPIO\) and write/port the touch driver.

### 开发经验 {#input-findings}

- Same touch IC family as OnePlus Ace 6 \(s3910\) per vendor cmdline, different from uke.

### 完成条件 {#input-completion}

- Touches map to the display, simultaneous contacts keep stable IDs, release events arrive, buttons produce expected HID reports.

### 当前范围 {#input-limits}

- No touch driver work done.

### 下一步 {#input-next_action}

- Pull S3910 firmware and DT node; check whether a public S3910 driver exists to adapt.

### 证据 {#input-evidence}

按下一步操作收集证据。

## GPU {#gpu}

`planned`

组件: `Adreno740`, `AdrenoMetal`, `AdrenoFirmware`, `AdrenoPM4`, `ArmSmmu4K`, `Sm7675Platform`, `Sm8550Platform`, `AirNir`.

### 硬件与依赖 {#gpu-inputs}

- Adreno 732, chip 0x43030b00 / gen7\_11\_0; kgsl-3d0@3d00000; gmu@3d69000 reg 0x3d68000+0x37000 and 0xb280000+0x10000; kgsl-smmu@3da0000 reg 0x3da0000+0x40000.
- Frequencies \(9\): 950 900 835 736 684 633 500 353 255 MHz; min=255 MHz current.
- Ace 3V firmware: gen71100\_gmu.bin 80680 B sha 435c7bac...; gen71100\_sqe.fw 67348 B sha eee95622...; gen71100\_zap.mbn 12088 B sha f93b73b9...

### 配置 {#gpu-configuration}

- \[gpu\] keeps the SM7675/uke register and OPP values \(verified equal from Ace 3V DT/ kgsl sysfs\); firmware pins use Ace 3V hashes in board.toml and proprietary-files.txt.

### 操作步骤 {#gpu-procedure}

- TODO: copy the firmware files into the firmware cache after building; re-run the uke GPU scripts with Ace 3V DT facts.

### 开发经验 {#gpu-findings}

- All probed GPU addresses and the 9-step frequency table match uke; only sqe/zap firmware hashes differ.

### 完成条件 {#gpu-completion}

- GPU submissions complete, fence handling correct, a known image renders and Metal presents it.

### 当前范围 {#gpu-limits}

- No build or GPU run yet.

### 下一步 {#gpu-next_action}

- After firmware/UFS/display: adapt prepare-uke-gmu.py inputs from the Ace 3V DT.

### 证据 {#gpu-evidence}

按下一步操作收集证据。

## 网络 {#network}

`planned`

### 硬件与依赖 {#network-inputs}

- Wi-Fi/BT: qcom,wcn6750 in DT; vendor /vendor/firmware/bdwlan\* files present.

### 配置 {#network-configuration}

- No network component selected yet.

### 操作步骤 {#network-procedure}

- TODO later.

### 开发经验 {#network-findings}

- Not started.

### 完成条件 {#network-completion}

- Network adapter probes and transfers packets.

### 当前范围 {#network-limits}

- Out of scope for first light.

### 下一步 {#network-next_action}

- Defer.

### 证据 {#network-evidence}

按下一步操作收集证据。

## 音频 {#audio}

`planned`

### 硬件与依赖 {#audio-inputs}

- Audio/DSP not probed yet.

### 配置 {#audio-configuration}

- No audio component selected yet.

### 操作步骤 {#audio-procedure}

- TODO later.

### 开发经验 {#audio-findings}

- Not started.

### 完成条件 {#audio-completion}

- Audio routes work.

### 当前范围 {#audio-limits}

- Out of scope for first light.

### 下一步 {#audio-next_action}

- Defer.

### 证据 {#audio-evidence}

按下一步操作收集证据。

## 电源 {#power}

`planned`

组件: `Adreno740`, `AppleKeyStoreState`.

### 硬件与依赖 {#power-inputs}

- Battery 5500 mAh dual-cell 100 W \(SUPERVOOC S\); power supply uevents collected \(device-info\).

### 配置 {#power-configuration}

- Power components not adapted.

### 操作步骤 {#power-procedure}

- TODO later.

### 开发经验 {#power-findings}

- Not started.

### 完成条件 {#power-completion}

- Battery/charging telemetry and power policy work.

### 当前范围 {#power-limits}

- No work done.

### 下一步 {#power-next_action}

- Defer until after display/GPU.

### 证据 {#power-evidence}

按下一步操作收集证据。

## 镜像组装 {#packaging}

`planned`

组件: `DarwinBoot`, `XnuPrelink`, `VerifiedRoot`.

### 硬件与依赖 {#packaging-inputs}

- Payload/boot image flow copied from uke \(160 MiB FAT, UEFI compression, boot header v4\).

### 配置 {#packaging-configuration}

- board.toml \[payload\], \[bootimg.image\] and dtb\_node splash\_region kept from uke; \[firmware\] fd still uke path \(TODO\).

### 操作步骤 {#packaging-procedure}

- TODO: after firmware exists, ./unixnu build payload &amp;&amp; ./unixnu bootimg &amp;&amp; fastboot boot boot.img

### 开发经验 {#packaging-findings}

- Ace 3V boot\_b is 192 MiB \(vs uke 96 MiB vendor\_boot limit note\); stock boot header v4.

### 完成条件 {#packaging-completion}

- A flashable/bootable image pair builds.

### 当前范围 {#packaging-limits}

- No build yet.

### 下一步 {#packaging-next_action}

- Build after uefi-ace3v exists.

### 证据 {#packaging-evidence}

按下一步操作收集证据。

## 诊断 {#diagnostics}

`planned`

组件: `AppleKeyStoreState`, `XnuPrelink`.

### 硬件与依赖 {#diagnostics-inputs}

- Log capture not started.

### 配置 {#diagnostics-configuration}

- Panic screen etc. copied from uke board.toml.

### 操作步骤 {#diagnostics-procedure}

- TODO: scan QR Advanced Logger / panic screen.

### 开发经验 {#diagnostics-findings}

- Not started.

### 完成条件 {#diagnostics-completion}

- Firmware and kernel logs are capturable.

### 当前范围 {#diagnostics-limits}

- No device run yet.

### 下一步 {#diagnostics-next_action}

- Defer.

### 证据 {#diagnostics-evidence}

按下一步操作收集证据。

</div>
