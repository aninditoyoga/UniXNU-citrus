# Xiaomi 18 Pro Max, offline hardware survey

[Logic-Studio/UniXNU-madrid](https://github.com/Logic-Studio/UniXNU-madrid)

<div v-pre>

主机与 QEMU 已到 Stage 5。Mu 虚拟平台通过双屏菜单和最小交接，独立 EDK II 通过正式 ESP 启动原生 XNU 诊断集合。真机与根卷待验。

源记录: [porting.toml](https://github.com/Logic-Studio/UniXNU-madrid/blob/19fe6420de3899e9a85c7d4ebe00570f96d37207/porting.toml), `19fe6420de3899e9a85c7d4ebe00570f96d37207`.

本页按设备记录自动生成。

| 部分 | 状态 |
| --- | --- |
| [配置](#configuration) | `host-verified` |
| [固件与启动](#firmware) | `host-verified` |
| [CPU 与中断](#cpu) | `host-verified` |
| [内存与 DMA](#memory) | `planned` |
| [存储与根卷](#storage) | `planned` |
| [显示](#display) | `planned` |
| [输入](#input) | `planned` |
| [GPU](#gpu) | `planned` |
| [网络](#network) | `planned` |
| [音频](#audio) | `planned` |
| [电源](#power) | `planned` |
| [镜像组装](#packaging) | `host-verified` |
| [诊断](#diagnostics) | `host-verified` |

## 配置 {#configuration}

`host-verified`

组件: `ArmDTPlatform`, `ArmCpu`, `DarwinBoot`, `XnuPrelink`.

### 硬件与依赖 {#configuration-inputs}

- UniXNU main 4a9aab7，SM8975 公共树 5176230，iPhone17,1 24A446

### 配置 {#configuration-configuration}

- Format 2，madrid\_defconfig 为 16 KiB，madrid\_4k\_defconfig 为对照。madrid\_virt\_defconfig 单独使用上游 16 KiB 独立 arm64e 链接方式

### 操作步骤 {#configuration-procedure}

- 在临时导出的上游提交中解析三份配置，编译 DTB 并检查 ADT

### 开发经验 {#configuration-findings}

- 原生静态链接报告七个 ArmCpu 可选导入缺少提供方。设备级补丁为当前无硬件后端的配置提供六个弱变量与一个本地 GPU 活跃查询。弱函数残留一个 chained import，XnuPrelink 拒绝，故为无 GPU 的构建提供本地函数。独立 QEMU 对照内核使用 16 KiB 和 \_\_thread\_starts，默认配置保留集合链接。两种页大小都先引入 boot-progress 依赖的条件块，保持 sheng PMGR 关闭。独立内核的 msgbuf 只见版本，随后报缺失 Image4 接口。增加仅由 QEMU 开启的开发版启动参数输出，并使用带原厂提供方的预链接路径。macos-26 排队期间增加 macos-15 执行器选项，Xcode 26.3 的 Clang 17 不识别上游驱动的 -Wno-unnecessary-virtual-specifier，先实测，不支持才移除这一项并保持 -Werror。虚拟设备运行另存日志与板级计数。为 Intel 主机增加 arm64e 编译探针与产物 CPU 子类型检查。macOS 内核仅安装上游所需的 Xcode 辅助工具，LLVM 与 LLD 由 Linux 菜单任务提供

### 完成条件 {#configuration-completion}

- 配置、板型和内存负例均通过

### 当前范围 {#configuration-limits}

- 可选符号只承担静态链接，不提供真机待机、面板或 GPU 功能

### 下一步 {#configuration-next_action}

- 真实后端接入前复核七个可选符号的提供者

### 证据 {#configuration-evidence}

- `host`: [三份配置和五个 DTB 通过，缺失 DRAM 被拒绝，模拟 ADT 10800 字节](https://github.com/Logic-Studio/UniXNU-madrid/blob/19fe6420de3899e9a85c7d4ebe00570f96d37207/tools/check_board.py)
  Command: <code>python3 tools/check_board.py --upstream ../UniXNU --soc ../UniXNU-sm8975-common</code>. Revision: `4a9aab78c1f42c1819ad8e994da7743e4ad1e14a`.

## 固件与启动 {#firmware}

`host-verified`

组件: `DarwinBoot`.

### 硬件与依赖 {#firmware-inputs}

- Madrid OS4.0.36.0.XEOCNXM 只读记录，Mu-Silicium 0842714，UniXNU 4a9aab7

### 配置 {#firmware-configuration}

- 2 MiB 虚拟 FD，8 个 Cortex-A710，GICv3，2 GiB，双 RAM GOP

### 操作步骤 {#firmware-procedure}

- 复核卷内驱动、两条只读 RAM 卷路径、菜单键盘与双缓冲读回，在 EL1 检查接收器

### 开发经验 {#firmware-findings}

- 主屏 1208×2624 行宽 1216，背屏 596×976 行宽 640。两次 EBS 后接收器 PC 0x42000000

### 完成条件 {#firmware-completion}

- 虚拟固件与菜单通过。真实 XNU 使用独立的上游 EDK II ESP 测试

### 当前范围 {#firmware-limits}

- 固件仅启动核执行。未验证物理引导入口、非易失变量或硬件面板

### 下一步 {#firmware-next_action}

- 取得 Madrid 可分配内存和启动参数的独立证据

### 证据 {#firmware-evidence}

- `host`: [Mu 平台构建、QEMU 正负例、两次交互菜单和两次最小载荷交接通过](https://github.com/Logic-Studio/uefi-madrid/actions/runs/51754089580)
  Command: <code>bash board/tools/build.sh mu madrid soc unixnu</code>. Revision: `093bd1cde46ffd280e6867afc0d21c8f824d6733`.

## CPU 与中断 {#cpu}

`host-verified`

组件: `ArmCpu`, `ArmDTPlatform`.

### 硬件与依赖 {#cpu-inputs}

- SM8975 八核与 19.2 MHz 静态描述，QEMU virt 八核与 62.5 MHz 虚拟时基

### 配置 {#cpu-configuration}

- TCG、8 个 Cortex-A710、GICv3、PSCI HVC、16 KiB 页、512 MiB 内核窗口

### 操作步骤 {#cpu-procedure}

- 同一只读 ESP 独立冷启动四次。检查 arm\_init、平台专家和控制台，读取 PPI 27 与每核 SGI，再确认时钟中断后的实际线程调度

### 开发经验 {#cpu-findings}

- 原生对照缺少 Image4。加载原厂提供方后，虚拟树缺少 CTRR 说明引起开发版断言。按 QEMU 特性补齐说明后，观察到三项注册、八核在线和连续时钟中断

### 完成条件 {#cpu-completion}

- 入口、日志、平台匹配和调度均有观测证据

### 当前范围 {#cpu-limits}

- 只验收 QEMU，未验证 Madrid 的物理 GIC、19.2 MHz、中断亲和性或真实功耗。自发 SGI 不证明跨核 IPI。三次延长观测在 AMFI 等待 PMGR 后 panic

### 下一步 {#cpu-next_action}

- Stage 6 先处理集合缺口和存储，真机继续核实内存边界和引导交接

### 证据 {#cpu-evidence}

- `host`: [8 核可用，7 副核启动，GICv3 与 NVRAM 代理就绪，命中第 9 次 rtclock\_intr 和时钟后的第 3 次 thread\_dispatch。延长到第 17 次的测试因 AMFI 缺 PMGR 失败](https://github.com/Logic-Studio/UniXNU-madrid/blob/19fe6420de3899e9a85c7d4ebe00570f96d37207/evidence/stage5.json)
  Command: <code>python3 tools/stage5.py --upstream ../UniXNU --kernel ../madrid-kernel --package ../madrid-package --collection ../collection --firmware ../qemu/share/qemu/edk2-aarch64-code.fd --ipsw ../iPhone17,1_27.0.1_24A446_Restore.ipsw --out ../stage5-run</code>. Revision: `3f070a94aae62e228eb11efdd8e2e02e70f46057`.

## 内存与 DMA {#memory}

`planned`

### 硬件与依赖 {#memory-inputs}

- memory 与 reserved-memory

### 配置 {#memory-configuration}

- 左闭右开，usable\_ram 未赋值

### 操作步骤 {#memory-procedure}

- 对 64 个静态区排序查重叠
- 比对两次只读采集与原厂清单

### 开发经验 {#memory-findings}

- 运行树主内存 22 对记录对应 20 段 System RAM，14 个 CMA 池共 530 MiB，单靠保留段覆盖无法确定显示池地址

### 完成条件 {#memory-completion}

- 运行时内存边界完整且保留集合已确认

### 当前范围 {#memory-limits}

- 未取得带名称的物理基址，推算结果不用于内存分配

### 下一步 {#memory-next_action}

- 核对带名称的动态保留区基址和固件占用

### 证据 {#memory-evidence}

按下一步操作收集证据。

## 存储与根卷 {#storage}

`planned`

### 硬件与依赖 {#storage-inputs}

- D93AP 24A446 的原厂 IPSW 与 Customer Erase Install 身份

### 配置 {#storage-configuration}

- 按上游成员名绑定 KernelCache、DeviceTree 和两份信任缓存

### 操作步骤 {#storage-procedure}

- 核对归档、卷名配对、每项 SHA-256 与清单 SHA-384

### 开发经验 {#storage-findings}

- 旧分支默认组在挂载后报 EAUTH 80，双匹配组在选根前报 magazine 7。新分支只验收到平台与调度，未附加系统卷

### 完成条件 {#storage-completion}

- 严格预链接无未绑定接口，根卷认证、ignition\_blob 返回与 launchd 启动分别有证据

### 当前范围 {#storage-limits}

- 本轮未挂载系统卷或启用 UFS，仍有四处 Image4 和一处 AppleARMPlatform 报告点

### 下一步 {#storage-next_action}

- 下一阶段先核对 PMGR 服务、双卷身份、缺失的接口与独立运行日志

### 证据 {#storage-evidence}

按下一步操作收集证据。

## 显示 {#display}

`planned`

### 硬件与依赖 {#display-inputs}

- HFI DSI 与面板时序

### 配置 {#display-configuration}

- 区分面板时序、Android 合成缓冲和启动扫描缓冲

### 操作步骤 {#display-procedure}

- 读取六个 Madrid 面板节点
- 比对两次只读采集与原厂清单

### 开发经验 {#display-findings}

- 主背屏面板名已确认。Android AB24 合成缓冲的行跨度分别为 1216 和 640 像素。显示堆关联 200 MiB 动态池，SDE 地址不能直接用于扫描

### 完成条件 {#display-completion}

- 取得实际主屏型号、格式与 stride

### 当前范围 {#display-limits}

- 六组电源组合已观察，Android 图形参数不能证明固件显示交接

### 下一步 {#display-next_action}

- 确认启动扫描缓冲地址、格式与行跨度

### 证据 {#display-evidence}

按下一步操作收集证据。

## 输入 {#input}

`planned`

### 硬件与依赖 {#input-inputs}

- 两路 GENI SPI 与 TLMM

### 配置 {#input-configuration}

- 主屏 Input\_0 竖屏坐标按 100 单位每像素换算

### 操作步骤 {#input-procedure}

- 解析 GPIO 引用并比对输入范围，逐点匹配主屏五个目标

### 开发经验 {#input-findings}

- 主屏五点方向一致，横轴向右、纵轴向下。GT9926 与 GT9615 各有独立 SPI 控制器

### 完成条件 {#input-completion}

- 正背屏控制器和实际输入映射得到确认

### 当前范围 {#input-limits}

- 未验证触控固件与背屏触控方向

### 下一步 {#input-next_action}

- 核对控制器身份与固件版本

### 证据 {#input-evidence}

按下一步操作收集证据。

## GPU {#gpu}

`planned`

### 硬件与依赖 {#gpu-inputs}

- KGSL 与 GPU SMMU

### 配置 {#gpu-configuration}

- 每个基础树独立记录 chipid

### 操作步骤 {#gpu-procedure}

- 对照四组 msm-id 和 GPU compatible
- 比对两次只读采集与原厂清单

### 开发经验 {#gpu-findings}

- GPU 0x44051401 与 soc\_id 707、2.0、dtb\_idx 0 共同确认 Art v2

### 完成条件 {#gpu-completion}

- 明确当前硬件修订和固件接口

### 当前范围 {#gpu-limits}

- 没有 GPU 驱动

### 下一步 {#gpu-next_action}

- 核实 GPU 固件和实际 IOMMU 交接条件

### 证据 {#gpu-evidence}

按下一步操作收集证据。

## 网络 {#network}

`planned`

### 硬件与依赖 {#network-inputs}

- PCIe、CNSS、蓝牙

### 配置 {#network-configuration}

- 保留控制器状态

### 操作步骤 {#network-procedure}

- 比对 cnss-fig 和 bt\_fig

### 开发经验 {#network-findings}

- 发现 wcn8850-bt 兼容串

### 完成条件 {#network-completion}

- 总线枚举与固件版本可追溯

### 当前范围 {#network-limits}

- 无线型号未实测

### 下一步 {#network-next_action}

- 核对 PCIe 设备身份

### 证据 {#network-evidence}

按下一步操作收集证据。

## 音频 {#audio}

`planned`

### 硬件与依赖 {#audio-inputs}

- LPASS CDC 与 TFA98xx

### 配置 {#audio-configuration}

- 按总线位置记录

### 操作步骤 {#audio-procedure}

- 对照 I²C 子节点

### 开发经验 {#audio-findings}

- 三个功放地址为 0x34、0x35、0x36

### 完成条件 {#audio-completion}

- 确认音频拓扑与实际 codec

### 当前范围 {#audio-limits}

- 未实现音频

### 下一步 {#audio-next_action}

- 核对 codec 选择与 DSP 依赖

### 证据 {#audio-evidence}

按下一步操作收集证据。

## 电源 {#power}

`planned`

### 硬件与依赖 {#power-inputs}

- PMK8850 与 BQ27Z561

### 配置 {#power-configuration}

- 区分主从 I²C 控制器

### 操作步骤 {#power-procedure}

- 读取电量计子节点

### 开发经验 {#power-findings}

- 两路地址同为 0x55，父总线不同

### 完成条件 {#power-completion}

- 供电和热保护条件经过验证

### 当前范围 {#power-limits}

- 未配置电源管理

### 下一步 {#power-next_action}

- 整理温度监控和被动保护要求

### 证据 {#power-evidence}

按下一步操作收集证据。

## 镜像组装 {#packaging}

`host-verified`

### 硬件与依赖 {#packaging-inputs}

- 两份固定 OTA 前缀，madrid\_defconfig 和同一提交的内核、符号参考及 EFI 组件

### 配置 {#packaging-configuration}

- OTA 仅离线还原 11 个分区。QEMU ESP 独立组装原厂 D93AP 依赖与本地 16 KiB 内核

### 操作步骤 {#packaging-procedure}

- 校验操作及最终分区摘要并解码镜像头。核对独立的设备、主框架、组件提交和三个归档，严格模式报告与 QEMU 诊断逐项对照

### 开发经验 {#packaging-findings}

- boot 内核体相同，vendor\_boot DTB 偏移有差异。上游 stage-esp.py 将 ADT、缓存与内核同目录放置

### 完成条件 {#packaging-completion}

- 两版 OTA 输入可重复核验。KPI 缺口和报告点相符，未执行任何未实现调用

### 当前范围 {#packaging-limits}

- 诊断集合含不可返回的报告点，不能用作系统发布或手机启动包

### 下一步 {#packaging-next_action}

- 真机打包需独立评估入口与内存边界

### 证据 {#packaging-evidence}

- `host`: [Ubuntu 构建菜单及 DarwinBoot，macOS 构建 DEVELOPMENT 内核和 RELEASE-LTO 参考。原厂集合仅在本地使用](https://github.com/Logic-Studio/UniXNU-madrid/actions/runs/51762265408)
  Command: <code>./unixnu build package</code>. Revision: `3f070a94aae62e228eb11efdd8e2e02e70f46057`.

## 诊断 {#diagnostics}

`host-verified`

### 硬件与依赖 {#diagnostics-inputs}

- 原厂 IPSW 和上游未修改的 unixnu.ipsw

### 配置 {#diagnostics-configuration}

- 使用新临时目录，禁止复用历史提取缓存

### 操作步骤 {#diagnostics-procedure}

- 整包匹配后调用 Ipsw.extract，按清单检查每份输入并核对 OS 和 SystemOS 的信任缓存归属

### 开发经验 {#diagnostics-findings}

- 旧整包摘要字段与上游按文件名查表的接口不兼容。已拆分归档摘要与四项成员摘要。ESP 重新提取两份缓存，核对所有文件摘要，按独立冷启动记录入口、中断和调度

### 完成条件 {#diagnostics-completion}

- 原厂输入通过，摘要错误、解包身份错误及缓存配对错误在主机检查被拒绝

### 当前范围 {#diagnostics-limits}

- 只能说明文件和元数据相符，不能证明 Image4 或根卷认证

### 下一步 {#diagnostics-next_action}

- 保留各次独立运行的控制台和调试器记录，存储验证另开阶段

### 证据 {#diagnostics-evidence}

- `host`: [主机实测整包及四成员均匹配 D93AP 24A446。工具未启动设备。](https://github.com/Logic-Studio/UniXNU-madrid/blob/19fe6420de3899e9a85c7d4ebe00570f96d37207/tools/check_inputs.py)
  Command: <code>python3 tools/check_inputs.py --upstream ../UniXNU --ipsw ../iPhone17,1_27.0.1_24A446_Restore.ipsw</code>. Revision: `4a9aab78c1f42c1819ad8e994da7743e4ad1e14a`.

</div>
