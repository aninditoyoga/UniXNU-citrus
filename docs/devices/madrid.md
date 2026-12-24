# Xiaomi 18 Pro Max, offline hardware survey

[Logic-Studio/UniXNU-madrid](https://github.com/Logic-Studio/UniXNU-madrid)

<div v-pre>

iOS 27.0.1 适配。Madrid Art v2 真机只读核对内存、Android 引导交接与双屏。未验证替代固件启动。

Source record: [porting.toml](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/porting.toml), `ada495aacc6ad0eefb30c6a4c6e813e720b105a0`.

This page is generated from the device record.

| Area | Status |
| --- | --- |
| [Configuration](#configuration) | `host-verified` |
| [Firmware and boot](#firmware) | `host-verified` |
| [CPU and interrupts](#cpu) | `host-verified` |
| [Memory and DMA](#memory) | `planned` |
| [Storage and root](#storage) | `planned` |
| [Display](#display) | `planned` |
| [Input](#input) | `planned` |
| [GPU](#gpu) | `planned` |
| [Network](#network) | `planned` |
| [Audio](#audio) | `planned` |
| [Power](#power) | `planned` |
| [Image assembly](#packaging) | `planned` |
| [Diagnostics](#diagnostics) | `host-verified` |

## Configuration {#configuration}

`host-verified`

Components: `ArmDTPlatform`, `ArmCpu`, `DarwinBoot`, `XnuPrelink`.

### Hardware and dependencies {#configuration-inputs}

- SM8975 5176230，UniXNU deffe51，iOS 27.0.1 24A446 的 iPhone17,1 身份

### Configuration {#configuration-configuration}

- Format 2，madrid\_ios27\_defconfig 与 madrid\_ios27\_4k\_defconfig，主机构建使用上游 v4 内嵌载荷格式

### Procedure {#configuration-procedure}

- 在隔离的临时上游副本中解析本仓库的手机 profile，编译五个板级变体

### Development findings {#configuration-findings}

- 24A446 双配置使用无未解析导入的原生内核。XnuPrelink 将链式指针转换成集合格式。4 KiB 常量段放入末尾未占满的 L2 区间。
- 使用主框架 defconfig、fetch、status、tree 和 build package 单独生成 ESP 的 EFI 输入。
- v0.5.6 恢复 24A446 手机 profile、Darwin 26 兼容补丁和双页大小的 XNU 12377.121.6 原生构建。
- XNU 12377 的 mdSize 按 4 KiB 页计数，先转 64 位再计算字节范围和扇区数。保留原 mdevadd ABI 与认证路径。
- v0.5.4 新增 17 项 APFS 与 AppleFSCompression 验证集合，核对两个读写锁 gate 包装函数使用第二个参数，核对簇 I/O、vnode、释放函数、uiomove 和看门狗调试回调。UniXNU 6a8a363 两种页大小各解析 93 个补丁，五组 DTB 和模拟 ADT 验证通过。v0.5.3 记录 APFS 依赖缺口，验证虚拟 GIC、定时器和 BSD 根设备查询。对照 23F77 与 23F84 的导入槽、代码及虚方法，单独生成 AMFI 集合。按依赖单独统计 AMFI 未解析引用，保留开源 RELEASE 参考构建供复核。主集合纳入 AppleImage4 与 IOCryptoAcceleratorFamily。检查 23F77 的 kprintf、元类间接指针及 redirect 虚函数表。切换到 23F77 和 XNU 12377.121.6，移除 27 专用补丁。历史 v0.5.2 主集合加入 CoreTrust，五个条目零缺失零桩。在扩展诊断中核验 AMFI 入口及重定位元数据，限定八个经核对的导入只允许重复的加载存储偏移差异。构建机根据公开上游 fixture 与两份按摘要核验的输入临时生成 D93AP 映射，归档只包含汇总。按 DarwinBoot 的 32 MiB 放置规则验证首核页表。为 KC 启用 chained fixups 和分段重定位。集成 iPhone17,1 XnuPrelink 和双页大小 fileset 检查。ArmCpu 的六个弱变量（ArmCpu 13a27d4 新增外接显示活动状态）及无 GPU 配置的活动查询在本地绑定，原生模式使用源码初始化。使用上游 corecrypto 与 libpthread 归档配方。增加 iPhone 24A446 原生内核双页大小构建，独立于预链接。CI 跟踪上游 main。基线五份 DTB 通过，16K 和 4K 两组配置均核对 99 个补丁的顺序和摘要。模拟 ADT 为 D93AP，只有首核、GIC 和 timer

### Completion criteria {#configuration-completion}

- 配置、静态树和模拟 ADT 的身份与资源检查通过

### Current limits {#configuration-limits}

- 最小集合预链接通过。未验证常驻内存布局、固件或 arm64e 运行时 ABI

### Next action {#configuration-next_action}

- 复核 5 个报告未绑定调用的入口。独立核实固件内存图与 CPU 特性

### Evidence {#configuration-evidence}

- `host`: [UniXNU 0c125dc 直接从设备 os-profiles 解析 24A446，101 项补丁。生成 unixnu.lock 和 UniXNU.efi，并构建 DarwinBoot 28bf7ae。](https://github.com/Logic-Studio/UniXNU-madrid/actions/runs/51604925346)
  Command: <code>./unixnu defconfig madrid_ios27_defconfig -D ../madrid &amp;&amp; ./unixnu fetch &amp;&amp; ./unixnu status --json &amp;&amp; ./unixnu tree &amp;&amp; ./unixnu build package</code>. Revision: `e029e2f39181ce3712e1bcaf818828234e8d9a53`.
- `host`: [UniXNU 0c125dc 的前两组通过。无配置时有 Tools 在内共四项，原脚本仍期待三项，退出码 1。](https://github.com/Logic-Studio/UniXNU-madrid/actions/runs/51599834477)
  Command: <code>JOBS=8 bash package/Scripts/smoke.sh</code>. Revision: `3c120578d4fa54e5b17644c72f228252bb7a5f0b`.
- `host`: [Actions 50506372654 两组 arm64e 最终链接均成功，boot\_args 布局与 Mach-O 入口检查通过](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/docs/kernel.md)
  Command: <code>bash UniXNU-madrid/tools/kernel.sh unixnu-upstream UniXNU-sm8975-common madrid_ios26_defconfig</code>. Revision: `f9a4136c990283480627a811958165ac9cca70b4`.
- `host`: [在隔离副本中用 UniXNU 0f59c67 和 Madrid 本地 iOS profile 解析到 93 条补丁路径。早期试验未应用补丁。](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/docs/roadmap.md)
  Command: <code>python3 -c "import sys,tempfile,pathlib; sys.path.insert(0,'tools'); import check_board as b; b.UPSTREAM='0f59c6709de4cab67de1e0dc5e69942ebda2d3d5'; t=tempfile.TemporaryDirectory(); p=pathlib.Path; b.resolve(p(t.name),p('../out/upstream-0f59c67').resolve(),p('../UniXNU-sm8975-common').resolve())" </code>. Revision: `8819a879cafe04186fc8dd342baa2bff69c878ff`.
- `host`: [双配置、93 条有序补丁摘要、DTB 和临时 ADT 验证通过，缺少 RAM 的真实树拒绝 ADT 生成](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/tools/check_board.py)
  Command: <code>python3 tools/check_board.py --soc ../UniXNU-sm8975-common --upstream ../unixnu-upstream</code>. Revision: `ccf33ec3aef8858c63e894fc33b666eb5ab76661`.

## Firmware and boot {#firmware}

`host-verified`

Components: `DarwinBoot`.

### Hardware and dependencies {#firmware-inputs}

- uefi、uefi\_dtb、xbl\_config、cpucp\_dtb

### Configuration {#firmware-configuration}

- 原厂 ELF 仅作离线输入
- QEMU 使用原版 DarwinBoot、合成 Mach-O 和独立虚拟内存图

### Procedure {#firmware-procedure}

- 用 trees.py 解码内嵌 FDT
- 比对两次只读采集与原厂清单

### Development findings {#firmware-findings}

- QEMU 中两种载荷均经 DarwinBoot 到达 EL1 合成入口
- Android 交接的 initrd 由运行树与 iomem 共同确认，FDT 物理地址和 EFI 内存图仍未知

### Completion criteria {#firmware-completion}

- 能解释固件选择及 RAM 交接

### Current limits {#firmware-limits}

- 原厂 UEFI 存在不代表可临时启动

### Next action {#firmware-next_action}

- 确认原厂交接寄存器、内存图与正常启动保障

### Evidence {#firmware-evidence}

- `host`: [QEMU virt 经 /chosen 和 v4 BootShim 交接均通过，PC 0x42000000，x0 0x42004000。未执行 XNU。](https://github.com/Logic-Studio/uefi-madrid/actions/runs/50478755361)
  Command: <code>cd ../uefi-madrid &amp;&amp; python3 tools/handoff.py</code>. Revision: `1e87c05ca55da0feea87c8dc1f50339b04d07193`.
- `source`: [两版各 23 份辅助 FDT，按索引哈希匹配](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/firmware.json)
- `device`: [Android 交接的 initrd 由运行树与 iomem 共同确认，FDT 物理地址和 EFI 内存图仍未知](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/runtime.json)
  Command: <code>python3 -B tools/runtime.py --collect</code>. Revision: `3234670ad8a35edcff2d84c5388984cddc35f989`.

## CPU and interrupts {#cpu}

`host-verified`

Components: `ArmCpu`, `ArmDTPlatform`.

### Hardware and dependencies {#cpu-inputs}

- ARMv8 CPU、GICv3、PSCI

### Configuration {#cpu-configuration}

- 原厂 CPU reg 0 到 0x700

### Procedure {#cpu-procedure}

- 比对八份合并树的 CPU、中断与 timer
- 比对两次只读采集与原厂清单

### Development findings {#cpu-findings}

- QEMU virt 双配置验证平台初始化返回、62.5 MHz 时间基准、PPI 27、定时器处理与中断返回。独立自发中断测试两个逻辑槽位均观察到 SGI。
- Android 8 核在线，MIDR 分为 3、3、2 三组，4 KiB 页，运行树 timer 19.2 MHz

### Completion criteria {#cpu-completion}

- 实际核心拓扑和计时与描述相符

### Current limits {#cpu-limits}

- 未验证虚拟双核持续调度和真机运行时亲和性。19.2 MHz 来自 Android 设备树。

### Next action {#cpu-next_action}

- 核实 MPIDR 与 CNTFRQ，追踪虚拟辅核持续调度

### Evidence {#cpu-evidence}

- `host`: [QEMU virt 两种页大小下的 GICv3、PPI 27、三个递增的 mach\_absolute\_time 样本、ArmCpu 回到上层处理函数和独立 SGI 测试通过。](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/platform-init.json)
  Command: <code>python3 tools/platform_init.py --upstream ../UniXNU --kernel kernel.macho --trust StaticTrustCache --unixnu-efi UniXNU.efi --darwinboot DarwinBoot.efi --page 4096 --out run4</code>. Revision: `deffe51c6859491d8cc51e464691863a6ff01153`.
- `source`: [8 个节点且 timer 为 19.2 MHz，GIC 中断为三个单元](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/hardware.json)
- `device`: [8 核在线，MIDR 分为 3、3、2 三组，4 KiB 页，运行树 timer 19.2 MHz](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/runtime.json)
  Command: <code>python3 -B tools/runtime.py --collect</code>. Revision: `3234670ad8a35edcff2d84c5388984cddc35f989`.

## Memory and DMA {#memory}

`planned`

### Hardware and dependencies {#memory-inputs}

- memory 与 reserved-memory

### Configuration {#memory-configuration}

- 左闭右开，usable\_ram 未赋值

### Procedure {#memory-procedure}

- 对 64 个静态区排序查重叠
- 比对两次只读采集与原厂清单

### Development findings {#memory-findings}

- 运行树主内存 22 对记录对应 20 段 System RAM，14 个 CMA 池共 530 MiB，单靠保留段覆盖无法确定显示池地址

### Completion criteria {#memory-completion}

- 运行时内存边界完整且保留集合已确认

### Current limits {#memory-limits}

- 未取得带名称的物理基址，推算结果不用于内存分配

### Next action {#memory-next_action}

- 核对带名称的动态保留区基址和固件占用

### Evidence {#memory-evidence}

- `source`: [静态区没有重叠，另有 12 个动态区及 1 个其他节点](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/memory-map.json)
- `device`: [运行树主内存 22 对记录对应 20 段 System RAM，14 个 CMA 池共 530 MiB](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/runtime.json)
  Command: <code>python3 -B tools/runtime.py --collect</code>. Revision: `6181540eca6c462b00406f0cec5f4288514527e0`.

## Storage and root {#storage}

`planned`

### Hardware and dependencies {#storage-inputs}

- UFS 与应用 SMMU

### Configuration {#storage-configuration}

- 只记录 std、mcq、ice

### Procedure {#storage-procedure}

- 解析 iommus 引用

### Development findings {#storage-findings}

- apps SMMU 在 0x2e00000，SID 为 0x60

### Completion criteria {#storage-completion}

- RAM 根卷隔离与无持久化写入经核实

### Current limits {#storage-limits}

- 未启用任何存储驱动

### Next action {#storage-next_action}

- 核对 UFS 中断格式和 RAM 根卷容量条件

### Evidence {#storage-evidence}

- `source`: [apps SMMU 在 0x2e00000，SID 为 0x60](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/hardware.json)

## Display {#display}

`planned`

### Hardware and dependencies {#display-inputs}

- HFI DSI 与面板时序

### Configuration {#display-configuration}

- 区分面板时序、Android 合成缓冲和启动扫描缓冲

### Procedure {#display-procedure}

- 读取六个 Madrid 面板节点
- 比对两次只读采集与原厂清单

### Development findings {#display-findings}

- 主背屏面板名已确认。Android AB24 合成缓冲的行跨度分别为 1216 和 640 像素。显示堆关联 200 MiB 动态池，SDE 地址不能直接用于扫描

### Completion criteria {#display-completion}

- 取得实际主屏型号、格式与 stride

### Current limits {#display-limits}

- 六组电源组合已观察，Android 图形参数不能证明固件显示交接

### Next action {#display-next_action}

- 确认启动扫描缓冲地址、格式与行跨度

### Evidence {#display-evidence}

- `source`: [正屏 1208×2624，背屏 596×976](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/hardware.json)
- `device`: [主背屏面板名已确认。Android AB24 合成缓冲的行跨度分别为 1216 和 640 像素](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/runtime.json)
  Command: <code>python3 -B tools/runtime.py --collect</code>. Revision: `6181540eca6c462b00406f0cec5f4288514527e0`.

## Input {#input}

`planned`

### Hardware and dependencies {#input-inputs}

- 两路 GENI SPI 与 TLMM

### Configuration {#input-configuration}

- 主屏 Input\_0 竖屏坐标按 100 单位每像素换算

### Procedure {#input-procedure}

- 解析 GPIO 引用并比对输入范围，逐点匹配主屏五个目标

### Development findings {#input-findings}

- 主屏五点方向一致，横轴向右、纵轴向下。GT9926 与 GT9615 各有独立 SPI 控制器

### Completion criteria {#input-completion}

- 正背屏控制器和实际输入映射得到确认

### Current limits {#input-limits}

- 未验证触控固件与背屏触控方向

### Next action {#input-next_action}

- 核对控制器身份与固件版本

### Evidence {#input-evidence}

- `source`: [GT9926 与 GT9615 各有独立 SPI 控制器](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/hardware.json)
- `source`: [主屏五点与六组显示电源状态已记录，背屏触控跳过](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/docs/runtime.md)

## GPU {#gpu}

`planned`

### Hardware and dependencies {#gpu-inputs}

- KGSL 与 GPU SMMU

### Configuration {#gpu-configuration}

- 每个基础树独立记录 chipid

### Procedure {#gpu-procedure}

- 对照四组 msm-id 和 GPU compatible
- 比对两次只读采集与原厂清单

### Development findings {#gpu-findings}

- GPU 0x44051401 与 soc\_id 707、2.0、dtb\_idx 0 共同确认 Art v2

### Completion criteria {#gpu-completion}

- 明确当前硬件修订和固件接口

### Current limits {#gpu-limits}

- 没有 GPU 驱动

### Next action {#gpu-next_action}

- 核实 GPU 固件和实际 IOMMU 交接条件

### Evidence {#gpu-evidence}

- `host`: [QEMU virt 经 /chosen 和 v4 BootShim 交接均通过，PC 0x42000000，x0 0x42004000。未执行 XNU。](https://github.com/Logic-Studio/uefi-madrid/actions/runs/50478755361)
  Command: <code>cd ../uefi-madrid &amp;&amp; python3 tools/handoff.py</code>. Revision: `1e87c05ca55da0feea87c8dc1f50339b04d07193`.
- `source`: [两个修订 ID 为 0x44051400 和 0x44051401](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/firmware.json)
- `device`: [GPU 0x44051401 与 soc\_id 707、2.0、dtb\_idx 0 共同确认 Art v2](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/runtime.json)
  Command: <code>python3 -B tools/runtime.py --collect</code>. Revision: `3234670ad8a35edcff2d84c5388984cddc35f989`.

## Network {#network}

`planned`

### Hardware and dependencies {#network-inputs}

- PCIe、CNSS、蓝牙

### Configuration {#network-configuration}

- 保留控制器状态

### Procedure {#network-procedure}

- 比对 cnss-fig 和 bt\_fig

### Development findings {#network-findings}

- 发现 wcn8850-bt 兼容串

### Completion criteria {#network-completion}

- 总线枚举与固件版本可追溯

### Current limits {#network-limits}

- 无线型号未实测

### Next action {#network-next_action}

- 核对 PCIe 设备身份

### Evidence {#network-evidence}

- `source`: [发现 wcn8850-bt 兼容串](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/hardware.json)

## Audio {#audio}

`planned`

### Hardware and dependencies {#audio-inputs}

- LPASS CDC 与 TFA98xx

### Configuration {#audio-configuration}

- 按总线位置记录

### Procedure {#audio-procedure}

- 对照 I²C 子节点

### Development findings {#audio-findings}

- 三个功放地址为 0x34、0x35、0x36

### Completion criteria {#audio-completion}

- 确认音频拓扑与实际 codec

### Current limits {#audio-limits}

- 未实现音频

### Next action {#audio-next_action}

- 核对 codec 选择与 DSP 依赖

### Evidence {#audio-evidence}

- `source`: [三个功放地址为 0x34、0x35、0x36](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/hardware.json)

## Power {#power}

`planned`

### Hardware and dependencies {#power-inputs}

- PMK8850 与 BQ27Z561

### Configuration {#power-configuration}

- 区分主从 I²C 控制器

### Procedure {#power-procedure}

- 读取电量计子节点

### Development findings {#power-findings}

- 两路地址同为 0x55，父总线不同

### Completion criteria {#power-completion}

- 供电和热保护条件经过验证

### Current limits {#power-limits}

- 未配置电源管理

### Next action {#power-next_action}

- 整理温度监控和被动保护要求

### Evidence {#power-evidence}

- `source`: [两路地址同为 0x55，父总线不同](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/hardware.json)

## Image assembly {#packaging}

`planned`

### Hardware and dependencies {#packaging-inputs}

- 两份固定 OTA 前缀

### Configuration {#packaging-configuration}

- 仅允许离线还原 11 个分区

### Procedure {#packaging-procedure}

- 校验操作及最终分区摘要并解码镜像头

### Development findings {#packaging-findings}

- boot 内核体相同，vendor\_boot DTB 偏移有差异

### Completion criteria {#packaging-completion}

- 两版输入可重复核验

### Current limits {#packaging-limits}

- 没有生成启动包

### Next action {#packaging-next_action}

- 保持禁用打包，等待安全性与平台评估

### Evidence {#packaging-evidence}

- `source`: [boot 内核体相同，vendor\_boot DTB 偏移有差异](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/docs/hardware.md)

## Diagnostics {#diagnostics}

`host-verified`

### Hardware and dependencies {#diagnostics-inputs}

- Python 3.12 与 JSON 摘要

### Configuration {#diagnostics-configuration}

- 默认离线回归，显式启用真机只读采集

### Procedure {#diagnostics-procedure}

- python3 tools/test\_hardware.py -v

### Development findings {#diagnostics-findings}

- 24A446 正式 ESP 提供原生预链接集合，第一次同步异常与重定位对照、XNU 消息缓冲区和真实定时器中断已核对。
- QEMU 从只读 ESP 经 UniXNU 菜单和 DarwinBoot 加载 24A446 严格预链接集合。16K 与 4K 均在物理入口、\_arm\_init 和 \_PE\_init\_platform 停止，并核对内存指令和寄存器。
- 仅 QEMU 主卷使用 256 MiB 压缩池和 64 MiB 内存压力临界值。两种页大小在旧内核上均到达 APFS，主卷 9439281152 字节被截断成 849346560 字节。
- 只读 virtio-blk 装入已核对的 23F77 镜像。SystemOS 对照卷为 5244977152 字节，旧内核只报告 950009856 字节。
- D93AP 通过 AppleImage4 的 sysctl\_oid 和重定位后的 XNU 调用点区分 IOAESAccelerator 服务等待、同一把锁与 gate 的等待、系统调用处理函数返回。两种页大小下服务等待均早于首个 EL0 SVC，第 48 次 SVC 进入 ignition\_blob。
- 23F77 RestoreRamDisk 在 QEMU 双配置中以相同栈指针返回挂载结果 0，进入动态加载器路径并各观察到 48 次 EL0 SVC。检查 vfs\_fsadd 返回地址属于 APFS 可执行段，以及 mdevstrategy 入口。4 MiB 空白模拟盘在两种页大小下均以 4 KiB 单位传给 mdevadd，核对设备号、长度和地址，进入 vfs\_mountroot 与 mdevopen。没有挂载文件系统。QEMU virt 使用虚拟 GICv3、定时器和实际 CTRR 状态，省略未提供的 RAMDisk。双配置观察到 BSD 根设备查询和时钟中断。追踪 AMFI 包装入口、信任缓存加载与 OSKextRemoveKextBootstrap。增加 23F77 内核日志函数单一存储偏移回归。23F77 只跟踪 AppleImage4，原厂不含独立 Image4 v2 扩展。此前 30 项回归。核对主集合与扩展集合的注册导入槽、原生符号和重定位目标。QEMU 通过 PC 和 X0 确认两组都进入 CoreTrust 注册入口，随后报告 Image4 接口不可用。测试覆盖导入偏移与 AMFI 调用目标检查。QEMU virt 中两组内核进入 trust\_cache\_runtime\_init 后 panic。模拟 ADT 补充 AAPL,phandle。检查 D93AP 摘要、chained fixups 和 XnuPrelink 组件，归档上游 OS 补丁依赖，检查 DarwinBoot 组件和 v4 封装配置，记录上游提交，基线强校验补丁顺序和摘要，新提交报告差异，另有五组板级 DTB 和模拟 ADT 检查

### Completion criteria {#diagnostics-completion}

- 回归测试稳定通过且不需要原厂数据

### Current limits {#diagnostics-limits}

- 没有跨重启或自定义固件启动验证

### Next action {#diagnostics-next_action}

- 沿用 ESP 检查虚拟块设备、根卷窗口、持续调度与中断。

### Evidence {#diagnostics-evidence}

- `host`: [两组各五次独立启动。PE 两次返回、控制台、XNU 参数副本、PPI 27 与计数器递增均核对。五处诊断入口未命中。未验证持久 SMP、完整根卷或硬件启动。](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/platform-init.json)
  Command: <code>python3 tools/platform_init.py --upstream ../UniXNU --kernel kernel.macho --trust StaticTrustCache --unixnu-efi UniXNU.efi --darwinboot DarwinBoot.efi --page 16384 --out run16</code>. Revision: `deffe51c6859491d8cc51e464691863a6ff01153`.
- `host`: [本次构建的 EFI 和此前 24A446 的严格预链接集合在双页配置均经过物理入口与 \_arm\_init，到达 \_PE\_init\_platform。未验证根卷、用户态或手机启动。](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/evidence/official-boot.json)
  Command: <code>python3 tools/official_boot.py --upstream ../UniXNU --kernel kernel.macho --trust StaticTrustCache --unixnu-efi UniXNU.efi --darwinboot DarwinBoot.efi --page 16384 --out run16</code>. Revision: `e029e2f39181ce3712e1bcaf818828234e8d9a53`.
- `host`: [UniXNU 0c125dc 公共六组兼容复核完成。DarwinBoot 28bf7ae 保留原版失败，独立测试样本通过 33 个请求和 8 组 GOP 拒绝检查及退出固件后的合成接收器检查。未启动真实 XNU。](https://github.com/Logic-Studio/UniXNU-madrid/actions/runs/51601791773)
  Command: <code>JOBS=8 bash ../madrid/tools/reference-qemu.sh</code>. Revision: `c8633085fb7e8555ab0dad331de47afdc6c5ac3d`.
- `host`: [四项回退菜单单独复核通过，块切片、14 个 kext 样本与两种布局通过。原版 DarwinBoot 28bf7ae 合成测试输出两处 FAIL，详见 docs/qemu.md。](https://github.com/Logic-Studio/UniXNU-madrid/actions/runs/51600546664)
  Command: <code>JOBS=8 bash ../madrid/tools/reference-qemu.sh</code>. Revision: `223aff0326d869cfa0c2afab52950bd031968482`.
- `host`: [21 项离线测试通过，另有五组板级 DTB 和模拟 ADT 检查](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/tools/test_hardware.py)
  Command: <code>python3 tools/test_hardware.py -v</code>. Revision: `6181540eca6c462b00406f0cec5f4288514527e0`.
- `host`: [25 项回归通过。另在 QEMU virt 复测两份最小集合，进入内核启动线程后在信任缓存初始化时 panic](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/docs/collection.md)
  Command: <code>python3 tools/test_hardware.py -v</code>. Revision: `271650a256ba40daa01e7e67990965a64790619e`.
- `host`: [本地 16 KiB 与 4 KiB 模拟均进入 CoreTrust 注册函数，随后 panic。两组 X0 指向同一 Image4 接口缺失提示。未验证真机引导。](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/docs/collection.md)
  Command: <code>python3 tools/qemu_entry.py --work WORK --upstream UPSTREAM --soc SOC</code>. Revision: `0640fb04e4c76d432495d6bf361a55bf646d3044`.
- `host`: [UniXNU f6d2ecb。23F77 两组主集合 7 个条目、零缺失零桩。QEMU 均到达 Image4 注册入口，随后 AMFI 接口不可用。](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/docs/ios26.md)
  Command: <code>GitHub Actions 50595921580</code>. Revision: `90372655bea0cab00673a9a28fb34633a50bc208`.
- `host`: [复用 23F77 双配置原生构建，XnuPrelink 0ac4483。恢复盘挂载返回 0，EL0 SVC 各 48 次，另观察到 AppleImage4 等待。空白盘返回 19，AppOS 因缺少根快照中止。](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/docs/ios26.md)
  Command: <code>python3 tools/qemu_entry.py --restore-md0 --seconds 20 --work WORK --upstream UPSTREAM --soc SOC</code>. Revision: `74afefdeed542959a14f0b10ea83ec467e5f8d53`.
- `host`: [23F77 双配置各观察到 48 次 EL0 SVC。IOAESAccelerator 服务等待和 ignition\_blob 的 gate 等待均未观察到返回。另独立跟踪 OSMetaClass 构造，两组 IOCryptoAccelerator 为 136 字节，IOAESAccelerator 为 288 字节，确认父类关系。未验证服务发布。](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/docs/ios26.md)
  Command: <code>python3 tools/qemu_entry.py --disk-component RESTORE --seconds 20 --work WORK --upstream UPSTREAM --soc SOC</code>. Revision: `1824230a2e9632929f519e0860c31c6f5b914520`.
- `host`: [新原生内核与前一轮 RELEASE 参考文件配对，调整模拟内存参数。两种页大小下完整 23F77 主卷各识别 18436096 个扇区，挂载返回 0，出现 Darwin Ignition，各 48 次 EL0 SVC。命名根快照、Image4 等待、SystemOS 和桌面仍未通过。](https://github.com/Logic-Studio/UniXNU-madrid/blob/ada495aacc6ad0eefb30c6a4c6e813e720b105a0/docs/ios26.md)
  Command: <code>python3 tools/qemu_entry.py --system-disk OS --clang clang --seconds 60 --work WORK --upstream UPSTREAM --soc SOC</code>. Revision: `5165bd7c173ac68b1587705db0c691fee9b3a775`.

</div>
