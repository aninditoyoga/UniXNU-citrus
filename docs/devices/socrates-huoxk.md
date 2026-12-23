# Xiaomi Redmi K60 Pro \(huoxk\)

[huoxk/UniXNU-socrates](https://github.com/huoxk/UniXNU-socrates)

<div v-pre>

Redmi K60 Pro 的 iOS 27.0.1、16 KiB 设备仓库整理基线。

Source record: [porting.toml](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/porting.toml), `9934a0b223217aa5d6ffbbe5d724b49dc84d4953`.

This page is generated from the device record.

| Area | Status |
| --- | --- |
| [Configuration](#configuration) | `implemented` |
| [Firmware and boot](#firmware) | `implemented` |
| [CPU and interrupts](#cpu) | `planned` |
| [Memory and DMA](#memory) | `planned` |
| [Storage and root](#storage) | `implemented` |
| [Display](#display) | `planned` |
| [Input](#input) | `planned` |
| [GPU](#gpu) | `planned` |
| [Network](#network) | `planned` |
| [Audio](#audio) | `planned` |
| [Power](#power) | `planned` |
| [Image assembly](#packaging) | `implemented` |
| [Diagnostics](#diagnostics) | `planned` |
| [cellular](#cellular) | `planned` |

## Configuration {#configuration}

`implemented`

Components: `AdrenoFirmware`, `AdrenoPM4`, `ArmSmmu4K`, `Sm8550Platform`, `VirtioMmioBlock`.

### Hardware and dependencies {#configuration-inputs}

- Redmi K60 Pro（socrates）板级配置。

### Configuration {#configuration-configuration}

- board.toml

### Procedure {#configuration-procedure}

- 配置本地依赖后运行 python3 -B scripts/check-socrates-config.py。

### Development findings {#configuration-findings}

- 只保留 Socrates iOS 24A446 目标。共享配置按 arm64e、SM8550、iOS 顺序加载。
- Socrates 设备配置已解析为 iOS 27.0.1（24A446）、arm64e、16 KiB。

### Completion criteria {#configuration-completion}

- 核对正式依赖固定版本。

### Current limits {#configuration-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#configuration-next_action}

- 核对正式依赖固定版本。

### Evidence {#configuration-evidence}

- `source`: [Socrates 设备配置已解析为 iOS 27.0.1（24A446）、arm64e、16 KiB。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/board.toml)

## Firmware and boot {#firmware}

`implemented`

Components: `DarwinBoot`, `ShengPreflight`, `XnuPrelink`.

### Hardware and dependencies {#firmware-inputs}

- Redmi K60 Pro（socrates）板级配置。
- 已发布的 huoxk/uefi-socrates 固件源码和该仓库 local-inputs.sha256 所列的本地构建输入。

### Configuration {#firmware-configuration}

- proprietary-files.txt
- UEFI 源码提交 f4c67d3fe15f61e00888e546769baff7b56d90a3，通过 --uefi 或 UNIXNU\_UEFI 指定。

### Procedure {#firmware-procedure}

- 配置本地依赖后运行 python3 -B scripts/check-socrates-config.py。

### Development findings {#firmware-findings}

- 固件预检核对 Socrates DSC、配置和 ABL DTB 的 SHA-256，不再引用平板 DTB。没有下载源时只核对本地输入。缺少本机 VPU 文件与哈希，暂停平板视频固件打包。
- 保留板级固件取材清单。

### Completion criteria {#firmware-completion}

- 核对 Socrates UEFI 来源和正式固件输入。

### Current limits {#firmware-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#firmware-next_action}

- 核对 Socrates UEFI 来源和正式固件输入。

### Evidence {#firmware-evidence}

- `source`: [保留板级固件取材清单。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/proprietary-files.txt)
- `source`: [发布的 Socrates 板级 DSC、FDF、内存映射与固件配置。配套 DTB 校验通过，完整固件构建和实机复测待完成。](https://github.com/huoxk/uefi-socrates/tree/f4c67d3fe15f61e00888e546769baff7b56d90a3)

## CPU and interrupts {#cpu}

`planned`

Components: `ArmCpu`.

### Hardware and dependencies {#cpu-inputs}

- Redmi K60 Pro（socrates）板级配置。

### Configuration {#cpu-configuration}

- configs/socrates\_ios27\_defconfig

### Procedure {#cpu-procedure}

- 按仓库 README 整理板级输入。

### Development findings {#cpu-findings}

- 保留本地 Socrates CPU 配置。

### Completion criteria {#cpu-completion}

- 按原机 CPU 拓扑复核启动参数。

### Current limits {#cpu-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#cpu-next_action}

- 按原机 CPU 拓扑复核启动参数。

### Evidence {#cpu-evidence}

- `source`: [保留本地 Socrates CPU 配置。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/configs/socrates_ios27_defconfig)

## Memory and DMA {#memory}

`planned`

Components: `ArmDTPlatform`.

### Hardware and dependencies {#memory-inputs}

- Redmi K60 Pro（socrates）板级配置。

### Configuration {#memory-configuration}

- dts/socrates.dts

### Procedure {#memory-procedure}

- 按仓库 README 整理板级输入。

### Development findings {#memory-findings}

- XNU 从 Socrates DTS 生成 ADT，保留启动帧缓冲和五个基带区域。
- 保留板级设备树及内存描述。

### Completion criteria {#memory-completion}

- 核对保留区及 DMA 输入。

### Current limits {#memory-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#memory-next_action}

- 核对保留区及 DMA 输入。

### Evidence {#memory-evidence}

- `source`: [保留板级设备树及内存描述。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/dts/socrates.dts)

## Storage and root {#storage}

`implemented`

Components: `AppleKeyStoreState`, `RamBlock`, `ShengUfs`, `VerifiedRoot`.

### Hardware and dependencies {#storage-inputs}

- Redmi K60 Pro（socrates）板级配置。

### Configuration {#storage-configuration}

- ShengUfs 固定于 d9cdb02ce0f9a601224612cbbc791dc71c101801。标准配置省略 ufs-rp=1。

### Procedure {#storage-procedure}

- 由正常打包入口执行 prepare-socrates-ufs.py storage，在隔离源码上应用补丁并生成 UFS 存储归档。

### Development findings {#storage-findings}

- 设备补丁同时用于存储归档和驱动编译检查，子模块保留上游内容。补丁包含 SMMU 接管修复和可选的并行读取。

### Completion criteria {#storage-completion}

- 实机核对启动与 UFS 读写，再单独测试并行读取。

### Current limits {#storage-limits}

- 并行读取尚未实机测试，默认关闭。

### Next action {#storage-next_action}

- 在专项测试中对比同一镜像的读取耗时、UFS 超时和 rp= 计数。

### Evidence {#storage-evidence}

- `source`: [固定基线上的六个补丁文件与日常版驱动源码一致。主机模型测试通过，存储归档和驱动编译检查均使用同一份补丁后源码。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/patches/ShengUfs/socrates.patch)

## Display {#display}

`planned`

Components: `GopFramebuffer`.

### Hardware and dependencies {#display-inputs}

- Redmi K60 Pro（socrates）M11 OLED 背光、灵动岛/状态栏布局与 16 KiB 显示配置。

### Configuration {#display-configuration}

- backlight=1，vsync=120，M11Panel DBV 下限 8，kMinNits=1/kMidNits=2，CoreBrightness 息屏防置零补丁与 /private/var/ngpu/light 双目录挂载；SocratesUI.dylib 灵动岛整体上移 -8.83 pt、状态栏 18 pt 边距钳制及键盘听写通知风暴节流修复。

### Procedure {#display-procedure}

- 按仓库 README 整理板级输入，合入 M11 OLED 背光、亮屏恢复补丁及 SocratesUI 布局/键盘防风暴适配源码。

### Development findings {#display-findings}

- 工作区 16 KiB 实机已验证 M11 OLED 背光调节、低亮度下限（DBV 8）、息屏亮屏后持续可调、120Hz 刷新、灵动岛单层遮盖挖孔、状态栏左右对齐及键盘输入流畅修复；本仓库尚未执行完整重建。环境光挂起。

### Completion criteria {#display-completion}

- 从本仓库干净构建并复测亮度控制与息屏唤醒。

### Current limits {#display-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#display-next_action}

- 从本仓库干净构建并复测亮度控制与息屏唤醒。

### Evidence {#display-evidence}

- `source`: [保存 M11 OLED 背光驱动、最低亮度下限与唤醒重同步逻辑，配套 UniXNUBacklight.dylib 挂载与 CoreBrightness 息屏防置零补丁。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/package/AppleARMBacklight.cpp)

## Input {#input}

`planned`

Components: `QcomGeniSpi`, `ShengHidInput`, `ShengNovatekTouch`.

### Hardware and dependencies {#input-inputs}

- Redmi K60 Pro（socrates）板级配置。

### Configuration {#input-configuration}

- package/GoodixTouchProbe.cpp

### Procedure {#input-procedure}

- 按仓库 README 整理板级输入。

### Development findings {#input-findings}

- Goodix 使用 sheng-touch=4。共享构建仍读取 Novatek 输入，文件移至本地固件缓存。
- 保存 Goodix 板级代码。

### Completion criteria {#input-completion}

- 核对 Socrates 触控配置和默认驱动选择。

### Current limits {#input-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#input-next_action}

- 核对 Socrates 触控配置和默认驱动选择。

### Evidence {#input-evidence}

- `source`: [保存 Goodix 板级代码。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/package/GoodixTouchProbe.cpp)

## GPU {#gpu}

`planned`

Components: `Adreno740`, `NativeMetal`.

### Hardware and dependencies {#gpu-inputs}

- Redmi K60 Pro（socrates）板级配置。

### Configuration {#gpu-configuration}

- scripts/build-adreno740-kits.py

### Procedure {#gpu-procedure}

- 按仓库 README 整理板级输入。

### Development findings {#gpu-findings}

- 保留日常版 socrates-canvas=1、dpu-scanout=0 和 dpu-ubwc=2。参数不代表硬件直出已经启用。
- 保存本机 GPU 构建配置改动。

### Completion criteria {#gpu-completion}

- 核对 NativeMetal 与显示版本。

### Current limits {#gpu-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#gpu-next_action}

- 核对 NativeMetal 与显示版本。

### Evidence {#gpu-evidence}

- `source`: [保存本机 GPU 构建配置改动。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/scripts/build-adreno740-kits.py)

## Network {#network}

`planned`

Components: `Ath12kWifi`, `QcaBluetooth`, `QcomDwc3`.

### Hardware and dependencies {#network-inputs}

- Redmi K60 Pro（socrates）WCN7850 Wi-Fi 7 电源轨与 PCIe0 PHY 配置（对照 live.dtb 与 WoA-socrates）。

### Configuration {#network-configuration}

- wifi=5 wifi-aj=0，PMIC reg 0x45=3，kRails 电压（smpg5=1000/smpg2=980/smpg4=1350/smpg6=1900 mV）及 PCIe0 PHY 电源轨（ldoe1=880/ldoe3=1200/ldof3=912 mV）。

### Procedure {#network-procedure}

- 按仓库 README 整理板级输入，保留 WCN7850 电源轨与 PCIe0 PHY 适配。

### Development findings {#network-findings}

- USB 编译和源码哈希记录统一使用 package/QcomDwc3.cpp。复用 ABL 留下的 SID 0x40 映射并选择 USB 2.0 UTMI。共享子模块提供 PHY 和 UCSI 头文件，构建记录跟随实际的 iPhone USB ABI 文件。
- 日常开发版已确认蓝牙可用。蓝牙检查使用 Socrates 设备树和独立的旧版种子记录。Wi-Fi 事件测试使用主仓库共享补丁。
- 工作区实机已可正常开启 Wi-Fi 并扫描到周围网络；本仓库整理后尚未重新构建验证关联与吞吐。

### Completion criteria {#network-completion}

- 从本仓库干净构建并分别验证 Wi-Fi 连接与蓝牙。

### Current limits {#network-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#network-next_action}

- 完整构建后核对 USB 源码哈希，实机验证 Mac 首次识别和拔插重连。分别验证 Wi-Fi 连接与蓝牙。

### Evidence {#network-evidence}

- `source`: [USB 编译步骤仅选择板级源码，缺少源码或共享头文件时停止。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/scripts/build-gop-legacy-display-27.py)
- `source`: [保留 WCN7850 PMIC、电源轨电压与 PCIe0 PHY 电源轨适配。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/package/WifiProbe.cpp)

## Audio {#audio}

`planned`

Components: `NativeIOA2Audio`.

### Hardware and dependencies {#audio-inputs}

- Redmi K60 Pro（socrates）板级配置。

### Configuration {#audio-configuration}

- development/e16g/README.md

### Procedure {#audio-procedure}

- 按仓库 README 整理板级输入。

### Development findings {#audio-findings}

- AudioProbe 启动参数对齐为 audio=1 和 adsp-fw=modem:。日常测试中关机菜单有振动，桌面长按与普通开关无感。时钟实验仅保留源码。
- E16G 历史实机已确认播放与录音。整理后的标准打包尚未验证。
- E16AI 实机通过 USB 读到四个 NativeIOA2Device，各有一个客户端，未发现 /product/haptics 或 AHSFirmwareReadyNotifier。E16AJ 在 iOS 27 设备树增加触感能力，并在 PM8550B 探测和 Actuator 注册成功后发布就绪通知。E16AJ 实机已读到两者及 79 个非零包络、14 次启动、14 次停止，写入错误为零，用户未感觉到振动。
- E16AK 单独在日常版 16K 配方中启用开机双脉冲，保持 1400 mV、5714 µs，选用 SPMI 输入并启用自动谐振、闭环制动。短触感保持 20 ms，取消立即停止，末次采样后 30 ms 超时。主机模拟及 518/518 打包检查通过。

### Completion criteria {#audio-completion}

- 把 E16G 配方接入标准构建并进行播放、录音回归。

### Current limits {#audio-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#audio-next_action}

- 对比关机菜单和主屏长按触感，读取 SocratesHapticsStats 及 \[haptics\] 的 boot-mask、hpwr、fault、play 和 boost。
- 把 E16G 配方接入标准构建并进行播放、录音回归。

### Evidence {#audio-evidence}

- `source`: [E16G 历史实机已确认播放与录音。整理后的标准打包尚未验证。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/development/e16g/README.md)

## Power {#power}

`planned`

### Hardware and dependencies {#power-inputs}

- Redmi K60 Pro（socrates）板级配置。

### Configuration {#power-configuration}

- board.toml

### Procedure {#power-procedure}

- 按仓库 README 整理板级输入。

### Development findings {#power-findings}

- 配置启用 adsp=2、battery=1 和 backlight=1。
- 保留已有板级配置，电源适配结果待重新归档。

### Completion criteria {#power-completion}

- 分别记录按键、电量和休眠实测。

### Current limits {#power-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#power-next_action}

- 分别记录按键、电量和休眠实测。

### Evidence {#power-evidence}

- `source`: [保留已有板级配置，电源适配结果待重新归档。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/board.toml)

## Image assembly {#packaging}

`implemented`

### Hardware and dependencies {#packaging-inputs}

- Redmi K60 Pro（socrates）板级配置。

### Configuration {#packaging-configuration}

- scripts/package.sh

### Procedure {#packaging-procedure}

- 配置本地依赖后运行 python3 -B scripts/check-socrates-config.py。

### Development findings {#packaging-findings}

- 采用主仓库的通用 package.sh，单一 iOS 目标通过 board.toml 选择。手动工作流只检查构建计划。

### Completion criteria {#packaging-completion}

- 准备 Socrates 固件输入，再从干净检出构建。

### Current limits {#packaging-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#packaging-next_action}

- 准备 Socrates 固件输入，再从干净检出构建。

### Evidence {#packaging-evidence}

- `source`: [采用主仓库的通用 package.sh，单一 iOS 目标通过 board.toml 选择。手动工作流只检查构建计划。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/scripts/package.sh)

## Diagnostics {#diagnostics}

`planned`

Components: `QcomIris`.

### Hardware and dependencies {#diagnostics-inputs}

- Redmi K60 Pro（socrates）板级配置。

### Configuration {#diagnostics-configuration}

- package/BootLog.c

### Procedure {#diagnostics-procedure}

- 按仓库 README 整理板级输入。

### Development findings {#diagnostics-findings}

- 移除继承的平板测试报告，设备日志留在 Git 之外。
- 保留持久日志和诊断源码。

### Completion criteria {#diagnostics-completion}

- 核对新镜像的启动号和日志字段。

### Current limits {#diagnostics-limits}

- 本仓库整理后尚未重新构建或实测。

### Next action {#diagnostics-next_action}

- 核对新镜像的启动号和日志字段。

### Evidence {#diagnostics-evidence}

- `source`: [保留持久日志和诊断源码。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/package/BootLog.c)

## cellular {#cellular}

`planned`

### Hardware and dependencies {#cellular-inputs}

- Socrates Snapdragon X70 / SM8550，iOS 27.0.1（24A446）。

### Configuration {#cellular-configuration}

- 保留原厂 MPSS、modem DTB、IPA、GSI 和 DSM 内存区域。尚未启用蜂窝驱动。

### Procedure {#cellular-procedure}

- 核对内存交接，接入 QcomSdx70Baseband，并分阶段验证 QMI、SIM、数据和通话。

### Development findings {#cellular-findings}

- 预检核对基带相关的五个 no-map 节点，蜂窝实验代码保留在设备仓库。
- 已接入可选的只读固件清点，支持编号头文件或 .mdt 元数据，检查加载段边界和重叠，并记录已有的 MPSS SMEM 状态。目标 MPSS、modem DTB、IPA 和 DSM 范围均已由 GPU 内存池排除。 16K 实际启动 DTB 含五个保留区。补丁在 UEFI 板级内存表显式保留 DSM。DarwinBoot 从最终 EFI 内存图发布保留区，XNU 校验并记录，待实机核对。Socrates MPSS GLINK/QRTR 通过双端主机测试并链接入 16K 内核。启动状态机通过固件布局、SMP2P ready、PAS 顺序和故障清理测试，已接入固件、PAS、SMEM 和 IPCC 内核回调。已接入 RPMh 投票计划和 AOP load-state。DSM 转交与回收接入标准 SCM，主机测试覆盖请求格式。接入 IPA 核心时钟 RPMh IP0 投票与停机清理，已通过主机测试及 arm64e 16 KiB 目标文件编译。RMTFS 共享区按原厂 2.5 MiB 尺寸动态分配，已接入 SCM 共享和停机回收。主机测试和 16 KiB 目标文件编译通过。RMTFS QMI 14 接入 QRTR，在启动时从四个原厂 NV 分区建立内存副本，基带写入仅修改副本。模拟报文测试通过。接入可选 IPA PAS 15 固件加载和 GSI 启用位读取，区分 IPA SMP2P 时钟查询与 setup-ready，补充持久化诊断。接入四个 GSI 通道的 DMA 内存布局和独立 4 KiB 页表准备。主机测试逐页验证，已读取 GSI 通道和事件环占用状态并生成 v5 配置计划，主机测试覆盖资源冲突。CPU 与 IPA 的 SH0、MC0、ACV 由同一 TCS 提交并等待确认，调频回归测试验证带宽下限和撤销。接入 SN3、SN0、SH1、CN0 的 active-only 互连投票，主机测试覆盖 VCD 分组提交和空闲保留值。接入 IPA 双 stream 的 SMMU 上下文安装、故障中断与确认后回收。96 个 SPI 已与原厂 DTS 核对。接入四组 GSI 通道与事件环分配、配置回读和失败清理。主机模拟通过，接入四个 AP IPA 端点的配置回读和逆序恢复，主机模拟和 16 KiB 目标文件编译通过。接入 IPA QSB、Qtime 和资源组，支持现有配置只读校验以及写入失败后的逆序恢复。IPA 本地表的两批初始化命令已接入 DMA 准备和边界验证，已接入 AP 命令通道启动、两批本地表命令提交、完成回执校验与通道清理。主机模拟和 16 KiB 目标文件编译通过。接入 LAN/WAN RX 启动、完成事件验证、缓冲回收与计数，模拟验证两条环回绕。接入 WAN TX 通道、QMAPv5 发送描述符与 WAN 收包解析，主机测试验证队列回绕、背压和截断输入，16 KiB 目标文件编译通过。尚未实机验证 IPA 命令或收发。公开版 X70 协议测试通过。

### Completion criteria {#cellular-completion}

- 完成 SIM 与网络注册、移动数据、IMS、普通电话拨接和双向通话音频。

### Current limits {#cellular-limits}

- 未在实机启动 Socrates MPSS。RMTFS 需要实机核对 GPT 标签和请求。IPA/GSI 数据面和 iOS 通话集成仍未完成。

### Next action {#cellular-next_action}

- 核对 UEFI 与 XNU 内存交接和 RMTFS 配合，补齐 IPA/GSI 数据面及 iOS 蜂窝服务。

### Evidence {#cellular-evidence}

- `source`: [记录同板基带保留区和移动数据、通话的独立验收路径。](https://github.com/huoxk/UniXNU-socrates/blob/9934a0b223217aa5d6ffbbe5d724b49dc84d4953/development/baseband/README.md)

</div>
