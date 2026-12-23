# Acer Swift Go Pro AI SFA14-11 \(Snapdragon X Elite X1E-78-100, Adreno X1-85\): native EL1 4 KiB macOS 27.3 bring-up via stock ARM64 UEFI

[Megumi-Kato-Luo/UniXNU-acer-sfa14-11](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11)

<div v-pre>

Acer Swift Go Pro AI SFA14-11 \(X1E-78-100, Adreno X1-85\): Stage 1 Format 2 macOS 27.3 bring-up repository via native ARM64 UEFI, derived from the ccmd16 UniXNU-yoga-slim7x baseline.

Source record: [porting.toml](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/porting.toml), `38341007b6eb0f989f5d365d4637eb26d4ff0eaa`.

This page is generated from the device record.

| Area | Status |
| --- | --- |
| [Configuration](#configuration) | `planned` |
| [Firmware and boot](#firmware) | `planned` |
| [CPU and interrupts](#cpu) | `planned` |
| [Memory and DMA](#memory) | `planned` |
| [Storage and root](#storage) | `planned` |
| [Display](#display) | `planned` |
| [Input](#input) | `planned` |
| [GPU](#gpu) | `planned` |
| [Network](#network) | `planned` |
| [Audio](#audio) | `planned` |
| [Power](#power) | `planned` |
| [Diagnostics](#diagnostics) | `planned` |
| [Image assembly](#packaging) | `implemented` |

## Configuration {#configuration}

`planned`

Components: `ArmDTPlatform`, `ArmCpu`, `SoftwareAES`, `XnuPrelink`, `DarwinBoot`, `Sm8550Platform`.

### Hardware and dependencies {#configuration-inputs}

- Acer Swift Go Pro AI SFA14-11, Snapdragon X Elite X1E-78-100, 12x Oryon, Adreno X1-85 0x43050c01, 32 GiB LPDDR5X, 1 TB PCIe Gen4 NVMe, stock ARM64 UEFI + GOP, BIOS 1.00 dated 2024-06-07.
- China-market model. Reported to differ from SF14-11 in power button and touchpad; several public board files confuse the two designations.

### Configuration {#configuration-configuration}

- Format 2 board.toml targets macos-27.3-26C5035r with acer\_sfa14\_11\_macos\_defconfig.
- Board identity fields are Acer specific: name, description, kit, defconfig, DTS, payload volume ACERSF14 and title. Component set, kernel arguments and GPU node values are inherited verbatim from the verified yoga-slim7x baseline.
- Apple-side identity stays as the baseline: product, version, build, device class, chip ID and board ID. Only the board name and payload volume change.
- Inherited board.toml values: /defaults kern.maxvnodes=99328, sleep-disabled=1, vmm-present=1, gpu-owned-coherent=1, gpu-addon=1, ethernet=1, SoftwareAES, gpu\_addon=true, and offline-mobile-graphics-client=1 stays removed.
- feeds.toml pins the same sm8750 SoC source and the Sm8550Platform sparse path kits/Sm8550Platform, so kernel preflight resolves Adreno740 header dependencies without compiling SM8550 GMU code.

### Procedure {#configuration-procedure}

- Validate with ./unixnu defconfig acer\_sfa14\_11\_macos\_defconfig -D ../UniXNU-acer-sfa14-11, then ./unixnu fetch, ./unixnu status --json, ./unixnu tree, python3 scripts/porting-record.py check --device ../UniXNU-acer-sfa14-11.
- Compile the board DTS before any build step.

### Development findings {#configuration-findings}

- The chosen GPU node name stays yoga-gpu. tools/pack-stage1-esp.py checks the ADT path device-tree/chosen/yoga-gpu and package/yoga-usb/YogaPlatform.h resolves /chosen/yoga-gpu at runtime, so the name is not board independent. Renaming it without patching both fails the GPU stage before it reaches hardware.
- Board code under package/ keeps the baseline file names for the first green build. Renaming it also requires updating scripts/build-\*.py and the CI cache path.
- Fixed on 2026-12-22. tools/pack-stage1-esp.py now derives the DTS path from device\_tree.source in board.toml instead of a hardcoded board file name, and names the archive from the resolved board name. The ADT check still reads the chosen node name yoga-gpu, which matches board.toml.
- Fixed on 2026-12-22. The CI workflows no longer carry the baseline board name: checkout path, output path, cache keys, defconfig name and artifact names are all this board. The CI Data seed step now reads the Data volume UUID from the board defconfig and stops if it is still the placeholder.
- package.yml runs the preflight check only on this route. A full release run reaches the firmware or boot image step, where need\_uefi raises because a stock UEFI board has no Mu-Silicium checkout in this repository. Stage 1 delivery goes through tools/pack-stage1-esp.py.
- Host result 2026-12-22. scripts/package.sh --check --os macos-27.3-26C5035r completed: 186 patches, configuration acer\_sfa14\_11\_macos\_defconfig, OS macos-27.3-26C5035r. The first run on this host stopped at the IPSW step because lzfse was not on PATH; the second run completed the same steps. This is a host result, not a device result, and no build step has been recorded yet.
- Closed on 2026-12-22. The toolchain is installed, so dtc, clang, lld-link, bison, flex, cmake, ninja, mtools and fdtget are available and the DTS compile and the kernel patch phase ran.
- Container scope recorded on 2026-12-22. Containerfile runs the offline checks only: UUID check, porting record check and the device tree compile. It does not compile the kernel, because the four argument \_\_ptrauth form used by this OS profile is an Apple clang feature and Apple clang does not run on a Linux container, and the Xcode license does not cover macOS in a Linux container. The kernel compile therefore runs on the macOS CI runner. No container runtime exists on this host, so the Containerfile is recorded as written, not as executed here.
- The negative result on the mainline Acer device tree is recorded as a source review. The patch was generated from x1e78100-lenovo-thinkpad-t14s.dts, kept the Lenovo compatible, and included an unverified headphone jack mux plus touchpad nodes the reviewer judged copied. It is not used as board evidence.
- Local firmware is staged under the root .cache/firmware directory and is ignored by Git. Proprietary inputs stay out of the repository.
- Host result 2026-12-22. The defconfig now carries the board Data volume UUID, generated on the build host so the CI seed step can run for this board instead of the baseline. It is a build identity recorded in the configuration, pending confirmation on the unit at first format.
- CI publishes deidentified text logs only. No personal username, device serial number, local absolute path or network endpoint is recorded in this repository. The local hardware inventory used for this port contains a device serial number and a personal volume label, and those are not copied into any tracked file.
- A board watchdog is required. The baseline YogaWatchdog cannot be reused as board identity and is built independently from the optional keystore.

### Completion criteria {#configuration-completion}

- Source pins resolve cleanly, porting-record check passes, and the Stage 1 macOS 27.3 kernel builds in CI.

### Current limits {#configuration-limits}

- Nothing in this area has been observed on the target hardware. Component selection is inherited, not board verified.

### Next action {#configuration-next_action}

- Run the defconfig, fetch, status, tree and record check sequence on a clean checkout and record each result separately.

### Evidence {#configuration-evidence}

- `source`: [Baseline identity, kernel arguments and inherited defaults taken from the verified yoga-slim7x port. Source review only, not verified on this board.](https://github.com/ccmd16/UniXNU-yoga-slim7x)
- `source`: [Source review. The mainline Acer DTS is treated as unreliable board evidence and excluded.](https://lkml.indiana.edu/2602.0/03025.html)

## Firmware and boot {#firmware}

`planned`

Components: `DarwinBoot`.

### Hardware and dependencies {#firmware-inputs}

- Stock Acer ARM64 UEFI with GOP for a BOE 0A92 2560x1600 IPS panel. No Mu-Silicium firmware port is required.
- Secure Boot is already disabled on this unit. Boot option policy is recorded as unverified.

### Configuration {#firmware-configuration}

- Boot UniXNU.efi and Payloads/DarwinBoot.efi directly from an external USB ESP without writing OEM firmware.
- Fallback when a new NVRAM boot option is refused: chainload UniXNU.efi through the existing Windows ESP GRUB entry, or run it from the EFI Shell startup.nsh.
- The external USB ESP is boot media only. The root volume must end up on the internal NVMe.
- Windows partitions, including the firmware partition nvme0n1p4, are kept through Stage 1 and Stage 2 as the only original source of the firmware inputs.

### Procedure {#firmware-procedure}

- Build DarwinBoot.efi and verify the UEFI handoff to the EL1 kernel entry.
- First confirm whether a boot option can be added. If not, switch to the chainloader path and record which one was used.

### Development findings {#firmware-findings}

- Snapdragon X firmwares are known to have boot option cache and NVRAM problems. Field reports show a case where a firmware refused to boot a shell EFI application added through efibootmgr and only the GRUB chainloader path worked. That risk applies to this board until tested.
- Stage 1 observability relies on the GOP text console on the built-in panel. Serial is not required. Opening the chassis for a 1.8 V debug UART is deferred until needed. A 3.3 V TTL adapter carries a damage risk.

### Completion criteria {#firmware-completion}

- Documented boot path, recorded handoff result, and a recorded decision between the NVRAM option and the chainloader fallback.

### Current limits {#firmware-limits}

- No boot attempt recorded yet for this board.

### Next action {#firmware-next_action}

- Pack the Stage 1 ESP with tools/pack-stage1-esp.py and record the first handoff attempt.

### Evidence {#firmware-evidence}

- `source`: [Stage 1 route via stock ARM64 UEFI plus external USB ESP is the baseline path. Source review only.](https://github.com/ccmd16/UniXNU-yoga-slim7x)

## CPU and interrupts {#cpu}

`planned`

Components: `ArmCpu`.

### Hardware and dependencies {#cpu-inputs}

- 12x Oryon v1 cores in three clusters, GICv3 at 0x17000000, 19.2 MHz ARM generic timer.
- Target is EL1 4 KiB XNU. The Linux path boots at EL2. The UEFI handoff to EL1 is part of this area.

### Configuration {#cpu-configuration}

- CPU topology in the board DTS is the X1E-78-100 cluster layout, identical to the baseline die.
- The hamoa series applies the guarded shared power hook and board CPU topology before the macOS 27.3 patch series.
- armcpu-self-ipi=1 and smp=1 remain in the kernel arguments.

### Procedure {#cpu-procedure}

- Apply the hamoa CPU patch to the pinned ArmCpu source, build the driver archive, then record the boot progress for each cluster.

### Development findings {#cpu-findings}

- CPU topology is SoC level and inherited. No board specific observation is needed unless a cluster fails to come up on this unit.
- Host patch application result 2026-12-22. The inherited hamoa-oryon-smp.patch failed against the pinned source because arm64-aff2-mpidr-and-16cpus.patch already applies the MPIDR Aff1/Aff2 rewrite, the start.s mask and the generic board config block at this revision. The board patch now keeps only MAX\_CPUS 12, MAX\_CPU\_CLUSTERS 3, HAS\_CLUSTER, NO\_CPU\_OVRD and the single processor set for the clutch. The three cluster count is still a DTS claim, not an observation on this unit.

### Completion criteria {#cpu-completion}

- All 12 cores registered and the prelink closure resolves with the selected ArmCpu revision.

### Current limits {#cpu-limits}

- Single core platform boot is unverified on this board.

### Next action {#cpu-next_action}

- Record the first multi core boot attempt on the target and keep the panel log with it.

### Evidence {#cpu-evidence}

- `source`: [Topology and patch order taken from the baseline. Source review only.](https://github.com/ccmd16/UniXNU-yoga-slim7x)
- `host`: [Applies. The full series of 186 patches now applies against commit ac9718fb1af618d5ce8678d0dc6e8a58f252216f; the re-based board patch keeps the cluster count and the single processor set only.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/patch-rebase-2026-12-22.txt)
  Command: <code>git apply patches/xnu/hamoa-oryon-smp.patch on a clean checkout of the pinned XNU source, with the resolved series applied in order</code>. Revision: `24f4a965288b0224c58327c9c42e7a4a8ceb58e2`.

## Memory and DMA {#memory}

`planned`

Components: `ArmDTPlatform`, `ArmSmmu4K`.

### Hardware and dependencies {#memory-inputs}

- 32 GiB LPDDR5X at 8448 MHz, soldered, two channels. Confirmed from the unit inventory.
- Memory node covers the physical DRAM span including the high DRAM window so XNU records owned DRAM as Normal NC instead of Device GRE.
- PMIC rails and reserved memory ranges for this board are not established yet.

### Configuration {#memory-configuration}

- memory@80000000 keeps the baseline span for a 32 GiB X1E configuration. Confirm the span against this unit before grading it as device evidence.
- GPU SMMU uses 4 KiB pages through ArmSmmu4K. The CPU side stays on the native 4 KiB bootstrap table budget with window-auto=0 and use\_contiguous\_hint=0.
- kern.maxvnodes=99328 is read before clipping. Without it the vnode limit triggers kills.

### Procedure {#memory-procedure}

- Compile the DTS, verify the ADT memory node, then record the owned memory window observed at first boot.

### Development findings {#memory-findings}

- The zero RAM range and reserved regions are inputs to complete. Any node copied from another board file is recorded as source review, not as a fact about this board.
- kern.maxvnodes=99328 must be verified in the tools/pack-stage1-esp.py output, not assumed.
- Host build result 2026-12-22. The board DTS compiles cleanly with dtc: 2147 byte DTB, 12 CPU nodes, timebase-frequency 19200000, compatible acer,swift-sfa14-11 and qcom,x1e80100, round trip verified. A clean compile is a build result only. It does not verify the DRAM span, the reserved ranges or the PMIC rails on this unit.
- Host patch application result 2026-12-22. yoga-macos-4k-va.patch failed against the pinned source because native-4k-bootstrap-capacity.patch now wraps PMAP\_L1\_MAX\_ENTRY in an \#if for the 16 KiB page option, so the original hunk context no longer matched. The re-based patch keeps the same intent: full 4 KiB L1 tables, the exclusive user VA limit, and the pmap range panic report. The static asserts are checked by the compiler, not by the board.

### Completion criteria {#memory-completion}

- Memory node, reserved ranges and the owned window recorded from the target, with the observation method stated.

### Current limits {#memory-limits}

- Reserved ranges and PMIC rails are unverified. No device evidence recorded.

### Next action {#memory-next_action}

- Obtain the reserved ranges from a first boot observation on the target before finalizing the DTS memory area.

### Evidence {#memory-evidence}

- `source`: [Memory span and vnode limit are inherited from the baseline on the same die. Source review only.](https://github.com/ccmd16/UniXNU-yoga-slim7x)
- `host`: [Build result on 2026-12-22: clean compile to a 2147 byte DTB, round trip preserved model, compatible, timebase-frequency 19200000 and 12 qcom,oryon CPU nodes. Build result only, not a memory verification on this unit.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/dts-compile-2026-12-22.txt)
  Command: <code>dtc -q -I dts -O dtb -o out-verify/acer_sfa14_11.dtb dts/acer_sfa14_11.dts</code>. Revision: `ac5072dbdd2093ff9a9213d6393fd3010f969e82`.
- `host`: [Applies after re-basing. Build level only: the L1 table width and the user VA limit are compile time asserts, not a measurement on this unit.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/patch-rebase-2026-12-22.txt)
  Command: <code>git apply patches/xnu/yoga-macos-4k-va.patch on a clean checkout of the pinned XNU source, with the resolved series applied in order</code>. Revision: `24f4a965288b0224c58327c9c42e7a4a8ceb58e2`.

## Storage and root {#storage}

`planned`

Components: `ShengUfs`, `RamBlock`, `VirtioMmioBlock`, `VerifiedRoot`.

### Hardware and dependencies {#storage-inputs}

- 1 TB NVMe on PCIe Gen4 x4, single M.2 slot.
- Qualcomm DWC3 USB controllers. USB-C ports support UAS. USB-A ports support UMS only.

### Configuration {#storage-configuration}

- External USB root is used first for Stage 1 verification, then PCIe NVMe is brought up.
- The internal NVMe root volume is a hard gate for this port. An external SSD is accepted as temporary verification media only, never as the final root.
- Data volume UUID is board specific and must be generated on this unit. The baseline UUID is not reused.
- USB root uses a USB-C SSD, not a USB-A drive.

### Procedure {#storage-procedure}

- Build the USB root with tools/build-usb-root.py, boot from the USB ESP, then test the NVMe path separately and record which path produced the mount.
- Check for APFS and IOStorageFamily in the prelinked closure.

### Development findings {#storage-findings}

- Field reports show the internal NVMe is detected by Linux on this board but the PCIe path in XNU is unproven. This is the highest risk item in the plan because the final goal is a daily machine with an internal root.
- Stage 1 root on USB is boot media and must not be confused with the root volume requirement recorded in the configuration.
- Host check 2026-12-22. tools/prepare-usb-root-ci.py seeded the Data volume with the baseline UUID written into the script while the defconfig keeps a board placeholder, so the two disagreed. The tool now reads the UUID from this repository's defconfig and stops on a placeholder, and tests/data-volume-uuid.py checks that without a macOS host. The CI run on 2026-12-22 failed in this step before the kernel compile; the step log is not readable from outside the repository, so the exact cause is not recorded here.
- Host result 2026-12-22. The board Data volume UUID is set to C7FA6F42-71A8-472F-9CFE-60CB2B77AD86, generated on the build host so CI can seed this board's Data volume instead of the baseline one. That is a build identity, not a device observation. Confirm it against the unit when the Data volume is first formatted.
- CI run 2 confirmed the same step fails for a different reason than the UUID. The step completes in one second, so it never reached the UUID check, which sits at the end of the tool after the fetches and the read-only mount. Step 15 has no working-directory and runs from the workspace root, while tools/prepare-usb-root-ci.py resolves scripts, the package import, profiles/os/macos-27.3-26C5035r/profile.toml, the unixnu CLI and scripts/make-macos-data-seed.py against the current working directory. Those names exist only under the UniXNU checkout. Fixed on 2026-12-22 by running the step with working-directory: UniXNU, and confirmed by CI runs 5, 6 and 7 on three runners, where the step takes about five to seven minutes and passes.
- CI run 3 carries no tool evidence. The job was queued 15 minutes and cancelled without a runner being acquired, so step 15 never ran. Recorded as an infrastructure outcome, not a board or tool result; the fix it was testing was confirmed later by runs 5 and 6.
- Confirmed 2026-12-22 by CI runs 5, 6, 7, 10 and 14 on five different runners: step 15 runs for about five to nine minutes and passes with the working-directory fix in place, which means the tool reaches the fetches, the trust cache bundle, the mount and the Data seed with the board UUID. The signature audit warning repeats on runs 6, 7, 10 and 14, so the audit itself ran. The runner reached that point on this repository's inputs only; nothing here is a reading from the unit.
- Infrastructure pattern recorded 2026-12-23. Ten build runs were cancelled with no runner acquired \(runs 51083726986, 51102732066, 51106767298, 51113975484, 51118496946, 51122224335, 51292676443, 51296457029, 51305470489 and 51312306291\), each about fifteen minutes in the macOS arm64 queue and each with the same annotation, "The job was not acquired by Runner of type hosted even after multiple attempts". Seven runs reached a runner \(1, 2, 5, 6, 7, 10, 14\), plus run 4 which was queued and never picked up. A cancelled run carries no tool evidence, so the Data seed result stands on the runs that executed. The block is runner acquisition, not this area's inputs, so cancellations are grouped with the next run that reaches a runner rather than recorded one commit at a time.
- Checker rule confirmed on 2026-12-22 by two documentation runs. The record check compares the pushed commit range, not the working tree, and excludes only porting.toml and .md or .rst, so a record text file such as this area's records file counts as a changed non-document file and must be carried by its owning area in that range. A record-only commit that updates one area while the changed file belongs to another fails. Both areas touched by the CI Data seed step change are now carried: gpu for the workflow file, storage for the record file. The same rule applies to the step 17 observability change recorded in this file: the workflow file is carried by gpu and this record file by storage in the same commit. The check passes again on commit d381e5ba8b8fb20a7cfd9c29c7fd2b8f4ad26f74 and on every push after it, thirteen times in a row, confirmed by documentation runs 51091193868, 51096997575, 51102732371, 51106768428, 51110828560, 51113976233, 51118498090, 51122225091, 51288381726, 51292677239, 51296458658, 51305471178 and 51312306875.
- Run 16 \(documentation run 51296458658\) is the eleventh consecutive pass on that rule and the eighth cancellation with no runner. It adds no tool evidence; it is recorded in the same commit as the source review of the compiler the kernel step resolves, which is carried by the diagnostics area, and it stays grouped with the next run that reaches a runner.
- Record correction carried by this area's record file on 2026-12-23. The source review written here said the compile on CI resolves the Homebrew LLVM clang. At the pinned xnu commit ac9718fb1af618d5ce8678d0dc6e8a58f252216f, makedefs/MakeInc.cmd resolves CC through xcrun but only when CC is make's own default, and the kernel driver exports no CC on the non-Linux branch, so the make path resolves the Apple toolchain clang, which has the constant ptrauth discriminator support; the Homebrew LLVM ordering covers the archive builder recipes that call clang by name. The four argument macro therefore does not automatically reproduce on the runner. Run 17 \(documentation run 51305471178\) is the twelfth consecutive pass on the record rule and the ninth cancellation with no runner. Run 18 \(51312306291, documentation run 51312306875\) is the thirteenth consecutive pass and the tenth cancellation with no runner, so step 15 was not reached on either push. No storage result on the unit.

### Completion criteria {#storage-completion}

- Root mounted from the internal NVMe on the target, recorded as device evidence with the mount path and the commit used.

### Current limits {#storage-limits}

- No PCIe NVMe evidence exists for this board on XNU. Source review only.

### Next action {#storage-next_action}

- Confirm the USB root mounts, then attempt the PCIe NVMe path and record the result whether it passes or fails.

### Evidence {#storage-evidence}

- `source`: [Source review of another board record for this model. NVMe detected, GPU acceleration untested, audio blocked. Not XNU evidence.](https://github.com/Ratizux/linux-device-acer-sfa14-11)
- `host`: [Reports the defconfig placeholder and confirms the CI tool no longer carries the baseline UUID. The CI run failed at the Data seed step before the kernel compile.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>python3 tests/data-volume-uuid.py</code>. Revision: `2ed13ea3bd0655e25e3e26cd5a05e27b8c2b5ad3`.
- `host`: [Prints the board UUID C7FA6F42-71A8-472F-9CFE-60CB2B77AD86 and confirms the CI tool reads it from the defconfig. Build identity, not a device reading.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/tests/data-volume-uuid.py)
  Command: <code>python3 tests/data-volume-uuid.py</code>. Revision: `92ffe4a04b550b39a70b63d1fcc5148305c9a368`.
- `host`: [Not executed. No hosted runner was acquired after multiple attempts, the job was cancelled at 14:49:18 with no steps recorded. Infrastructure outcome only; the fix was confirmed later by runs 5 and 6.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51083726986, step 15 with working-directory: UniXNU</code>. Revision: `7466ffea31d0d2798a3a65831e27bfa8fe08f7dc`.
- `host`: [All five working-directory relative names the tool uses resolve under the UniXNU checkout and are missing from the workspace root, which is what failed CI run 2 at the same step in one second.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>resolve the tool's working-directory relative paths against the workspace root and the UniXNU checkout root</code>. Revision: `c42760639b501c480e31a5aa24f4725cac421090`.
- `host`: [Reproduces the documentation run failure on this commit: this area's record file was changed in that range while only the gpu area was updated. Record rule result, not a storage result on the unit.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>python3 scripts/porting-record.py check --device ../UniXNU-acer-sfa14-11 --base 6ae432127f2e20cc38435d625c03f6afc90a0586</code>. Revision: `a4b56b2b49b357c4abbba98f9b7a25b653fd31ed`.
- `host`: [Passes in 6m26s. The step reached the fetches, the trust cache bundle, the mount and the signature audit, so it reached the Data seed with the board UUID. Runner result on this repository's inputs, not a device reading.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51091193269, step 15 with working-directory: UniXNU</code>. Revision: `d381e5ba8b8fb20a7cfd9c29c7fd2b8f4ad26f74`.
- `host`: [Passes in 4m52s on a third runner and repeats the signature audit warning, so the pass is not a single-runner accident. Runner result on this repository's inputs, not a device reading.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51096996650, step 15 with working-directory: UniXNU</code>. Revision: `00b3a2de281e4609f524e9752ca070098f3a7f16`.
- `host`: [13 structured areas checked, exit 0, and the same check passes on GitHub for this push in documentation run 51102732371. The build job of the same push was cancelled without a runner, so it adds no storage evidence. Record rule result, not a storage result on the unit.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>python3 scripts/porting-record.py check --device ../UniXNU-acer-sfa14-11 --base 00b3a2de281e4609f524e9752ca070098f3a7f16</code>. Revision: `d073ca693591ecbce858f879485131b81e6b6d6d`.
- `host`: [13 structured areas checked, exit 0, and confirmed on GitHub by documentation run 51106768428 for this push. The build job was cancelled with no runner after about fifteen minutes, so no step ran and no storage evidence is added. Record rule result only.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>python3 scripts/porting-record.py check --device ../UniXNU-acer-sfa14-11 --base d073ca693591ecbce858f879485131b81e6b6d6d</code>. Revision: `54b27fc84cd382ce12b0e2ee163bae815d4282f9`.
- `host`: [Passes in 6m44s on the fourth runner, with the same signature audit warning as runs 6 and 7, so the fetches, trust cache bundle, mount and Data seed with the board UUID are now reproduced four times. Runner result on this repository's inputs, not a device reading.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51110827683, step 15 with working-directory: UniXNU</code>. Revision: `cca9700743dcf9e345b41a1d214510f073bc3d3e`.
- `host`: [13 structured areas checked, exit 0, and confirmed on GitHub by documentation run 51113976233 for this push. The build job was cancelled with no runner after about fifteen minutes, so no step ran and no storage evidence is added. Record rule result only.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>python3 scripts/porting-record.py check --device ../UniXNU-acer-sfa14-11 --base cca9700743dcf9e345b41a1d214510f073bc3d3e</code>. Revision: `da700229aaace672217ca0ff63612d248ad0078e`.
- `host`: [Failure branch verified on this host: exit status preserved as 3, the job summary receives the captured output, success path exits 0. The documentation check passed. The build job was cancelled with no runner, so the change is recorded as written and locally verified, not as executed on a runner. No storage result on the unit.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>simulated failing command in the step 17 failure branch, and documentation run 51118498090 for this push</code>. Revision: `cbff8f53ef95a9daf77d86816310e3327b6e84a3`.
- `host`: [Build job cancelled 17:38:56 with no runner \(runner id 0\), so step 15 never ran and there was no log to read. The documentation check passed for this push. Record rule result only, no storage result on the unit.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51122224335, and documentation run 51122225091 for this push</code>. Revision: `1151259ca45cc1ca017e73db8940655cee4961f6`.
- `host`: [Passes in 8m47s on runner 1000000043, the fifth run that executed step 15, with the same signature audit warning as runs 6, 7 and 10. Runner result on this repository's inputs, not a device reading. The documentation check for the same push \(run 51288381726\) passed, the ninth pass on the record rule.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51288380052, step 15 with working-directory: UniXNU</code>. Revision: `138f10b5bf138b9ef07a8eb2e5eab71edef558bf`.
- `host`: [Build job cancelled 09:15:32 with no runner, so step 15 never ran. The documentation check passed, the tenth consecutive pass on the record rule. Record rule result only, no storage result on the unit.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51292676443, and documentation run 51292677239 for this push</code>. Revision: `022ddaadea2d99b18153677883f06004ed0b626f`.
- `host`: [Build job cancelled 09:35:11 with no runner, so step 15 never ran. The documentation check passed, the eleventh consecutive pass on the record rule. Record rule result only, no storage result on the unit; the run is grouped with the next run that reaches a runner.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51296457029, and documentation run 51296458658 for this push</code>. Revision: `2606c9d94da63f34b887856be35e2308af266f75`.
- `host`: [13 structured areas checked, exit 0, and the same check passed on GitHub for that push. Run 17 was cancelled 10:22:22 with no runner, so no step ran and no storage evidence is added. Record rule result only, no storage result on the unit.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>python3 scripts/porting-record.py check --device ../UniXNU-acer-sfa14-11 --base e23fcef4827ff35db0533ce90b32c6a2cc4f13cb, with CI run 51305470489 and documentation run 51305471178 for that push</code>. Revision: `e23fcef4827ff35db0533ce90b32c6a2cc4f13cb`.
- `host`: [Build job cancelled 10:57:50 with no runner \(runner id 0\) and no step recorded, so step 15 never ran. The documentation check passed, the thirteenth consecutive pass on the record rule. Record rule result only, no storage result on the unit; grouped with the next run that reaches a runner.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51312306291, job 158514366031, and documentation run 51312306875 for that push</code>. Revision: `a784387441545070352eec713de87370b5c2633e`.

## Display {#display}

`planned`

Components: `GopFramebuffer`.

### Hardware and dependencies {#display-inputs}

- BOE 0A92 panel, 14.5 inch, 2560x1600, 120 Hz, IPS, non touch, matte.
- Backlight reported as PWM controlled. Brightness control reported as not working on Linux for this board.

### Configuration {#display-configuration}

- Stage 1 console uses vc-text=1 through GOP on the built-in panel.
- Panel geometry differs from the baseline OLED 2944x1840. Timing, DPU layers and the 120 Hz cadence must be reconfigured for this panel rather than inherited.
- Display and brightness are hard gates for daily use.

### Procedure {#display-procedure}

- Record GOP mode and panel mode from first boot, then test brightness control separately and record the result.

### Development findings {#display-findings}

- A text console via GOP is enough for Stage 1. Without the GPU stage, the desktop remains CPU composited and 120 Hz is meaningless.
- Brightness control reported as not working is a negative result and stays recorded as source review until observed on the target.

### Completion criteria {#display-completion}

- Panel mode, timing and brightness behaviour recorded from the target, with the observation method stated.

### Current limits {#display-limits}

- Panel timings are inherited assumptions. No device evidence recorded.

### Next action {#display-next_action}

- Capture the first boot framebuffer mode on the target and compare it with the baseline timings.

### Evidence {#display-evidence}

- `source`: [Baseline uses a different panel. Only the GOP stage carries over unchanged. Source review only.](https://github.com/ccmd16/UniXNU-yoga-slim7x)

## Input {#input}

`planned`

### Hardware and dependencies {#input-inputs}

- Keyboard and touchpad over I2C HID. Field reports place keyboard 048D:8987 and touchpad 36B6:C001 on i2c-1.
- The baseline thena DTSI uses i2c0 keyboard@5 and touchpad@2c with hid-descr-addr 0x20. That is not this board and is not used.

### Configuration {#input-configuration}

- Input is a hard gate for daily use. The board DTS carries only nodes observed on this unit.
- An external USB keyboard is the accepted transition path so a desktop can be operated before the I2C bus facts are confirmed.
- The SFA14-11 power button differs from SF14-11. The two designations must not be merged in one DTS.

### Procedure {#input-procedure}

- Confirm the I2C bus index and HID addresses on the target, then add the nodes to the board DTS and record the observation method.
- Record the wakeup source behaviour separately.

### Development findings {#input-findings}

- Field reports state keyboard and touchpad worked on this model using the ThinkPad T14s device tree, which conflicts with the reviewer conclusion that the Acer nodes were copied. Both readings are recorded and neither is treated as this board fact.
- Until observed on the target, every input node in the DTS stays absent and this area remains source review.

### Completion criteria {#input-completion}

- Bus index, HID addresses and interrupt line recorded from the target, and the input device works in the running system.

### Current limits {#input-limits}

- No board level input fact is confirmed. Highest probability of stalling in the plan.

### Next action {#input-next_action}

- Run the first I2C observation on the target inside the running environment and record which bus the two devices answer on.

### Evidence {#input-evidence}

- `source`: [Keyboard and touchpad reported functional on this model. Source review only, pending target observation.](https://github.com/Ratizux/linux-device-acer-sfa14-11)

## GPU {#gpu}

`planned`

Components: `Adreno740`, `AdrenoMetal`, `AdrenoPM4`, `AdrenoFirmware`, `ArmSmmu4K`.

### Hardware and dependencies {#gpu-inputs}

- Adreno X1-85, chip-id 0x43050c01, A7xx architecture, targeted as Adreno740 with NativeMetal.
- Registers in \[adt.chosen.acer-gpu.u32\] are the same die values as the baseline. The node name is board specific.

### Configuration {#gpu-configuration}

- Mainline path is NativeMetal, AIR to NIR to IR3 plus PM4. The m2v path with metal2vulkan and Turnip is deprecated and is not used for this port.
- GPU acceleration is a soft target. If it does not come up, this port accepts a GOP desktop without acceleration and continues, as agreed for the daily machine goal.
- gpu-addon=true keeps the /Library/GPUBundles Metal plugin installation. The GPU addon stage runs with continue-on-error so its failure does not block the ESP.

### Procedure {#gpu-procedure}

- Keep the baseline arguments unchanged: gpu-owned-coherent=1, gpu-metal=1, gpu-addon=1. Do not re-add offline-mobile-graphics-client=1.
- Run the GPU addon stage separately and record its outcome independently from the kernel build.

### Development findings {#gpu-findings}

- The baseline hit wrong externalMethod for IOUserClient2022 from the legacy offline-mobile-graphics-client=1 probe on macOS 27.3. That argument stays removed. Recorded as a negative result inherited from the baseline.
- The GPU node name is shared with the baseline board code and is kept as yoga-gpu for the first build. A board specific name requires patching both the packer check and the runtime lookup.
- Field notes for this board report renderD128 present under Linux with acceleration untested. No hardware acceleration evidence exists for this unit.
- Record correction 2026-12-22. The CI workflow this area owns changed for a storage step, and the record put that change on the storage area only, which the checker rejected: each changed non-document file must be carried by the area that owns it. The working-directory fix on the Data seed step is therefore recorded here as well, so the owning area carries it.
- Record correction 2026-12-22. This area owns .github/workflows/stage1-kernel.yml, so the kernel step observability change is carried here: step 17 captures the command output into a log file, appends the last 120 lines, the exit status and the working directory to the job summary, and publishes the first 20 lines as an annotation. The job permission is contents: read plus checks: write; the annotation comes from the runner workflow command, so the annotation path does not depend on the added permission. Verified locally with a simulated failing command: the exit status is preserved \(3\), the summary is written, the annotation line is produced with % escaped as %25 and lines joined with %0A, and the success path still exits 0. No GPU result. A job summary is not readable through the API; the annotation is, through check-run annotations. Run 14 proved the path works but its window stopped before the failing line on an 86 line log, so the step publishes the last 40 lines as a second annotation as well.
- Record correction 2026-12-23, carried by this area, which owns .github/workflows/stage1-kernel.yml. Step 17 now states the compiler instead of leaving it to the lookup: it exports CC and CXX from xcrun and writes the resolved compiler as the first two lines of the captured log, which sit inside the first annotation window, so an executed run reports which clang it compiled with. Verified locally on this host with a stubbed resolution: the compiler line is the first line of the first annotation, the exit status is preserved as 3, and the second window is unchanged. On the make path the pin is expected to be a no-op, because at the pinned xnu commit ac9718fb1af618d5ce8678d0dc6e8a58f252216f makedefs/MakeInc.cmd already resolves CC through xcrun when CC is make's own default, which is the case on the macOS path where the driver exports no CC; the value is that the resolution is stated and readable from an executed run. Run 18 \(51312306291, job 158514366031\) is the first run that carries the pin: queued 10:42:49, cancelled 10:57:50 with no runner and no step recorded, the tenth cancellation of the same shape, so the pin has not executed; run 17 predates it. No GPU result.

### Completion criteria {#gpu-completion}

- Metal bundle loads and a scanout frame is confirmed on the target, with the frame rate measurement window recorded, or a recorded negative result closing the area.

### Current limits {#gpu-limits}

- No GPU evidence for this board. Soft target, no project failure line declared.

### Next action {#gpu-next_action}

- Reconcile the acer-gpu node name with the board build script, then run the GPU addon stage and record its outcome.

### Evidence {#gpu-evidence}

- `source`: [Mainline GPU architecture and bundle contract. Source review only.](https://github.com/UniXNU/NativeMetal)
- `source`: [Current progress, hardware baseline and acceptance thresholds for NativeMetal. Source review only.](https://github.com/UniXNU/LLM-Docs/blob/main/native-metal/README.md)
- `host`: [Reports the failure the documentation run recorded on this commit: this area owns the changed workflow file, so the working-directory change on the Data seed step must be carried here, not only in the storage area. Record rule result, not a GPU result.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>python3 scripts/porting-record.py check --device ../UniXNU-acer-sfa14-11 --base 818ea688452db3c3ff45915002000fd847e2f75d</code>. Revision: `c42760639b501c480e31a5aa24f4725cac421090`.
- `host`: [YAML parses with permissions contents read plus checks write. The failure branch preserves the exit status, writes the job summary, and produces the annotation line with percent escaped as %25 and lines joined with %0A; the success path exits 0. Local verification of the branch, not a run result. No GPU result.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>parse the workflow YAML and run the step 17 failure branch with a simulated failing command</code>. Revision: `cbff8f53ef95a9daf77d86816310e3327b6e84a3`.
- `host`: [The annotation path works: run 14 is the first run whose annotation carries the captured output. On the 86 line log the first 20 line window ends before the failing line, so a second annotation was added; re-verified locally with an 86 line log, both annotation lines produced and the exit status preserved. Record rule result for the workflow file this area owns, not a GPU result.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>run 51288380052, read the step 17 annotation through the check-run annotations API, then extend the branch to publish the last 40 lines as a second annotation</code>. Revision: `138f10b5bf138b9ef07a8eb2e5eab71edef558bf`.
- `host`: [YAML parses with 26 steps and permissions contents read plus checks write. The compiler line is the first line of the first annotation, the exit status is preserved as 3, and the second annotation window is unchanged. Local verification of the branch carried on the file this area owns, not a run result. No GPU result.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>parse the workflow YAML and run the step 17 failure branch with a stubbed compiler resolution</code>. Revision: `e23fcef4827ff35db0533ce90b32c6a2cc4f13cb`.

## Network {#network}

`planned`

### Hardware and dependencies {#network-inputs}

- Qualcomm FastConnect 7800, WCN7850, Wi-Fi 7 with device id 17cb:1107, Bluetooth 5.4.
- Missing input: ath11k/WCN7850/hw2.0/amss.bin.

### Configuration {#network-configuration}

- Network is a hard gate for daily use. Accepted fallback is a USB-C dock with r8152 USB ethernet, which is also the observability path when Wi-Fi is not up.
- Ath12kWifi for Wi-Fi and QcaBluetooth for Bluetooth are the selected implementations.

### Procedure {#network-procedure}

- Record the firmware input hashes before enabling this area, then test Wi-Fi and Bluetooth separately.
- Blacklisting a crashing driver is not a fix. Record the crash and the attempt that produced it.

### Development findings {#network-findings}

- Field reports show ath11k blacklisted due to a crash on this board and firmware not extracted. That is a negative result to keep.
- Firmware inputs come from the Windows firmware partition and stay in the ignored .cache/firmware directory.

### Completion criteria {#network-completion}

- Wi-Fi associates and Bluetooth works on the target, or the fallback path is recorded as the accepted state with the reason.

### Current limits {#network-limits}

- No device evidence. Missing firmware input blocks this area.

### Next action {#network-next_action}

- Extract the firmware inputs, record their hashes in proprietary-files.txt, and note amss.bin as still missing.

### Evidence {#network-evidence}

- `source`: [Driver selection from the component catalog. Source review only.](https://github.com/UniXNU/Ath12kWifi)

## Audio {#audio}

`planned`

### Hardware and dependencies {#audio-inputs}

- Two internal speakers, three microphones, 3.5 mm combo jack.

### Configuration {#audio-configuration}

- Audio is a soft gate. Built-in speakers may remain permanently unavailable. Bluetooth or USB audio is the accepted substitute for daily use.
- The headphone jack mode mux reported in the mainline patch is unverified for this board and is not included in the DTS.

### Procedure {#audio-procedure}

- Record whether the LPASS pinctrl clock failure reproduces on the target before any audio work is scheduled.

### Development findings {#audio-findings}

- Known negative result from source review. LPASS pinctrl clock failure blocks SoundWire on this board, so audio does not come up. Recorded as source review until observed here.
- Audio is last in the official adaptation order and stays last in this plan.

### Completion criteria {#audio-completion}

- Either audio works on the target, or the blocking condition is recorded as a confirmed boundary for this board.

### Current limits {#audio-limits}

- No device evidence. Accepted as permanently degraded if the blocker is confirmed.

### Next action {#audio-next_action}

- Do not schedule audio work until the storage, display, input and network gates are closed.

### Evidence {#audio-evidence}

- `source`: [Source review. Audio reported as not working on this model. Not verified on this unit.](https://bugs.launchpad.net/bugs/2086813)

## Power {#power}

`planned`

### Hardware and dependencies {#power-inputs}

- 75 Wh Li-Ion battery, 65 W USB Power Delivery charging on the left port. Battery indicator reported working under Linux.

### Configuration {#power-configuration}

- Power is a soft gate. sleep-disabled=1 stays in /defaults, which matches the accepted state that lid close does not enter sleep.
- Reduced battery life is accepted for daily use.

### Procedure {#power-procedure}

- Record charge and discharge reporting separately from sleep behaviour.
- Do not introduce flash or erase operations on the device storage in any recorded step.

### Development findings {#power-findings}

- Suspend reported as untested for this board. Recorded as source review.
- No Apple PMGR, SEP or DCP exists here. vmm-present=1 keeps AMFI from waiting for ApplePMGRNub.

### Completion criteria {#power-completion}

- Battery reporting works on the target, or the accepted degraded state is recorded with the measurement window.

### Current limits {#power-limits}

- No device evidence. Deferred after the hard gates.

### Next action {#power-next_action}

- Keep power work deferred until the hard gates are closed, then record battery reporting as a separate observation.

### Evidence {#power-evidence}

- `source`: [Battery indicator reported working, suspend untested. Source review only.](https://bugs.launchpad.net/bugs/2086813)

## Diagnostics {#diagnostics}

`planned`

### Hardware and dependencies {#diagnostics-inputs}

- Geni debug UART exists at SoC level but is not confirmed accessible on this unit. Opening the chassis is deferred.
- Observability relies on GOP text on the built-in panel plus the USB console path.

### Configuration {#diagnostics-configuration}

- Stage 1 diagnostics uses the board log reader and the CDC console path with yoga-usb-cdc=1. CDC debug is opt-in through yoga-early-usb-debug=1.
- A board watchdog is required and is built independently from the optional keystore.

### Procedure {#diagnostics-procedure}

- Record the last confirmed stage and the relevant log for each stall. Keep logs deidentified before publishing.
- Distinguish a loader handoff stall from a kernel panic before proposing a fix.

### Development findings {#diagnostics-findings}

- 1.8 V level shift is required for a debug UART connection. A 3.3 V TTL adapter carries a damage risk, so UART is only used if the chassis is opened and the test point is confirmed.
- Logs published through CI contain no serial numbers, usernames or local paths.
- Host build result 2026-12-22. The kernel build reached the component compile stage and stopped on a header macro that expands to a four argument \_\_ptrauth qualifier. The pinned toolchain clang accepts between 1 and 3 arguments and reports no ptrauth constant discriminator feature, so the macro cannot be parsed. This blocks any arm64e compile reaching that macro; it is not a board defect. No silent ABI workaround was applied.
- Host split decided on 2026-12-22. The kernel compile runs on a macOS host with the Apple toolchain, which has the constant ptrauth discriminator support. The Linux host keeps the offline work: patch application against the pinned source, device tree compile, packaging preflight, record checks and deidentification sweep. This is a toolchain capability split, not a board requirement.
- CI result 2026-12-22. The kernel build step now runs on the macOS runner and fails in six to eight seconds on five independent runners, runs 51090354148, 51091193269, 51096996650, 51110827683 and 51288380052, each immediately after the Data seed step passes. Five runners with the same shape makes it a reproducible step-level failure rather than a runner flake. Runs 8, 9, 11, 12, 13, 15, 16, 17 and 18 were cancelled before a runner was acquired, so they add nothing at this step. Six to eight seconds is not a compile duration, so the four argument \_\_ptrauth result from the Linux host stays the only compile evidence until a run carries the failing line.
- Observability result 2026-12-23. Run 51288380052 is the first run whose annotation carries the step output. The visible window shows the step ran from the UniXNU checkout and reached the preflight, the XNU prepare and the patch phase: kernel preflight with 16 selected components and archive inputs present, prepare of XNU ac9718fb1af6, the shared clone from the pinned feeds xnu reference, patch application lines up to zzx-pmap-sync-64bit-pa.patch, and the ArmCpu submodule reported as having local changes and not updated, which is what the CPU patch step produced. The failing line is outside that window on an 86 line log, so the cause is still not recorded. The window now includes the last 40 lines as a second annotation, and the next executed run should carry the failing line. No device result.
- Source review 2026-12-23 of the pinned build driver \(UniXNU ref 6f346bb4616a5e04e97f7d8fbc5d6a301fb2e7f4\), corrected the same day against makedefs/MakeInc.cmd at the pinned xnu commit ac9718fb1af618d5ce8678d0dc6e8a58f252216f. The kernel step picks its toolchain by host: on Linux it sets CROSS\_CLANG and shims the compiler name, on any other host it only checks that clang and xcodebuild exist and sets no compiler variable, so the compiler is resolved by name. The first reading concluded that this means the upstream LLVM clang, because the install step and the driver's own toolchain path helper both put the Homebrew LLVM bin directory first on the runner. That was too strong: xnu's make resolves CC through xcrun, but only when CC is make's own default, and with no CC exported by the driver that default applies, so the XNU component compile resolves the Apple toolchain clang, which has the constant ptrauth discriminator support. The Homebrew LLVM ordering governs the archive builder recipes that call clang by name. The four argument macro therefore does not automatically reproduce on the runner, and the six to eight second failure is not presumed to be that macro. Step 17 now states the compiler explicitly through xcrun and writes the resolved compiler at the top of the captured log, inside the first annotation window, so an executed run reports which clang it used. Source review and host verification of the branch, not a run result. No device result.

### Completion criteria {#diagnostics-completion}

- Each recorded stall has a last confirmed stage, the log, and the commit it was observed on.

### Current limits {#diagnostics-limits}

- No diagnostics harness in place for this board.

### Next action {#diagnostics-next_action}

- Confirm whether the panel text console is sufficient for Stage 1 before deciding on a UART harness.

### Evidence {#diagnostics-evidence}

- `source`: [Evidence grading, Draft gate, negative result recording and deidentification rules followed in this record.](https://github.com/UniXNU/LLM-Docs/blob/main/CONTRIBUTING.md)
- `host`: [Stopped at the first component compile with an unsupported four argument \_\_ptrauth qualifier. Patch series and header install completed. No device result.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/kernel-build-2026-12-22.txt)
  Command: <code>./unixnu kernel -D &lt;device repository&gt;</code>. Revision: `69a9a02ec9fd67b0af6069c37ab7d68bb4d87d38`.
- `host`: [Fails in 8s, preceded by the Data seed step passing in 6m26s. Exit code only, no artifacts, no cause recorded. The compile stage was not reached, so this is not the ptrauth result.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51091193269, step 17, ./unixnu build kernel --skip-prelink</code>. Revision: `d381e5ba8b8fb20a7cfd9c29c7fd2b8f4ad26f74`.
- `host`: [Fails in 6s on a third runner, preceded by the same step passing in 4m52s. Exit code only, no artifacts, no cause recorded. Third consecutive failure at the same step, so it is reproducible; not a compile result.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51096996650, step 17, ./unixnu build kernel --skip-prelink</code>. Revision: `00b3a2de281e4609f524e9752ca070098f3a7f16`.
- `host`: [Fails in 7s on the fourth runner, preceded by the same step passing in 6m44s. Exit code only, no artifacts, no cause recorded. Fourth identical failure, so the step-level shape is stable; still not a compile result.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51110827683, step 17, ./unixnu build kernel --skip-prelink</code>. Revision: `cca9700743dcf9e345b41a1d214510f073bc3d3e`.
- `host`: [Fails in 7s on the fifth runner, preceded by the same step passing in 8m47s. The annotation carries the captured output for the first time: preflight with 16 components, prepare of XNU ac9718fb1af6, patch application lines, ArmCpu reported with local changes. The failing line is past the 20 line window, so the cause is still unrecorded; the window now includes the last 40 lines. Runner result on this repository's inputs, not a device reading, and not a compile result.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>CI job build-stage1-esp on macos-26, run 51288380052, step 17, read through the check-run annotations API</code>. Revision: `138f10b5bf138b9ef07a8eb2e5eab71edef558bf`.
- `source`: [Source review of the pinned kernel build driver. The non-Linux branch sets no compiler variable and only checks that clang and xcodebuild exist, so the compiler is resolved by name; the driver's toolchain path helper and the CI install step both put the Homebrew LLVM bin directory first for the archive builder recipes. Corrected the same day by the pinned makedefs/MakeInc.cmd: the make path resolves CC through xcrun when CC is make's default, which is the case here. Source review only, no run result, no device result.](https://github.com/ccmd16/UniXNU/blob/6f346bb4616a5e04e97f7d8fbc5d6a301fb2e7f4/scripts/unixnu/kernel.py)
- `source`: [Source review at the pinned xnu commit used by this board. CC and CXX are resolved with xcrun --find clang and clang++, but only when origin CC and origin CXX are make's default; HOST\_CC is resolved the same way when undefined. With no CC exported by the kernel driver on the macOS path, that default applies, so the XNU component compile takes the Apple toolchain clang. Source review only, no run result, no device result.](https://github.com/apple-oss-distributions/xnu/blob/ac9718fb1af618d5ce8678d0dc6e8a58f252216f/makedefs/MakeInc.cmd)
- `host`: [The resolved compiler line is the first line of the first annotation, the exit status is preserved as 3, and the last 40 lines window is unchanged. Host verification of the branch, not a run result. No device result.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/ci-run-2026-12-22.txt)
  Command: <code>run the step 17 failure branch on this host with a stubbed compiler resolution and an 86 line log</code>. Revision: `e23fcef4827ff35db0533ce90b32c6a2cc4f13cb`.

## Image assembly {#packaging}

`implemented`

Components: `XnuPrelink`.

### Hardware and dependencies {#packaging-inputs}

- Local Linux host is primary. GitHub macos-26 runner is secondary for cross checking kernel, Data seed and payload steps.

### Configuration {#packaging-configuration}

- Stage 1 output is the USB ESP produced by tools/pack-stage1-esp.py. The firmware build step is skipped on this stock UEFI route.
- The prelink closure check must include the canonical bundle id com.apple.iokit.IOStorageFamily.
- CI publishes deidentified text logs only and does not upload images.

### Procedure {#packaging-procedure}

- Run scripts/package.sh --dry-run, then scripts/package.sh --check, and fix what it reports. Commit the generated unixnu.lock and keep local overrides in the ignored local.toml.
- Record host results and device results separately for each build step.

### Development findings {#packaging-findings}

- Known CI traps inherited from the baseline. An incomplete XNU object cache plus a stale xnu-work marker can skip the bootstrap pass and fail the ArmDTPlatform build, so a fresh cache key is required on this board. The GPU addon stage runs with continue-on-error.
- The Linux toolchain path needs compiler-rt libcc\_kext.a, lzfse for kernelcache decoding, and the patched xnu sources for the Apple clang dependencies.
- The CI cache path still says the baseline board name and must be updated to this board before the first build.

### Completion criteria {#packaging-completion}

- A clean checkout produces the same artifacts with no edit, the packaging action passes on the published commit, and the record check reports the number of areas checked.

### Current limits {#packaging-limits}

- No build recorded yet for this board.

### Next action {#packaging-next_action}

- CI board names are done. Install the Linux toolchain, then run the kernel and package steps and record each result separately. Add a host evidence entry with the commit SHA once the repository is published.

### Evidence {#packaging-evidence}

- `source`: [Packaging path and CI traps taken from the baseline. Source review only.](https://github.com/ccmd16/UniXNU-yoga-slim7x)
- `host`: [Host preflight completed on 2026-12-22: 186 patches, configuration acer\_sfa14\_11\_macos\_defconfig, OS macos-27.3-26C5035r. Build steps not run. No device result.](https://github.com/Megumi-Kato-Luo/UniXNU-acer-sfa14-11/blob/38341007b6eb0f989f5d365d4637eb26d4ff0eaa/records/package-check-2026-12-22.txt)
  Command: <code>bash scripts/package.sh --check --os macos-27.3-26C5035r</code>. Revision: `ac5072dbdd2093ff9a9213d6393fd3010f969e82`.

</div>
