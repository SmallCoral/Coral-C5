# 验证与待办

## 三板复查

### 2026-12-19 23:23 发布前复查

**三块板的 KiCad 原生检查均通过。** 本次检查以 `ed8a50161736b2f2af9b63ab9161f61372964cff` 加本次设计改动为基础，包含 Expansion 最后一次保存的手工走线。时间为北京时间，PCB 校验值取 Git 中 LF 换行内容的 SHA-256 前 12 位。

| 工程 | PCB 校验值 | 网表与焊盘相符的电气端点 | ERC 报项 | DRC 错误 / 警告 | 未连接 | 一致性报项 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [Core B1](../Hardware/CoralC5-Core/README.md) | `943e1529ed8f` | 305 / 305 | 0 | 0 / 0 | 0 | 0 |
| [Expansion B4-S](../Hardware/CoralC5-Expansion/README.md) | `6dea4f023cdf` | 798 / 798 | 0 | 0 / 0 | 0 | 0 |
| [Motor M2.8P2](../Hardware/CoralC5-Motor/README.md) | `b580cfe18b68` | 542 / 542 | 0 | 0 / 0 | 0 | 0 |

- **手工布线与 CANL**　手工保存版（`6a0a44bb2080`）调整了 CANL、U21 的 XTI 和 RBIAS、部分 GPIO 及电源等 12 个网络，精简了 12 处独立位号丝印。两轮 DRC 均报告 1 条 `track_dangling` 警告。移除顶层 CANL 从 (116.800000, 83.097462) 到 (116.803113, 83.100575) mm 的 0.0044 mm 线段后，警告清零。该中间版（`a8519b38f485`）与手工保存版仅相差这段线。
- **U31 封装**　独立审查发现，原 3 × 3 mm 封装虽通过 DRC，但与 [TI PW0008A](https://www.ti.com/lit/ds/symlink/lmk1c1102.pdf#page=24) 不符。已按[厂家推荐焊盘](../Hardware/CoralC5-Expansion/docs/ethernet-50mhz.md#u31-装配核对)修正原理图、本地库、模型和主 PCB。相对上述中间版，U31 和 C109 分别向右移 0.75、1.51 mm，R76 向左移 0.47 mm。局部 7 段走线调整为 6 段，其中 PA1 的两段折线合为一条直线。随 C109 平移 1 个地过孔。当前 PCB 共 1,682 段走线、337 个过孔。其他 206 个封装和 1,676 段原有走线不变。更新了顶层地铜填充，7 个铜区的边界和规则未变。
- **装配复核**　对照[导出命令](#主工程复查命令)检查 Gerber 和 Excellon，U31 的铜层、阻焊和锡膏各有 8 个 1.50 × 0.45 mm 焊盘或窗口，中心列距 5.80 mm，脚距 0.65 mm。用 OCP 8.0.1.1 读取 STEP，8 个接触面均落在对应焊盘内。与更换 U31 封装前相比，XML 网表端点及引脚功能不变。原理图 12 页导出后逐页渲染对比无可见差异。
- **互连**　对照 [98 触点表](../Hardware/Shared/interface.csv)、[76 针排针表](../Hardware/CoralC5-Expansion/docs/header_pinout.csv)和 DS15137 表 13 核对引脚，68 条排针信号仍可由 J14 在正面直连。按实际铜线检查，三板均未检出断开的网络。Motor 的 BAT+ 仅连 J1.2 和 F1.1，J1.1 接地。
- **Motor 辅助检查**　功能引脚 320/320、位号关联 142/142、模型 311/311 通过。`verify_schematic.py` 返回 1，仍有 [4 项旧基线差异](#motor-修正范围)，保留原检查规则。
- **固件**　依照[编译步骤](../Firmware/README.md#编译)，用 CMake 4.3.1、Ninja 1.13.2 和 Arm GNU GCC 14.3.1 全新构建 `debug_GCC_STM32C5A3VGT6`，17 步通过。ELF、HEX、BIN 均生成，BIN 为 6,176 字节。未烧录，未做实板功能或带载验证。

按[独立副本和硬件检查命令](../Hardware/Shared/design_tools/README.md)使用 Git 2.45.1.windows.1、KiCad CLI 10.0.8 和 KiCad Python 3.11.5。每块板重新导出 XML 网表，使用已保存铜区和 `--refill-zones` 各做一轮 DRC，两轮最终结果相同。连通性另用 `pcbnew.BOARD.BuildConnectivity()` 复核，端点和几何对照使用 Python 3.12.16 与 Shapely 2.2.0。投样前仍需完成[工艺与上电检查](#投板和上电前)。

### 2026-12-19 晚间 Expansion 双网口复查

以下是 [Expansion B4-S](../Hardware/CoralC5-Expansion/README.md) 完成双网口改版时的记录，早于最后一轮手工走线。发布版本见[三板复查](#三板复查)。原理图与 PCB 同步调整百兆时钟、复位、MDI、T1S 的 CCOMP 和 WAKE_IN、USB 电源保护及局部供电走线。器件选型、时序计算和首板测试顺序见[双网口备料与首板检查](../Hardware/CoralC5-Expansion/docs/ethernet-50mhz.md)。

基线为 `ed8a50161736b2f2af9b63ab9161f61372964cff` 加本机已保存的手改和正面标识。原始 PCB 的文件 SHA-256 以 `742ab7ede2f1` 开头，期间另存的 PB4 手改以 `82ec6f2d5c38` 开头。已按对象比对，保留后者的 PB4 走线。该阶段 PCB 的 SHA-256 为 `91bd382a0b4b63c4ea4f4ed4ab2596609a2d172005eaed4e75e89582c0162814`。本节按磁盘原始字节计算，Git 换行转换会改变校验值。

| 写回主工程后的检查 | 结果 |
| --- | --- |
| KiCad 10.0.8 项目规则 | ERC 0 项。已保存铺铜与重新铺铜两轮 DRC 均为 0 错误、0 警告、0 未连接、0 原理图一致性报项 |
| 原生网表、PCB 与连接表 | 798 个电气端点逐一相符，LOGO1 只在 PCB。复查 [J14 的 98 个触点](../Hardware/Shared/interface.csv)和 [CN7、CN10 的 76 个针位](../Hardware/CoralC5-Expansion/docs/header_pinout.csv)，含 NRST 新增 U30.2。68 个信号仍从 J14 在正面直出 |
| 铜与连通性 | 231 个网络，其中 206 个含多个焊盘，未发现断开的网络。209 个正面封装，1,682 段走线，337 个过孔。原有 201 个封装中 179 个位置和方向不变，保留两层板、90 × 82 mm 外形、Logo 和直流输入铜区 |
| Gerber 与 Excellon | 325 个 0.20 mm 过孔、12 个 0.30 mm 过孔。按绘图坐标计算，过孔孔壁到最近正面阻焊开窗最小 0.25 mm，过孔铜环边缘到开窗最小 0.10 mm。尚未计入板厂扩窗、套准和钻孔公差 |

**工艺与电气边界**

- [U4、CN13、U20 既有调整](#三处本地封装调整)仍需复核。新增的 [U21 封装](../Hardware/CoralC5-Expansion/DevBoard.pretty/LAN8651_VQFN32_5x5_EP3.5_MaskWeb.kicad_mod)保留 3.50 mm 方形裸露焊盘铜层，开 3 × 3 个 0.92 mm 方形圆角窗，中心距 1.29 mm，四个地孔位于窗间。U4、U21 地孔铜环至最近正面阻焊窗约 0.104、0.107 mm。确认双面盖油、独立开窗与钢网后再投样。
- 35 µm 铜按 0.493 mΩ/方、每个过孔暂取 2 mΩ，按线段最短路径估算，L6.2 至 ESP32 的 U5.2 约 82 mΩ，单独流过 0.5 A 约降 41 mV。至 U21.7 约 118 mΩ。这些值不含回流、并联铜路、温升与其他负载共用线段的影响。应在器件端测压降，尤其关注无线发射叠加网络收发的情况。
- 对面地铜投影仅用于筛查。PA1、U4 时钟输入及 PC4 各自最长的连续未覆盖段约为 1.73、4.71 和 9.99 mm，双层板仍有回流绕行风险。差分阻抗、连接器引入的负载及 RMII 时序均需实测。Core 的 C7 仍标注 2.2 µF / 6.3 V，装板前核对实物是否满足 [DS15137 第 63 页](../Hardware/Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf#page=63)的至少 10 V、3 MHz 时 ESR 小于 20 mΩ 要求。本次未改 Core 或固件。
- 原项目规则及排除项未改。另在临时副本把原先忽略的检查项提升到警告，仿真模型项除外。额外报告 155 条封装名称筛选不符、17 条单次出现的全局标签、4 处四向连接和 LOGO1 没有器件装配边界。以上为诊断结果，需与原规则下的零报项区分。未以新增排除项消除报错。

复查使用 Git 2.45.1.windows.1、KiCad CLI 10.0.8、KiCad Python 3.11.5 的 `pcbnew.BOARD.BuildConnectivity()` 和 Python 3.12.16 / Shapely 2.2.0。[主工程复查命令](#主工程复查命令)包含 `sch export netlist`、`sch erc`、两轮 `pcb drc`、Gerber 和钻孔导出。以下补充命令沿用该节定义的变量，输出仅供本机评审。

```powershell
& $cli sch export pdf -o "$dir/Exp.pdf" "$board.kicad_sch"
& $cli sch export bom --fields 'Reference,Value,Footprint,QUANTITY,DNP,MPN,LCSC,Specification,Datasheet,Description' --labels 'Reference,Value,Footprint,Qty,DNP,MPN,LCSC,Specification,Datasheet,Description' -o "$dir/Expansion-BOM.csv" "$board.kicad_sch"
& $cli pcb render --width 2180 --height 1910 --side top --quality basic --background opaque --zoom .93 -o "$dir/Expansion-board.png" "$board.kicad_pcb"
```

### 同日早一版的三板结果

**2026-12-19，Motor 极性修正和 Expansion 正面丝印。** 基于 `ed8a50161736b2f2af9b63ab9161f61372964cff` 和本机已保存的 Expansion 手工调整。表中 SHA-256 取统一为 LF 换行后的 PCB 内容。原有检查规则与排除项保持不变。

| 工程 | PCB SHA-256 前 12 位 | ERC 报项 | DRC 错误 | DRC 警告 | 未连接 | 一致性报项 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [Core B1](../Hardware/CoralC5-Core/README.md) | `943e1529ed8f` | 0 | 0 | 0 | 0 | 0 |
| [Expansion B4-S](../Hardware/CoralC5-Expansion/README.md) | `fd771f2fd456` | 0 | 0 | 0 | 0 | 0 |
| [Motor M2.8P2](../Hardware/CoralC5-Motor/README.md) | `b580cfe18b68` | 0 | 0 | 0 | 0 | 0 |

使用 Git 2.45.1.windows.1 按[独立副本检查步骤](../Hardware/Shared/design_tools/README.md#准备独立副本)导出基线并覆盖本次设计改动。KiCad CLI 10.0.8 对三板分别执行 `sch export netlist --format kicadxml`、`sch erc` 和 `pcb drc --all-track-errors --schematic-parity --severity-all --exit-code-violations`，再加 `--refill-zones` 复查。两轮结果相同，退出码均为 0。写回后对 Motor 和 Expansion 原文件重复检查，结果一致。

### Motor 修正范围

- [J1 供电](../Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)已改为 2 脚经 F1 接入、1 脚接地。原生网表对比 542 个引脚，只有 J1 两脚改变。J1、F1 未移动。顶层 BAT+ 铜区改为从上脚绕过下脚接入 F1，优先级调至 3，铜区间距仍为 0.5 mm。移开挡路的 2 个地过孔。临时执行 `pcb export gerbers` 和 `pcb export drill --format excellon --excellon-separate-th`，复核 J1、F1 的网络标记与孔位。KiCad 自带 Python 3.11.5 的 `pcbnew.BOARD.BuildConnectivity()` 检查确认 BAT+ 只连 J1.2、F1.1，184 个网络均无断开的焊盘、线段或过孔。
- 清除 16 处器件装配边界重叠。15 个阻容中仅 C19 位移超过 0.5 mm，约为 1.66 mm。原有 753 段走线中 715 段不变，34 段调整端点，4 段并入相邻走线。878 个过孔均保留。J14 的 51 号固定焊盘沿用 Expansion 的避孔缺口，与直径 1.2 mm 定位孔的间距由 0.05 mm 增至 0.33 mm，原规则为 0.25 mm。对照 Gerber 和钻孔坐标，铜、阻焊开窗和锡膏开窗距孔边均为 0.33 mm。几何比较使用 Python 3.12.16 和 Shapely 2.2.0。
- 修正 J1 越界丝印和 C13 丝印压焊盘。TFT 安装孔保留 H1、H2，另四个原本重号的 M3 安装孔改为仅限 PCB 的 H3～H6，孔位与钻径未变。用 KiCad 自带 Python 执行 [Motor 检查脚本](../Hardware/Shared/design_tools/README.md#核对接口资源和-pcb-关联)，功能引脚 320/320、模型 311/311、原理图与 PCB 的 142 个位号关联均通过。
- `verify_schematic.py` 仍返回 1，953/957 通过。四个差异分别为旧版 J1 正负极网表、Core 的 `02_Power_USB.kicad_sch` 哈希、Motor PCB 哈希，以及旧脚本预期 J1 缺少模型。当前 140 个电气封装均绑定模型。保留原脚本及历史基线。

### Expansion 正面标识

已保存的手动布线版哈希前缀为 `a7c991a101eb`。仅在 J3 右侧加入 [LOGO1](../Hardware/Shared/branding/README.md)，不含焊盘。剔除新增对象后，文件与手动版逐字节一致。原有 200 个封装、1,601 段走线、296 个过孔和 7 个铜区对象均保持不变。顶层丝印 Gerber 含 LOGO1。核对 [76 脚排针表](../Hardware/CoralC5-Expansion/docs/header_pinout.csv)，68 根信号仍有连续的顶层通路。`pcbnew` 检查 224 个网络，无断开的焊盘、线段或过孔。

### 投板和上电前

- **Motor** 新旧板需分别[核对 J1 和线束极性](../Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)，核清前不要接电。未做带载、温升或实车测试。
- **Core** 的 C7 仍标 2.2 µF / 6.3 V。按 [DS15137 Rev 3 第 5.1.6 节](../Hardware/Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf)复核实购物料，要求额定电压至少 10 V，3 MHz 时 ESR 小于 20 mΩ。
- **Expansion** 请核对 [U31 的 PW0008A 封装、C98 薄膜电容和时钟测试步骤](../Hardware/CoralC5-Expansion/docs/ethernet-50mhz.md)。U21 裸露焊盘的分窗和盖油、[U4 中心过孔与阻焊桥、CN13 和 U20 焊盘](#三处本地封装调整)需交板厂和装配厂复核。[双级电源](../Hardware/CoralC5-Expansion/docs/LMR14050.md#选值与试验边界)的负载、发热、纹波和反灌属于待测项目。尚未验证 Core 插合、时钟起振、信号完整性或整板功能。

## 2026-12-19 较早的三板复查

以下记录对应 J1 修正和 Logo 添加前的版本。当前结果见[三板复查](#三板复查)。

**2026-12-19**，以 `f5ca5dd937d5492d390881a93baf80d5c73c0d66` 加已保存的 Expansion 合并、布线和缝合孔改动为基线。用 Git 2.45.1.windows.1 导出暂存区，在隔离目录中复核。Core、Motor 的设计文件和固件源码与基线一致。下表将 DRC 违规、未连接和原理图一致性分开统计。

| 工程 | PCB SHA-256 前 12 位 | ERC 报项 | DRC 错误 | DRC 警告 | 未连接 | 一致性警告 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [Core B1](../Hardware/CoralC5-Core/README.md) | `943e1529ed8f` | 0 | 0 | 0 | 0 | 0 |
| [Expansion B4-S](../Hardware/CoralC5-Expansion/README.md) | `c9e3f81d4b1a` | 0 | 0 | 0 | 0 | 0 |
| [Motor M2.8P2](../Hardware/CoralC5-Motor/README.md) | `b8fd7e8ebcf3` | 0 | 17 | 6 | 0 | 6 |

KiCad CLI 10.0.8 导出三份 XML 网表并检查共 26 页原理图。三个 ERC 均返回 0。读取已保存铜区及加 `--refill-zones` 重填铜区，两轮 DRC 结果一致。Core 和 Expansion 返回 0，Motor 返回 5。见[独立副本与检查命令](../Hardware/Shared/design_tools/README.md#准备独立副本)。没有调整规则或新增排除项。Expansion 的本机文件哈希前缀 `88ad841a89d3` 与表内不同，已逐字节确认差异仅为 Git 将 CRLF 规范化为 LF。

- **当时的 Motor 暂勿接电。** 先核清 [J1 输入极性](../Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)。16 处器件外框重叠，J14 的 51 号固定焊盘到定位孔间距为 0.05 mm，规则要求 0.25 mm。另有 4 处丝印压铜、2 处丝印靠近板边。5 个封装使用 H1，引起 4 个重复警告和 2 个值或封装不匹配警告。

### 接口、辅助检查和固件

- 以 Python 3.12.16 和 Shapely 2.2.0 对照 XML 网表、焊盘及[两份接口表](../Hardware/Shared/interface.md)。核对 98 个触点，含 84 个 GPIO、NRST、VREF_MCU 对应的 86 个 LQFP100 引脚，脚号与 DS15137 表 13 相符。Expansion 的 771 个编号触点与网表一致。CN7、CN10 共 76 脚的网络与坐标相符，68 根信号均有连续顶层通路。200 个封装都在正面，除 TP9 裸测试点外，199 个封装的模型路径均可解析。
- 用 KiCad 自带 Python 3.11.5 执行 [Motor 四项检查](../Hardware/Shared/design_tools/README.md#核对接口资源和-pcb-关联)。引脚 320/320、模型 311/311 通过。原理图资源检查 953/957 通过，失败项涉及两项旧哈希、J1 模型预期和 UUID 关联。PCB 关联检查另报 4 个 H1 缺少原理图路径，已匹配封装没有焊盘网络差异。两项失败脚本均返回 1，详见[合并时的问题清单](#motor-m28p2)。
- 按[固件编译步骤](../Firmware/README.md#编译)使用 CMake 4.3.1、Ninja 1.13.2、Arm GNU GCC 14.3.1，Debug 配置与 17 步构建均成功，生成 ELF、HEX 和 6,176 字节的 BIN。没有烧录或上电测试。[历史实板记录](../Firmware/README.md#2026-11-05-userled-示例验证)仅对应当时的固件。

## 2026-12-19 Expansion B4-S 增加地缝合孔

基于 `f5ca5dd937d5492d390881a93baf80d5c73c0d66` 及合并后保存的手工修改，含 X4、X5、C96、C97、CANL 和电源走线调整。主板 PCB 的 SHA-256 前 12 位由 `e923d8e1bae3` 变为 `88ad841a89d3`。见[缝合孔分布](../Hardware/CoralC5-Expansion/docs/layout-b4s/stitching.png)、[实际走线](../Hardware/CoralC5-Expansion/docs/layout-b4s/traces.png)和[双面地铜](../Hardware/CoralC5-Expansion/docs/layout-b4s/ground.png)。

- 新增 56 个外径 0.50 mm、钻孔 0.20 mm 的 GND 通孔，以板边、接口附近和较大连续地铜为主。右侧一列沿板边以 8 mm 间隔排列。保留天线、电感及卡座禁布区。J14 中部两层地铜重叠较少，保留现有信号通道。
- 200 个封装和原有 238 个过孔均未移动，所有原有铜线形状不变。输入文件有 1 项 CANL 线段末端悬空警告。将原竖线在支路交点拆为两段，长度与线宽保持不变，线段总数由 1,586 增至 1,587。规则和排除项未修改。
- PCB 现有 294 个过孔。KiCad 连通图确认 138 个地过孔和 153 个地焊盘对象均在同一地网中。顶层 34 块、底层 9 块地铜均与地网相连。56 个新增孔的完整孔环均落在两层已填充的地铜上。复核临时 Gerber 和 Excellon，新增孔全部匹配，新增孔环距最近阻焊或锡膏开窗约 0.378 mm。
- 用 KiCad CLI 10.0.8 执行[主工程复查命令](#主工程复查命令)中的 ERC、两种 DRC、Gerber 与钻孔导出。补充核对使用 Python 3.12.16、Shapely 2.2.0 以及 KiCad 自带 Python 3.11.5 的 pcbnew。写回后 ERC 为 0，直接读取和重新铺铜两次 DRC 的违规、未连接、原理图一致性差异均为 0。未实测 EMI 或温升，仍需核对[封装与工艺](#三处本地封装调整)。

## 2026-12-19 Expansion B4-S 主板合并与双层布线

基于 `f5ca5dd937d5492d390881a93baf80d5c73c0d66` 加本机已保存的 X4、电源与布线改动。原主板和 Modules 的 PCB 文件 SHA-256 前 12 位分别为 `067371ad8d0e`、`603085081c61`。合并当时的[主板](../Hardware/CoralC5-Expansion/README.md)为 `6b7fe2e763cc`，后续改动见[缝合孔记录](#2026-12-19-expansion-b4-s-增加地缝合孔)。[走线图](../Hardware/CoralC5-Expansion/docs/layout-b4s/traces.png)隐藏大面积地铜，[双层地铜图](../Hardware/CoralC5-Expansion/docs/layout-b4s/ground.png)从相同方向展示两层。

| 检查项 | 合并前主板 | 合并前 Modules | 合并完成 |
| --- | ---: | ---: | ---: |
| 封装 / 唯一编号触点 | 196 / 763 | 200 / 771 | 200 / 771 |
| 走线段 / 过孔 | 35 / 0 | 1,462 / 150 | 1,582 / 239 |
| DRC 违规 / 未连接 | 8 / 499 | 8 / 74 | 0 / 0 |
| ERC / 原理图一致性差异 | 0 / 0 | 0 / 0 | 0 / 0 |

- 以 Modules 的 12 页原理图、PCB 和排针表为基准，保留 R140～R143。逐项比较 KiCad XML 网表，771 个触点的网络、引脚功能和电气类型一致。200 个封装的坐标、角度、安装面，正面丝印、板框及 DC_IN、DC_PROT 铜区边界和优先级均保留。199 个封装的模型均能在主工程内解析，TP9 为裸测试焊盘。
- 对照 [Core 触点表](../Hardware/Shared/interface.csv)、J13、U1、J14 和[底板排针表](../Hardware/CoralC5-Expansion/docs/header_pinout.csv)复核 98 个触点及 76 个排针脚的网络与共用信号。A6 在底板空接，A13、A14、B45、B46 保留空接。A47、B47 接 `VDD_MCU`，A48、B48 接 `CORE_5V`。68 根引出信号均可沿顶层铜箔从 J14 直达 CN7、CN10。
- 已补齐双级降压、切换控制、网口供电、X4 和 GND。KiCad 重新构建连通图，224 个有名网络中 201 个有多个焊盘。逐网检查 789 个有网络的焊盘对象、全部走线及过孔，均与该网首个焊盘相通。GND 含 153 个焊盘对象、6 段走线和 83 个过孔，构成一个连通组。顶层 36 块、底层 9 块地铜均接到地焊盘、地线或地过孔。其余 156 个过孔用于信号或电源。
- KiCad CLI 10.0.8 对磁盘上已填充的铜区及重新填充后分别检查。仅复制主工程和本地库到隔离目录，再次填充、保存并重开，两次 DRC 及独立 ERC 也均为零项。设计规则与原副本一致，DRC 排除列表为空。项目既有的五类忽略项仍按原配置处理，包括缺少封装外框、走线端点不在过孔中心、调长几何、封装过滤器及封装类型匹配。未通过放宽间距或增加排除项消除报项。

### 三处本地封装调整

| 位号 | 调整与待核项 |
| --- | --- |
| [CN13](../Hardware/CoralC5-Expansion/DevBoard.pretty/USB4105_16P_GND_Relief.kicad_mod) | 参照 [GCT USB4105](https://gct.co/connector/usb4105)。原四处孔边距 0.233 mm，小于 0.25 mm。固定孔不动，四个端部 GND 焊盘沿局部 Y 轴由 −3.68 移至 −3.71 mm，尺寸不变，几何净距约 0.262 mm。装配前确认接地脚搭接量。 |
| [U20](../Hardware/CoralC5-Expansion/DevBoard.pretty/STEF05S_TSOT23_8_P0.65_Land0.44.kicad_mod) | 参照 [ST STEF05S 表 8](https://www.st.com/resource/en/datasheet/stef05s.pdf#page=18)。节距 0.65 mm，焊盘长度 1.325 mm，宽度由 0.50 改为 0.44 mm。相邻净距从 0.15 增至 0.21 mm，原间距规则为 0.20 mm。 |
| [U4](../Hardware/CoralC5-Expansion/DevBoard.pretty/LAN8742A_VQFN24_4x4_EP2.6_MaskWeb.kicad_mod) | 参照 [LAN8742A 封装与散热说明](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/DS_LAN8742_00001989A.pdf#page=118)。EP25 保持 2.60 × 2.60 mm 外廓，四个同号 1.20 × 1.20 mm 焊接区在内角倒角 0.30 mm，留 0.20 mm 阻焊桥。四个 1.02 × 1.02 mm 锡膏窗避开中心。四段 0.46 mm 地线连接中心的 0.50 / 0.20 mm 通孔。孔位在芯片腹下，处于阻焊覆盖区。 |

以上是本项目的封装调整。全板按两面盖油设置，未指定填孔盖铜。另从临时 Gerber 读取顶层 795 个阻焊开窗、底层 148 个阻焊开窗和 653 个顶层锡膏开窗。Excellon 的 234 个 0.20 mm 和 5 个 0.30 mm 过孔与 PCB 一致。全板孔环至最近开窗约 0.100 mm，孔壁约 0.250 mm。U4 中心孔环到阻焊和锡膏开窗的净距分别约 0.104、0.168 mm。

**投板前请板厂确认 U4 中心过孔的双面盖油、阻焊对位和最小阻焊桥，装配厂确认钢网与散热焊盘。** 以上是静态结果。高速回流、阻抗、热性能、压降、切换反灌、晶振起振及外设功能均未实测，供电步骤见[电源验证](../Hardware/CoralC5-Expansion/docs/LMR14050.md#选值与试验边界)。

### 主工程复查命令

在仓库根目录使用 PowerShell。以下命令将输出写入新建的临时目录，主工程无需保存。临时 Gerber 仅用于核对铜层、开窗和孔位，未包含丝印，不作投板包。交叉核对另用 Python 3.12.16、Shapely 2.2.0 和 KiCad 自带的 Python 3.11.5 / pcbnew 读取焊盘、铜区和连通图。

```powershell
$cli = "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe"
$board = "Hardware/CoralC5-Expansion/CoralC5-Expansion"
$dir = New-Item -ItemType Directory -Path (Join-Path $env:TEMP ("CoralC5-" + [guid]::NewGuid()))
& $cli version
Get-FileHash "$board.kicad_pcb" -Algorithm SHA256
& $cli sch export netlist --format kicadxml -o "$dir/main.xml" "$board.kicad_sch"
& $cli sch erc --format json --severity-all --exit-code-violations -o "$dir/erc.json" "$board.kicad_sch"
& $cli pcb drc --schematic-parity --severity-all --all-track-errors --format json --exit-code-violations -o "$dir/drc.json" "$board.kicad_pcb"
& $cli pcb drc --schematic-parity --severity-all --all-track-errors --format json --exit-code-violations --refill-zones -o "$dir/drc-refill.json" "$board.kicad_pcb"
$cam = New-Item -ItemType Directory -Path "$dir/cam-audit"
& $cli pcb export gerbers --layers "F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,Edge.Cuts" --no-protel-ext --check-zones --precision 6 --output "$cam/" "$board.kicad_pcb"
& $cli pcb export drill --format excellon --excellon-units mm --excellon-separate-th --generate-tenting --output "$cam/" "$board.kicad_pcb"
```

## 历史验证记录

以下记录按各自日期和文件哈希保留。Modules 目录已从项目移除，原有双工程命令只适用于对应的历史版本。[合并前的说明与图片](../Hardware/CoralC5-Expansion/docs/modules-history/README.md)供追溯。

## 2026-12-19 Expansion B4-S 双级电源改版

源提交为 `f5ca5dd937d5492d390881a93baf80d5c73c0d66`。输入包含下节的 X4 换型及已保存的手工改动。KiCad 10.0.8、Python 3.12.16 和 KiCad 自带 Python 3.11.5 复核。详见[电源接线与备料](../Hardware/CoralC5-Expansion/docs/LMR14050.md)。**未完成布线，禁止投板。**

| 项目 | 主板 | Modules 副本 |
| --- | ---: | ---: |
| PCB SHA-256 前 12 位，改前 → 改后 | `750a463696ed` → `067371ad8d0e` | `6677162fbf9e` → `603085081c61` |
| 封装 / 唯一编号触点 | 196 / 763 | 200 / 771 |
| 走线段 / 过孔 | 35 / 0 | 1,462 / 150 |
| ERC / 原理图一致性报项 | 0 / 0 | 0 / 0 |
| DRC 错误 / 警告 | 8 / 0 | 8 / 0 |
| 未连接，改前 → 改后 | 480 → 499 | 37 → 74 |

- 两套原理图只改第 3 页，并扩充共用符号、封装和模型。两块 PCB 都是双层，板框从 82 × 82 mm 扩至 90 × 82 mm，右边界从 X=192 改为 X=200 mm。196 个共用器件的位置、角度和封装一致。副本另有 R140～R143。逐脚比对 XML、PCB 与 TI 第 4 节，电源页网络一致，原有其余位号的网络映射不变。
- 两板各随原开关管组合平移或旋转 16 段既有线，层、宽、长度及网络不变。主板另保留 19 段原位线，撤下不再适用的 45 段。副本另保留 1,446 段原位线，撤下 78 段及 8 个旧电源和控制过孔。未新增走线或过孔。主板原 DC_SEL 悬空段已撤下，D5 控制线仍待接。
- DC_IN、DC_PROT 两个铜区随直流组件平移。DC_IN 的填充优先级调到 1，与 DC_PROT 相同，避免副本的顶层 GND 分割输入铜区。副本保留双面地铜，两个电感下方的禁铺、禁过孔区已移至新焊盘间。用 `pcbnew` 的 `GetConnectedItems` 核对 J2.1 到 D4.2、D4.1 到 Q2.2 和 R134.1 的连通性，并确认副本 C107.1 至 JP4.1 连通。重填前后复查保存结果，报项数相同。
- 通过 `pcb export pdf` 复核 9 脚铜面、阻焊和锡膏开窗，顶视渲染检查封装方向。对比改动前后的对象标识，没有新增重复标识。两板原有 X4 的 MPN 与 LCSC 隐藏字段各自共用一个 UUID，本次保持 X4 不变。
- 两板各保留 U20 焊盘间距 0.150 mm（规则 0.200 mm）及 CN13 孔铜间距 0.233 mm（规则 0.250 mm）各 4 项。未修改规则或排除项。副本的 74 项未连接含电源与控制 40、GND 29、X4 支路 5。未做上电、负载阶跃、散热、EMI 或装配实测。

在仓库根目录用以下 PowerShell 命令复查。输出写入临时目录。ERC 返回 0，DRC 因上述报项返回 5。

```powershell
$cli = "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe"
& $cli version
foreach ($name in "CoralC5-Expansion", "CoralC5-Expansion-Modules") {
    $p = "Hardware/$name/$name"
    $out = "$env:TEMP/$name-LMR14050"
    & $cli sch erc --format json --severity-all --exit-code-violations -o "$out-erc.json" "$p.kicad_sch"
    & $cli sch export netlist --format kicadxml -o "$out.xml" "$p.kicad_sch"
    & $cli sch export pdf -o "$out.pdf" "$p.kicad_sch"
    & $cli pcb export pdf --layers "F.Cu,F.Mask,F.Paste" --mode-multipage -o "$out-lands.pdf" "$p.kicad_pcb"
    & $cli pcb render --side top --quality high --width 1930 --height 1680 --zoom 0.98 --background opaque -o "$out.png" "$p.kicad_pcb"
    & $cli pcb drc --format json --schematic-parity --refill-zones --severity-all --exit-code-violations -o "$out-drc.json" "$p.kicad_pcb"
}
```

## 2026-12-19 Expansion B4-S 更换 X4

以下为电源改版前的记录，最新结果见[本页顶部](#验证与待办)。

基于 `f5ca5dd937d5492d390881a93baf80d5c73c0d66` 和已保存的副本手工修改。输入 PCB 的本机 SHA-256 前 12 位为主板 `fd52da907cf0`、副本 `d50c94712da8`。两板的[以太网晶振](../Hardware/CoralC5-Expansion/README.md#x4-以太网晶振)换为 3225，配套修改 C66、C68，新增 R144。**两板仍不可投板。**

| 工程 | 封装 | 走线段 / 过孔 | ERC / 一致性 | DRC 错误 / 警告 | 未连接，改前 → 改后 |
| --- | --- | --- | --- | --- | --- |
| [主板](../Hardware/CoralC5-Expansion/) | 185 | 80 / 0 | 0 / 0 | 8 / 1 | 479 → 480 |
| [布线副本](../Hardware/CoralC5-Expansion/docs/modules-history/README.md) | 189 | 1,540 / 158 | 0 / 0 | 8 / 0 | 36 → 37 |

- 两板和项目库的 X4 均改为 R0.25 mm 圆角矩形焊盘。用 `kicad-cli pcb export pdf --layers F.Cu,F.Mask,F.Paste --mode-multipage` 核对主板铜层、阻焊层和锡膏层，横向净距 1.00 mm，纵向 0.80 mm。用 KiCad 10.0.8 的 `pcbnew` 比对两板调整圆角前后的焊盘、走线和过孔连通关系，结果一致。
- KiCad CLI 10.0.8 在独立副本执行下节的 `sch export netlist`、`sch erc` 和 `pcb drc --refill-zones --schematic-parity`。ERC 返回 0，DRC 返回 5。两板原有 U20、CN13 间距错误和主板 DC_SEL 警告未变。副本已刷新地铜填充缓存，不重填时复查结果相同。
- Python 3.12.16 逐脚比对 XML 和 PCB，主板 735、副本 743 个唯一编号触点均一致。逐项核对原有走线、过孔、铜区边界和规则，未发生变化。参考板的 37 项未连接中有 32 项 GND，另 5 项为留空的晶振信号连接。两板均未实测起振或时钟精度。

## 2026-12-18 Expansion B4-S 压缩布局与正面丝印

这是 X4 换型前的记录，最新结果见[本页顶部](#验证与待办)。

基于 `f3f5cb329f9906914fd28f5cc03797f292daf68d` 和本机已保存的改动。以下为 KiCad CLI 10.0.8 和 Python 3.12.16 的静态检查。主板与参考板的板框均为 82 × 82 mm，双层。**两板均不可直接投板。**

| 工程 | PCB 输入 → 输出 SHA-256 前 12 位 | 封装 | 走线段 / 过孔 | ERC / 一致性 | DRC 错误 / 警告 | 未连接 |
| --- | --- | --- | --- | --- | --- | --- |
| [主板](../Hardware/CoralC5-Expansion/README.md) | `40f380f88a2e` → `fd52da907cf0` | 184 | 80 / 0 | 0 / 0 | 8 / 1 | 479 |
| [布线副本](../Hardware/CoralC5-Expansion/docs/modules-history/README.md) | `93bece9fe512` → `4038a5fc17ee` | 188 | 1,548 / 158 | 0 / 0 | 8 / 0 | 32，均为 GND |

表中哈希取自本机文件。按 [Git 属性](../.gitattributes) 将 CRLF 统一为 LF 后，主板和布线副本的 PCB 文件 SHA-256 前 12 位分别为 `ac5870374398` 和 `1fe614d2e185`。可用 Git 2.45.1.windows.1 的 `git checkout-index --all --prefix=<临时目录>/` 导出暂存内容，在导出的根目录复查。

- 对照两份原理图导出网表和 PCB 逐脚核对，主板 733、副本 741 个唯一编号触点均相符。Core J13 的 98 个触点与[接口表](../Hardware/Shared/interface.csv)一致。其中 86 个有 MCU 引脚号的触点与 [DS15137 Rev 3](../Hardware/Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf) LQFP100 列及 U1 焊盘一致。主板 J14.A45 留空，参考板用于 PA15。
- 184 个共用器件坐标和朝向逐一相符。CN7、CN10 的 76 个针脚只更新排针表坐标。对每个信号合并同网顶层线段的铜面，副本 68 条引出路径均在 F.Cu 连续覆盖 J14 与排针焊盘中心。两板均在正反面标注 14 组接口的 118 个脚位。JP2、JP4、JP6、JP7 和 CN22 的焊盘网络保留。
- SW6 改为 Motor 使用的三脚开关，新增共阴极 D5。主板 80 段线的标识、网络、层、线宽和长度均与原手绘段相符。拆除通往旧开关的 6 段线，未布新线，DC_SEL 留下 1 项末端悬空警告。副本保留这 80 段及两块电源铜区，重新整理其余走线。副本只有双面地铜，无独立地线或地孔。[地网图](../Hardware/CoralC5-Expansion/docs/modules-history/ground.png)中仍有 33 个连通组。未在焊盘内布孔。
- 两板各有 U20 焊盘间距 4 项（0.150 mm，规则 0.200 mm）、CN13 定位孔到铜间距 4 项（0.233 mm，规则 0.250 mm）。未放宽规则或添加排除项。需根据实物及板厂工艺复核封装，补全回流并再做 DRC。未做实物插拔、上电、温升、阻抗、时序或固件验证。
- 复查暂存内容时，两板已放置封装的 3D 模型引用均能在仓库中解析。若在副本中从库重新载入封装，31 个共用封装文件的模型前缀会相对于副本目录解析，需保留[现有模型路径](../Hardware/CoralC5-Expansion/docs/modules-history/README.md)。两份总览标题及 CN4 描述中的旧版字样见 [CN4 说明](../Hardware/CoralC5-Expansion/README.md#cn4-调试口)。
- 在仓库根目录用以下 PowerShell 命令复核原生检查。ERC 退出码为 0，DRC 为 5。网表、坐标和铜面比对为本次独立静态核对。

```powershell
$cli = "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe"
& $cli version
foreach ($n in "CoralC5-Core", "CoralC5-Expansion", "CoralC5-Expansion-Modules") {
    $b = "Hardware/$n/$n"
    & $cli sch export netlist --format kicadxml -o "$env:TEMP/$n.xml" "$b.kicad_sch"
    if ($n -eq "CoralC5-Core") { continue }
    & $cli sch erc --format json --exit-code-violations -o "$env:TEMP/$n-erc.json" "$b.kicad_sch"
    & $cli pcb drc --refill-zones --schematic-parity --format json --exit-code-violations -o "$env:TEMP/$n-drc.json" "$b.kicad_pcb"
}
```

## 2026-12-18 Expansion B4 核心板直插

此节为 B4-S 之前的记录，当前结果见[本页顶部](#验证与待办)。

源提交 `f3f5cb329f9906914fd28f5cc03797f292daf68d` 及本机已保存的手工改动。两工程均使用 Core J13 对 J14，左右保留 CN7、CN10。其余外设沿各自的原网表接入，不能交叉使用固件引脚定义。以下为 KiCad CLI 10.0.8、Python 3.12.16 的静态检查，未试插或上电。

| 工程 | PCB 输入 → 输出 SHA-256 前 12 位 | 走线段 / 过孔 | ERC / 一致性 | DRC 错误 / 警告 | 未连接 |
| --- | --- | --- | --- | --- | --- |
| [主板](../Hardware/CoralC5-Expansion/) | `93844ccd5764` → `40f380f88a2e` | 86 / 0 | 0 / 0 | 10 / 16 | 478 |
| [布线副本](../Hardware/CoralC5-Expansion/docs/modules-history/README.md) | `f2cb0617dd2f` → `93bece9fe512` | 1,652 / 180 | 0 / 0 | 8 / 0 | 25，均为地 |

- 按 Core 导出网表、实际 J13 焊盘与[共享表](../Hardware/Shared/interface.csv)检查 98 个触点。按 [DS15137 Rev 3](../Hardware/Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf) 的 LQFP100 列核对其中 86 个有 MCU 脚号的触点。主板 733、副本 741 个唯一编号焊盘与各自导出网表相符。A6 和四个空位不接，主板 A45 留空，副本 A45 接 PA15。
- 对比线路与铜区对象，主板 86 段走线、两块电源铜区保持原样。副本保留原电源组与手工调整的 60 段线。对每个信号合并同网顶层线段的铜面，68 条路径均由同一连续铜面覆盖排针和 J14 对应焊盘中心。地网另行检查，未打地孔。
- 两份工程各有 U20 间距 4 项、CN13 孔距 4 项。主板另外缺板框、C18 与 C20 装配边界重叠，16 个警告为丝印重叠。未更改规则或排除。双面铺地后仍须处理回流、核对 J14 定位与整机干涉、验证供电与高速信号。禁止据此投板。

在仓库根目录用 PowerShell 复查，ERC 应返回 0，DRC 仍返回非零。

```powershell
$cli = "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe"
& $cli version
foreach ($n in "CoralC5-Core", "CoralC5-Expansion", "CoralC5-Expansion-Modules") {
    $b = "Hardware/$n/$n"
    & $cli sch export netlist --format kicadxml -o "$env:TEMP/$n.xml" "$b.kicad_sch"
    if ($n -eq "CoralC5-Core") { continue }
    & $cli sch erc --format json --exit-code-violations -o "$env:TEMP/$n-erc.json" "$b.kicad_sch"
    & $cli pcb drc --refill-zones --schematic-parity --format json --exit-code-violations -o "$env:TEMP/$n-drc.json" "$b.kicad_pcb"
}
```

## 2026-12-14 Expansion B3-M 四针 SWD

源提交 `3edd21299fc7f0002f64267bffde78427fa2dc79` 加本机手动工作区。主板在前次布局同步后已有手调和电源布线。按[转接板四针线序](../Hardware/CoralC5-Expansion/README.md#cn4-调试口)更换两份工程的 CN4，原 R133 支路随旧接口撤下。KiCad CLI 10.0.8、Python 3.12.16、Node.js 24.22.3。检查命令同下节，另用 `kicad-cli sch export svg` 和 `kicad-cli pcb export svg` 检视总览、第 7、9 页和 CN4 区域。

| PCB | 本机文件 SHA-256 前 12 位，改前 → 改后 | 线段 / 过孔 | DRC 错误 / 警告 | 报告列出的未连接项 |
| --- | --- | --- | --- | --- |
| [主板](../Hardware/CoralC5-Expansion/) | `a49b495e5ddf` → `43aaffc7ec03` | 72 / 0 | 10 / 16 | 499，报告上限 |
| [模块副本](../Hardware/CoralC5-Expansion/docs/modules-history/README.md) | `ac92ff46ac6f` → `755ef41d9f3e` | 1009 / 91 | 9 / 0 | 322 |

- 两份工程回读 ERC、原理图与 PCB 一致性均为 0 项。XML 网表相同，814 个唯一端点和 829 个带网焊盘逐一核对，包含同号焊盘。CN4 首末孔中心距 7.50 mm，1 脚接 JP5.2，数据及时钟分别与 U1.72、U1.76 同网，4 脚接地。板载 SW2 与 U1.14 仍同网。
- 每板保留 210 个其他封装的全部属性及其 810 个端点，主板 72 段线和 2 处铜区不变。副本仅移除原 CN4 两复位脚间一段线。按手调后主板刷新[108 针坐标](../Hardware/CoralC5-Expansion/docs/header_pinout.csv)和调试复用说明。参考图均按副本出图。
- 两板 DRC 均返回 5，前后违规类型与对象一致。共有 U20 铜间距 4 项、CN13 孔间距 4 项及缺少板框 1 项。主板另有 C18 与 C20 封装边界重叠和 16 项丝印重叠警告。未加排除项，未实测插合、通断或下载，禁止投板。

## 2026-12-14 Expansion B3-M 两档开关与布局同步

源提交 `3edd21299fc7f0002f64267bffde78427fa2dc79`。基线取自本机手动工作区。[主板](../Hardware/CoralC5-Expansion/)和[独立副本](../Hardware/CoralC5-Expansion/docs/modules-history/README.md)都使用 [MSK-1132-2H](../Hardware/CoralC5-Expansion/README.md#两档电源选择)。[12 张参考图](../Hardware/CoralC5-Expansion/docs/layout-msk/)的虚线只在图中存在。

| PCB | 修改前 SHA-256 前 12 位 | 修改后 SHA-256 前 12 位 | 线段 / 过孔 | 未连接报告项 |
| --- | --- | --- | --- | --- |
| 主板 | `4fa91fcd39fd` | `56c7a1159416` | 0 / 0 | 499，按报告列出，未作精确总数 |
| 副本 | `4984108b11c1` | `ac92ff46ac6f` | 1010 / 91 | 328 |

- KiCad CLI 10.0.8，Python 3.12.16，Node.js 24.22.3。两份原理图各 12 页，ERC 0 项。两份 XML 网表的 822 个引脚网络相同，原理图与对应 PCB 一致性问题 0 项。逐一核对 212 个封装与 849 个焊盘对象的位置、朝向、形状尺寸及网络。已更新[排针表](../Hardware/CoralC5-Expansion/docs/header_pinout.csv)的 108 个坐标。未改检查规则。
- DRC 均退出 5，与各自改前相同。U20 焊盘间距 4 项，CN13 孔间距 4 项，缺少板框 1 项。布局以副本为准，模块尚未互连。主板没有走线、过孔或铺铜。副本保留原信号布线，撤下旧开关相关 17 段铜线，不添加新铜线。SW6、J2、TP6 和 TP9 未绑定 3D 模型。未做实物校验、打样、带载测试或固件测试。

按工程目录分别运行，报告写到临时目录。

```powershell
$cli = "C:/Program Files/KiCad/10.0/bin/kicad-cli.exe"
$board = Split-Path (Get-Location).Path -Leaf
& $cli version
& $cli sch erc --format json --exit-code-violations -o "$env:TEMP/$board-erc.json" "$board.kicad_sch"
& $cli sch export netlist --format kicadxml -o "$env:TEMP/$board.xml" "$board.kicad_sch"
& $cli pcb drc --schematic-parity --refill-zones --format json --exit-code-violations -o "$env:TEMP/$board-drc.json" "$board.kicad_pcb"
```

## 2026-12-14 Expansion B3 排针与布局

本节为同步 MSK-1132-2H 前的对照记录。现行坐标和电源改动见上节。

源提交为 `3edd21299fc7f0002f64267bffde78427fa2dc79`。对照版本取自用户在 KiCad 中最新保存的工作区，包含已校正的 UNO 母座和手动平移的主控区。[当前 PCB](../Hardware/CoralC5-Expansion/CoralC5-Expansion.kicad_pcb) 的 LF 规范化 SHA-256 为 `109b58d84d86f08af9d4785f7d20547cc00fb05e6d751d0d1ceba9cbc4db2057`，[第 7 页](../Hardware/CoralC5-Expansion/07_Headers_Debug.kicad_sch) 为 `bda58bcb32d6154d2bc3fb215e8bcad6f510ea27c9196879f8cb2372ab754202`。

- **孔位。** Python 3.12.16 解析 [Arduino 原始 CAD](https://docs.arduino.cc/static/6bb7a3ca51ebee82a252f60c0b418787/A000066-cad-files.zip) 中的 `UNO-TH_Rev3e.brd`，以 A5 为相对原点，对应 UNO 的 32 孔。再按 CN8.6 对齐 [MB2310B 导入板](../Hardware/Source/MB2310B/kicad/MB2310.kicad_pcb)，六座 108 孔的最大相对偏差为 0.00004 mm。仅 CN7、CN10 平移，1 脚分别在 (173.125, 101.600) 和 (234.085, 101.600) mm。实物净高、干涉和插合待验证。
- **方向。** 将六座视作刚体，比较 0°、90°、180° 和 270°。用装配边界包围盒在中心 X 198～213、Y 110～130 mm 内按 0.05 mm 搜索，两个横放方向均未找到无重叠位置。原方向的可选针序交叉较少，保留 U1 的 45° 及其余模块手动布局。这是局部搜索，未证明全局最优。
- **电气。** 从原理图重新导出 XML，与 PCB 焊盘及 [DS15137 Rev 3 表 13、14](../Hardware/Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf) 交叉核对。53 个排针接点换网，其中 CN5、CN7、CN8、CN9、CN10 分别为 3、15、5、8、22 个。U1 和所有非排针器件的网络均未变。保留 206 个封装、829 个焊盘，六座均有本地模型。逐针核对[现行表](../Hardware/CoralC5-Expansion/docs/header_pinout.csv)，CN7、CN10 不再遵循 ST 信号顺序。无走线、过孔或铜区。
- **规则。** 修改前、候选版和写回回读的 ERC 均为 0 项。DRC 均返回 5，缺少板框 1 项，CN13 孔间距 4 项，U20 铜间距 4 项。违规对象与类型未变，0 警告，报告列出 499 项未连接，0 项原理图一致性问题。未调整规则或排除项。已检查第 7 页渲染及[五张布局图](../Hardware/CoralC5-Expansion/docs/layout-b3/)。

在独立副本的工程目录使用 KiCad CLI 10.0.8。下列路径为同一轮验证中各副本的示例输出名。

```powershell
$cli = 'C:/Program Files/KiCad/10.0/bin/kicad-cli.exe'
& $cli sch export netlist --format kicadxml -o ../main.xml CoralC5-Expansion.kicad_sch
& $cli sch erc --format json --exit-code-violations -o ../erc.json CoralC5-Expansion.kicad_sch
& $cli pcb drc --format json --exit-code-violations --schematic-parity --refill-zones -o ../board-check.json CoralC5-Expansion.kicad_pcb
& $cli sch export svg -o ../schematic-svg CoralC5-Expansion.kicad_sch
& $cli pcb export svg --mode-single --exclude-drawing-sheet -l F.Cu,F.Silkscreen,F.Courtyard -o ../top.svg CoralC5-Expansion.kicad_pcb
```

**区分两种交叉估算。** 图 05 取每个 GPIO 从 U1 到最近同网排针孔的直线，只统计线段内部相交。49 条主控引线从 215 对降至 92 对，其中 UNO 的 22 条从 81 对降至 37 对。在只校正孔距而沿用旧针序的中间版，49 条引线仍有 217 对交叉。图中省略复位、电源和板载外设支路，KiCad 显示的完整飞线会不同。

图 03 仅比较 UNO 的 22 个 GPIO 和复位。按 U1 脚号递增与插座左列向下、右列向上的先后关系计算逆序数。固定复位、A0～A5 在顶层，将 D0～1、D2～3、D4 至 D10 各单脚、D11～13 和 SDA/SCL 分为 11 组，枚举 2048 个分层方案。53 对单层逆序可拆为顶层 4 对、底层 7 对。这是出线顺序建议，尚未考虑走线障碍、过孔或参考面，也未做固件与上电测试。

## 2026-12-13 合并与复核

**当时的 Expansion B3 布局见[排针与布局](#2026-12-14-expansion-b3-排针与布局)，现版见[三板复查](#三板复查)。** 下表保留三板上传前检查，后文保留 Motor 合并时较早的 Expansion B1 记录。

### 上传前复核

2026-12-13，以 `18194b5c738f07a177965555dd8b7bfa8c1f93c7` 加待提交改动为输入。用 Git 2.45.1.windows.1 的 `git checkout-index --all --prefix=<临时目录>/` 导出暂存文件，在副本中按[检查步骤](../Hardware/Shared/design_tools/README.md)运行 KiCad CLI 10.0.8 网表导出、ERC 和带 `--schematic-parity --refill-zones` 的 DRC。三板网表和 ST 参考板网表均成功导出。检查未回写工程。

| 工程 | 原理图页数 | ERC 错误 / 警告 | DRC 错误 / 警告 | 未连接 | 一致性报项 | ERC / DRC 退出码 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Core B1 | 4 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 |
| Expansion B3 | 12 | 0 / 0 | 9 / 0 | 499 | 0 | 0 / 5 |
| Motor M2.8P2 | 10 | 0 / 0 | 17 / 6 | 0 | 6 | 0 / 5 |

在副本中按[固件指南](../Firmware/README.md#编译)运行配置和构建预设，CMake 4.3.1、Ninja 1.13.2、Arm GNU GCC 14.3.1 完成 17 步，生成 ELF、HEX 和 6176 字节的 BIN。没有烧录或上电验证。

Motor 的检查脚本使用 KiCad 随附 Python 3.11.5。首次执行 `verify_schematic.py` 时导出目录没有 Git 提交信息，读取 HEAD 失败。为该进程指定原仓库的 `GIT_DIR` 和临时副本的 `GIT_WORK_TREE` 后重试，957 项中 953 项通过。功能引脚和模型检查分别通过 320、311 项。PCB 关联仍有 4 个 H1 缺少路径。失败明细见 [Motor 记录](#motor-m28p2)。

### 合并时的输入与边界

**Motor J1 有输入极性勘误，核清实物前请勿接电。** 设计文件仍沿用来源版本，见[电源输入勘误](../Hardware/CoralC5-Motor/docs/interfaces.md#电源输入勘误)。三块板的 ERC、DRC 和固件构建均在本次工作区的临时副本中执行，未改动设计规则、添加排除项或回写检查产物。

| 输入 | 版本与范围 |
| --- | --- |
| 目标 | `stm32c5a3` 的 `18194b5c738f07a177965555dd8b7bfa8c1f93c7` 加当时未提交的工作区改动 |
| 来源 | `c5-car` 的 `ba8ea087e7d255df0258e283c185be90cc315fb4`，子目录 `Hardware/stm32c5a3/Hardware/CoralC5-Motor`，来源目录的 Git 状态干净 |
| 合并 | 来源 256 个受控文件中，236 个原本相同，15 个内容不同，5 个路径新增。同步后逐个计算 SHA-256，再按当前仓库改写 Markdown。未移入其他板卡、整车固件、编辑器状态和自动备份 |
| 设计变动 | 相对合并前的本地 Motor，更新 `05_Right_Motor.kicad_sch`、`10_Lichee_Interface.kicad_sch` 和 PCB。保留来源的手工布局、走线和 UUID。两边 `Shared/interface.csv` 内容相同 |
| PCB 指纹 | `331477e14b63084ced81a61b438d8dc929ef9729c21d6f1532b9593394dcfd09`，与来源的 [11 月 21 日快照](../Hardware/CoralC5-Motor/docs/handoff-2026-11-21/snapshot.json)相同 |

上表为工作区原始字节的哈希。按仓库 `.gitattributes` 以 LF 检出后，PCB 的 SHA-256 为 `b8fd7e8ebcf3401d88b009621a7a9a9b7c8549c78f4776ac81444362a6b63bcb`。比对来源时应使用相同的换行方式。合并当时 249 个非 Markdown 文件与来源逐字节相同。上传前将[历史网表](../Hardware/CoralC5-Motor/docs/baseline-2026-11-07-m28/live-netlist.xml)的 `source` 字段从本机绝对路径改为原理图文件名，网络和引脚保持不变。

### 原生检查（Motor 合并时）

工具为 Git 2.45.1.windows.1、PowerShell 7.6.9、KiCad CLI 10.0.6 和随附 Python 3.11.5。按[检查步骤](../Hardware/Shared/design_tools/README.md)逐板导出 KiCad XML 网表、执行 ERC，并在内存重填铜后进行含原理图一致性检查的 DRC。三次网表导出均返回 0。

| 工程 | 页数 | ERC 错误 / 警告 | DRC 错误 / 警告 | 未连接 | 一致性报项 | ERC / DRC 退出码 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Core B1 | 4 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 |
| Expansion B1 | 7 | 5 / 7 | 1 / 0 | 314 | 10 | 5 / 5 |
| Motor M2.8P2 | 10 | 0 / 0 | 17 / 6 | 0 | 6 | 0 / 5 |

### Motor M2.8P2

**优先复核输入极性、安装孔和器件间距。** PCB 的 146 个封装包括 140 个电气封装和 6 个孔。现有 753 段走线、878 个过孔，未连接项为零，仍不能据此放行制板。

- 16 个错误为器件外框重叠，例如 R16 与 C16、R16 与 R18。另 1 个错误是 J14 的 51 号固定焊盘与定位孔的铜到孔间距。
- 6 个 DRC 警告包括 2 个丝印距板边不足、4 个丝印压铜。
- 6 个一致性警告均涉及 H1。5 个封装共用 H1 位号，产生 4 个重复警告，另有值和封装各 1 个不匹配。应先区分四个板级孔和两个 TFT 孔，再人工核对关联。

| 脚本 | 当前结果 | 需要区分的内容 |
| --- | --- | --- |
| `verify_schematic.py` | 953 / 957 通过，退出 1 | Core 的 `02_Power_USB.kicad_sch`、Motor PCB 与规划基线哈希不同。旧检查预期 J1 缺模型，实际已绑定。另有 UUID 关联失败 |
| `verify_functional_pinout.py` | 320 / 320 通过，退出 0 | 39 路功能分配与两板新网表、ST 引脚资料相符。新生成的 [CSV](../Hardware/CoralC5-Motor/docs/functional-pinout.csv) 与仓库表逐行相符 |
| `verify_pcb_sync.py` | 退出 1 | 4 个 H1 缺少原理图路径，未匹配。按 UUID 预计新增 0，已匹配封装的焊盘网络差异为 0 |
| `verify_3d_models.py` | 311 / 311 通过，退出 0 | 140 个电气封装均绑定模型。未验证实物尺寸、干涉和插合 |

本次还用 Python 读取两板的原生 XML 和 PCB，按位号与焊盘号对照网络。Core 的 305 个、Motor 的 542 个唯一编号端点均相符。逐一检查 Core J13 和 Motor J14 的 98 个同号触点，再按[共享表](../Hardware/Shared/interface.csv)和[厂家表 13](../Hardware/Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf)核对 84 个 GPIO。39 路已分配功能分别核对 MCU、触点和外设端点，复用与 ADC 由脚本对照厂家表 14、表 13。此项是静态连接核对，未测实物线束。

[来源快照](../Hardware/CoralC5-Motor/docs/handoff-2026-11-21/snapshot.json)中 Core 的差异是 `03_MCU.kicad_sch`，本次使用本仓库 Core，失败项改为电源页。工具报告中的 11 月 8 日日期来自规划文件，不能作为本轮检查日期。

合并前本地另有 11 月 8 日 F8 修复记录。它会触发一次性回归检查，要求旧 PCB 只能改变关联路径，并读取被 Git 忽略的 `.history`。首次在无编辑器历史的副本中执行时缺文件，补入历史后该旧基线检查仍失败。已将原记录原样[归入对应基线](../Hardware/CoralC5-Motor/docs/baseline-2026-11-08-f8-association-71d22540/f8_association_repair.json)。当前检查使用来源原脚本，保留上表的关联失败。

目标仓库独有的旧工具 `tools/update_m28_metadata.py` 会根据上述记录阻止覆盖 M2.8 的历史 BOM。归档后同步补齐了它对新路径的判断。用 KiCad Python 3.11.5 在仅含脚本和一份记录的独立目录验证，分别把记录放在原路径和归档路径，运行 `python tools/update_m28_metadata.py` 及 `python -O tools/update_m28_metadata.py`。四次均按预期返回 1 并提示历史数据，未写文件。未对正式资料执行该工具。

### Expansion

最新板图核对见 [2026-12-14 四针 SWD](#2026-12-14-expansion-b3-m-四针-swd)。

#### 2026-12-13 B3 最小系统布局

按两块板的原生网表和焊盘匹配器件。以 U1 为基准，将 Core 的相对位置旋转 90°，迁移 18 个外围器件。根据实际封装微调 C5、C7、C8 的间距，按焊盘网络调整 SW2、SW5、R49 的朝向。保留 B3 的 48 MHz 晶体及负载电容。后续保存稿另调整了 CN5～CN10、R130～R132、SW5、R49 的位置或方向，网络不变。

上传前以 Python 3.12.16 对照布局稿和最终保存稿。按 LF 检出的 PCB SHA-256 为 `7bd311d3ccf68a9bfb0312808a667b53da187c40b076b8c2741fafca50d8435b`。板上有 206 个封装、829 个焊盘，无走线和过孔。DRC 仍报缺少板框 1 项、CN13 孔间距 4 项和 U20 铜间距 4 项。尚未验证机械配合、晶体起振和实板功能。

#### 同日早期 B3 主控晶体 X3

基线为 `18194b5c738f07a177965555dd8b7bfa8c1f93c7` 加最新手工布局，已包含此前调试座变更。PCB 原始字节 SHA-256 由 `fd87787df2bafbf09aa3478525cb3e077413668687e18d22763b4c4b958b4678` 变为 `4e20aa39361140f81dcfc0e002f455fb1e265bf6d2ef3f84e919cf46d9bf2e3c`。X3 采用[独立的 ECS-33B2 封装](../Hardware/CoralC5-Expansion/DevBoard.pretty/Crystal__ECS-33B2_3225-4Pin_3.2x2.5mm.kicad_mod)，C9 移到输出端附近。其余 204 个 PCB 器件保持原样。

使用 KiCad CLI 10.0.8 和 Python 3.12.16 在修改前、修改后及写回副本执行[下方检查命令](#调试座与晶体检查命令)。原理图 ERC 和板图一致性均为 0 报项，206 个位号、233 个网络、802 个唯一端点，所有端点网络和引脚类型不变。核对第 8 页及 PCB 局部图，X3.1 经 PH0 对应 U1.12，X3.3 经 PH1 对应 U1.13，2、4 脚接地。DRC 仍返回 5，修改前后均为缺板框 1 项、CN13 孔间距 4 项、U20 铜间距 4 项、0 警告和 499 个未连接项。未新增 X3、C8、C9 违规。尚未布线，[起振与电容取值](../Hardware/Shared/sources/README.md#expansion-b3)未实测。

#### 同日早期 B3 调试座与扩展排针同步

基线为 `18194b5c738f07a177965555dd8b7bfa8c1f93c7` 加用户保存的原理图与 PCB。保存稿的第 9 页仍为旧 20 针版本。按当时确认的十针线序合入调试改动，移除 CN11、CN12、J12、CN17，增加默认不装的 R133。CN22、JP4 及 LIN 线路保留。

| 检查项 | 结果 |
| --- | --- |
| 布局 | 除替换的 CN4 外，204 个保留器件的位置、旋转、板面和关联路径均未改变。新 CN4 保留原方向和 X 坐标，为避开 C80 的位号丝印，1 脚沿负 Y 移动 1 mm，位于 (161.525, 127.025) mm。R133 使用原 J12 区域 |
| 网络 | 206 个位号，233 个网络，802 个唯一端点。817 个带网络的实际焊盘逐一核对，含同号多焊盘。31 处既有名称的 `{slash}` 转义与 XML 的斜线按同义比较。U1 仅有 14 个随排针撤下而独立的引脚改为空接。CN4 的 3、4 脚同接 NRST，10 脚接地。2 脚默认经未装的 R133 与板上电源隔离 |
| 原生检查 | 写回后独立回读，ERC 无报项，PCB 与原理图一致性问题为 0。DRC 退出码 5，与用户保存稿逐项比较无新增违规。9 个错误包括缺少板框、CN13 的 4 处孔间距、U20 的 4 处铜间距。323 个警告包括 197 处丝印与开窗冲突和 126 处丝印重叠。仍有 499 个未连接项 |
| 范围 | 已检查总览和第 2、7、8、9 页的渲染、CN4 局部铜层、丝印与封装边界。没有执行布线、板框设计或实物测试。2.00 mm 间距和排线方向待实测。图签沿用早期原理图阶段的说明，板级状态以本条记录为准 |

##### 调试座与晶体检查命令

用 KiCad CLI 10.0.8、PowerShell 7.6.9 和 Python 3.12.16 分别在保存稿、修改稿和写回副本中验证。以下命令从各自的工程副本内运行，沿用工程规则和忽略项。

```powershell
$cli = 'C:/Program Files/KiCad/10.0/bin/kicad-cli.exe'
$sch = 'CoralC5-Expansion.kicad_sch'
$pcb = 'CoralC5-Expansion.kicad_pcb'
& $cli version
& $cli sch erc --format json --exit-code-violations -o ../erc.json $sch
& $cli sch export netlist --format kicadxml -o ../board.xml $sch
& $cli sch export pdf -o ../board.pdf $sch
& $cli pcb drc --format json --schematic-parity --exit-code-violations -o ../drc.json $pcb
& $cli pcb export svg -l F.Silkscreen,F.Cu,F.Courtyard --mode-single --exclude-drawing-sheet -o ../pcb-local.svg $pcb
```

PCB 原始字节 SHA-256 从 `247a45d3f1b607a1e7d8be187d3a6c4281cb86081fc4786129febe2ae3dd88b0` 变为 `3c9b86d62938e339eab95b9c92743a081a31975b2c9f16e3b8d543a18b2fc049`。12 份原理图按文件名排序、换行统一为 LF 后拼接的 SHA-256 为 `7fdf4927dcb1f122a653ca8e9ac6aa7c4ca0d0981d0a0dd5cd3a04aa552b614e`。

#### 同日早期 B3 十针调试口原理图

最新版本以 [CN4 针序表](../Hardware/CoralC5-Expansion/README.md#cn4-调试口)为准。基线为 `18194b5c738f07a177965555dd8b7bfa8c1f93c7` 加下方同日 B3 工作区。按文件名排序并将换行统一为 LF 后，12 份原理图拼接的 SHA-256 为 `c290f83f19dda19929cb2e1c0fd8d8758d33a4034425e472c75d9d9d82c91494`。

在独立副本内用 PowerShell 7.6.9、KiCad CLI 10.0.8 和 Python 3.12.16 检查。分别导出改动前、改动后、U5 替换为 1U 以及写回后重新复制的原理图，输出目录相互独立。下列命令从工程副本内运行，SVG 导出目录须先创建。

```powershell
$cli = 'C:/Program Files/KiCad/10.0/bin/kicad-cli.exe'
$sch = 'CoralC5-Expansion.kicad_sch'
& $cli version
& $cli sch erc --format json --exit-code-violations -o ../erc.json $sch
& $cli sch export netlist --format kicadxml -o ../board.xml $sch
& $cli sch export pdf -o ../Expansion-B3-JLink.pdf $sch
$fp = 'IDC__WR-BHD_62501021621_2x05_P2.00mm_Vertical'
New-Item -ItemType Directory -Force ../svg | Out-Null
& $cli fp export svg --layers F.Silkscreen,F.Fab,F.Courtyard,F.Cu --fp $fp -o ../svg DevBoard.pretty
```

| 项目 | 静态检查结果 |
| --- | --- |
| ERC 和网表 | 默认 1 与备选 1U 均为 0 错误、0 警告，设置和忽略项未改。两个版本均为 208 个位号、262 个网络、866 个唯一端点，连接一致。相较前稿，除 CN4、J12、CN17、R133 外的 854 个端点全部保持原网络 |
| 调试连接 | 对照照片、用户确认、U1 焊盘和 DS15137 Rev 3 表 13、14。CN4.3、CN4.4 同接 U1.14，PB4 未接调试口。CN4.2 只到 R133 的一端，R133 默认不装。CN4.1 接 JP5.2。PA2、PA3 和 PE2～PE6 的扩展引出保留 |
| 图面 | 11 个子页、116 个层次引脚与子页一一对应。主控页 41 个层次端口均通过总览实线连接。24 个闭合虚线框，106 处自由文本采用默认字体 2.54 mm。核看第 1、2、9 页和十针区放大图。第 9 页 USB 区前后栅格比较有少数色阶差 1 的像素，复核原始图元和 846 个矢量绘制项均未改变。回读副本 12 页渲染与定稿一致 |
| 封装和模型 | 各方案 208/208 个位号均有封装，39 种封装的编号焊盘与网表一致，206/208 个位号能解析模型，TP6、TP9 为纯焊盘。核对 CN4 的方焊盘、缺口、10 个孔位与简化模型针位。首次 SVG 导出因输出目录不存在失败，创建目录后重试成功 |

**当时尚未同步 PCB，后续已完成，见[最新记录](#expansion)。** 当时已保存的板文件有旧 CN4、J12 和 CN17，编辑器另有未保存改动。保留现场，未改动板文件，未运行 DRC 或更新仓库历史导出。实物间距、键位、排线通断、反灌、复位及下载功能均未实测。同步前先保存手工编辑，并在重新加载原理图时避免用旧缓存覆盖新文件。

#### 同日早期 B3 独立主板记录

**2026-12-13，B3 独立主板。** 基线为 `18194b5c738f07a177965555dd8b7bfa8c1f93c7` 加本地 B2 原理图和既有手工修改。12 份原理图按文件名排序、换行归一为 LF 后依次拼接，SHA-256 为 `8638daf7279607a90336372374bda9cb9e53a137776136b02b48d62091b0c52c`。B1 的 PCB 与 B3 不配套，**禁止向旧板接入 12 V**。见[供电预算](../Hardware/CoralC5-Expansion/README.md#供电预算)和[官方板移植对照](mb2310b.md)。

在仅含工程设置、库表、本地资源和原理图的独立副本中，以 KiCad CLI 10.0.8 分别核验默认的 S3-WROOM-1 和临时替换符号、封装后的 1U。命令从每个副本的工程目录执行。XML、ERC 报告和图面预览均在副本外保留，未刷新仓库内旧导出。

```powershell
$cli = 'C:/Program Files/KiCad/10.0/bin/kicad-cli.exe'
$sch = 'CoralC5-Expansion.kicad_sch'
& $cli version
& $cli sch erc --format json --exit-code-violations -o ../erc.json $sch
& $cli sch export netlist --format kicadxml -o ../board.xml $sch
& $cli sch export pdf -o ../Expansion-B3.pdf $sch
```

| 核查 | 结果 |
| --- | --- |
| 原生 ERC | 两个版本均为 0 错误、0 警告。工程设置与原有忽略项未改。草稿首轮 108 处离网格和 2 个悬空线端已修复。增加 U20 后补正 USB 电源入口的供电标记与输出脚类型 |
| 网表 | Python 3.12.16 逐项对比两个导出的 209 个位号、262 个网络和 882 个唯一引脚端点。两种 U5 方案连接相同，未发现非 NC 单端网络。J7.2 由 PA15 改至 PD15，J7 其余端点及无线页接线与 B2 一致 |
| 层次与图面 | 11 个子页、130 个图页引脚和子页端口逐项对应。第 2 页的 48 个端口均通过真实导线直达功能页，包含可选 USER。12 页 PDF 逐页渲染，复核密集区域、23 个闭合虚线框和 99 个默认字体的 2.54 mm 自由文本。最终副本渲染与核查稿一致 |
| 主控与接口 | 按 [DS15137 Rev 3 表 13、14](../Hardware/Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf)、Core 同型号网表与本地封装复核 U1。100 个管脚均有对应编号焊盘。USB 看表 13 的附加功能。PB9/PB8、PC6/PC7、SPI2 收发线路分开，未沿用导入件的同名收发网络。JP5 后有五个 VDD 与 R5 参考支路 |
| 本地资源 | 两种方案均为 209/209 个位号有封装，编号焊盘与引脚集合匹配。默认使用 41 种封装。207/209 有可解析模型，TP6、TP9 仅为测试焊盘。7 个默认不装位为 CN11、CN12、R57、R115、R130～R132。通用外形和模型限制见[资源说明](../THIRD_PARTY.md) |
| 设计边界 | [12 V / 2 A 预算](../Hardware/CoralC5-Expansion/README.md#供电预算)按同时负载和两级效率估算。须实测并发发射、写卡、双网口、总线活动下的瞬态与热裕量，检查晶体起振、LSE 勘误、USB 保护、总线端接和 JP5 读数 |

本轮未改 PCB、运行板级 DRC 或更新固件。未验证布板、机械配合、电磁兼容、网络吞吐量、功耗、温升及实机操作。旧的双板脚本和 J8/J9 表仅用于历史工程。

#### 同日早期 B2 记录

**2026-12-13，B2 原理图。** 基线为 `18194b5c738f07a177965555dd8b7bfa8c1f93c7` 加工作区改动，包含原有的手工编辑。无线页工作区原始字节的 SHA-256 为 `2b0b564786c250aa7d3bcee78d70f8c614ec57ea165f0f175212cd2c6155457b`。改图前用 KiCad CLI 10.0.8 复现了 B1 的 5 错误、7 警告。改图后保留原项目规则和排除设置，在独立副本执行下列 PowerShell 命令。`$cli` 为本机 KiCad 10 的 `bin/kicad-cli.exe`，工作目录为副本中的 `CoralC5-Expansion`。

```powershell
$sch = 'CoralC5-Expansion.kicad_sch'
& $cli version
& $cli sch erc --format json --exit-code-violations -o B2-erc.json $sch
& $cli sch export netlist --format kicadxml -o B2.xml $sch
& $cli sch export pdf -o B2.pdf $sch
```

| 项目 | 结果与范围 |
| --- | --- |
| ERC 与导出 | 三项退出码均为 0。默认 WROOM-1 的 ERC 为 0 错误、0 警告。在另一份副本改用 1U 符号、封装和型号后，ERC 也为 0 / 0，端点与网络名逐项一致 |
| 电源与无线 | U6.2 与 U6.3 同接 +5V_SYS，依据 [DS41326 第 11 页](../Hardware/Shared/sources/AP63203_DS41326.pdf)。U5.2 接 +3V3_EXP，U5.3 接 ESP_EN，U5.27 接 ESP_BOOT，U5.15 经 R46 上拉。三个地脚及下载、控制、串口、扩展脚见[无线接线](../Hardware/CoralC5-Expansion/README.md#无线模组)，原厂依据见[共享资料](../Hardware/Shared/sources/README.md) |
| 新旧连接 | Python 3.12.16 解析 KiCad XML。排除 U5、R45、R46、U6.2、J4.6、R31.2、R32、R33、R34.2、SW4.1 后，比对其余 390 个端点构成的 133 组连接，无意外变化 |
| 跨板接口 | 对照两板新网表、已有接口焊盘与 [98 触点表](../Hardware/Shared/interface.csv)，核对 94 个有网名的触点及 4 个 NC。J8、J9 的 96 针与[历史排针表](../Hardware/CoralC5-Expansion/docs/header_pinout_b1_b2.csv)相符。依据 [DS15137 Rev 3 表 13、14](../Hardware/Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf)复核 U1.55、56、84、85 及其到 J13、J14 的通路 |
| 图页 | 逐页渲染 7 页并放大检查。主页 6 个图页符号与 58 个子页端口按名称逐项对应。8 个闭合虚线分区，33 条说明为默认字体 2.54 mm。PDF 导线与文字范围交叉筛查未发现压字 |
| 项目库 | 77 个位号的符号引脚与本地封装编号集合一致。75 个装配件均有可解析模型，TP5、TP6 是裸测试焊盘。U4、J3、Y3、SW3、SW4 的 5 个模型为通用外形。两款 S3 封装分别导出 SVG，核对 1.27 mm 节距、1 脚方向、40 个周边焊盘及 41 号焊盘的九个位置。两套原厂 STEP 均已绑定 |

**制板仍受阻。** 本轮没有更新 B1 PCB、重跑 DRC、改固件或覆盖历史 PDF、BOM、网表和 JSON。旧 `verify_split.py` 有 C3 专用引脚断言，未用它判断 B2。下一步需同步 S3 封装、R45、R46 和相关网络，检查天线空间、J14 孔距与布局布线，重做一致性检查。未验证物理插合、上电、射频、串口下载、以太网或存储卡工作状况。

#### 同日较早的 B1 结果

`verify_split.py` 共 2007 项通过、12 项失败，退出 1。10 处焊盘网络差异为 U6.2、J4.6、R31.2、R32.2、R33.2、R34.2、SW4.1、U5.5、U5.22、U5.23，另两项为 ERC 和一致性总检查。此处数字只对应 B1。

### Core

原生检查无报项。C7 仍标为 2.2 µF / 6.3 V，需按 DS15137 第 5.1.6 节复核 VCAP 的耐压和 ESR。DRC 不验证器件选型。

### 固件与实测边界

在临时副本的 `Firmware/STM32C5A3VGT6_cmake` 目录按[固件指南](../Firmware/README.md#编译)执行 `cmake --preset debug_GCC_STM32C5A3VGT6` 和 `cmake --build --preset debug_GCC_STM32C5A3VGT6`。CMake 4.3.1、Ninja 1.13.2、Arm GNU GCC 14.3.1，配置及构建均返回 0，完成 17 步，生成 ELF、HEX 和 6176 字节的 BIN。

没有烧录、上电、测量温升、验证电机、通信或相机。本仓库的实板记录仅说明 11 月 5 日的 USER / LED 示例。来源项目的实车反馈仅作接线背景。

## 2026-11-05 历史固件记录

2026-11-05 新增 Core USER 按键切换 LED 固件，完成构建、消抖模拟检查、实板 USB DFU 烧录与回读校验。
用户现场确认 USER 第一次按下点亮 D4，第二次按下熄灭 D4；其他外设未作实板验证。
命令、工具版本与测试边界见 [当日固件验证](../Firmware/README.md#2026-11-05-userled-示例验证)。
当日没有重跑硬件全检。

## 2026-10-29 历史检查（含 Motor M1）

以下各节描述旧提交。当前工作区请看[合并与复核](#2026-12-13-合并与复核)。

检查日期为 2026-10-29，硬件与固件输入为提交 `7312a23`。
检查在该提交的临时导出副本进行，未修改原仓库的源码、原理图、PCB、项目配置、PDF、BOM 或 JSON。
本页是本次复核的文本记录，仓库旧 JSON 仍表示各自导出时的结果。

### 当时的原生硬件检查

工具为 KiCad CLI 10.0.5，PCB 检查启用 `--schematic-parity --refill-zones`，没有使用 `--save-board`。
未修改项目规则或增加排除项。
表中 DRC 违规、未连接项、原理图一致性分别统计，不能相加后称为同一类错误。

| 项目 | Core B1 | Expansion B1 | Motor M1 |
| --- | --- | --- | --- |
| 原理图页数 | 4 | 7 | 5 |
| ERC 错误／警告 | 0／0 | **5／7** | 0／0 |
| DRC 违规错误／警告 | 0／0 | **1／0** | **2／4** |
| 未连接项 | 0 | **314** | **197** |
| 原理图与 PCB 网络差异 | 0 | **10** | 0 |
| 走线与过孔合计 | 944 | 0 | 0 |
| 结论 | 已有布线，仍需器件与实板验证 | 需修复原理图并同步 PCB，之后继续布局布线 | 需完善板框、布局和布线 |

Core 旧记录使用 KiCad 10.0.6，本次 10.0.5 也得到 DRC 全零；这不证明两版本对所有规则的行为一致。
当时 Expansion 新网表与已提交 PCB 的网络差异可以直接复核，不能继续引用旧报告的“ERC／一致性全零”。
Motor 的原理图检查与 PCB 检查应分别理解。

### 旧版失败项

#### Expansion B1 历史问题

- U6.2（AP63203 EN）未连接，并触发输入未驱动，共 2 个 ERC 错误；该页另有 1 个悬空导线端点警告。
- R31.2、R32.2、R33.2 各有未连接错误，共 3 个。
- U5 两个单元的库符号不一致，共 2 个警告。
- `ESP_BOOT` 与 `+3V3_EXP` 合并，触发 1 个多网名警告；U5.5／22／23 与电源输出连接另有 3 个警告。
- 新网表与 PCB 不符的焊盘为 U6.2、J4.6、R31.2、R32.2、R33.2、R34.2、SW4.1、U5.5、U5.22、U5.23。
- J14 固定焊盘到定位孔的 `hole_clearance` 错误仍在，板上没有走线。

上述网络合并涉及下载按键与电源，必须按原理图意图人工确认后再供电。
本次只记录问题，没有修复电路或同步 PCB。
原理图与 PCB 修正后还需重新评估去耦布局；历史距离来自 [2026-10-23 全检](../Hardware/Shared/full_review_2026-10-23.md)，不能当作最新位置测量。

#### Motor M1 历史问题

DRC 包含 1 个 `hole_clearance` 错误、1 个 `invalid_outline` 错误、4 个 `silk_over_copper` 警告。
当前 78 个封装已进入 PCB，但没有走线或铜区。
原理图与 PCB 网络一致不代表已具备制造条件。

#### Core B1 历史问题

本次 ERC、DRC 和一致性均无违规，但 C7 仍标为 2.2 µF／6.3 V。
本地 [DS15137 Rev3](../Hardware/Shared/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf) 第 5.1.6 节要求 VCAP 电容至少 10 V、3 MHz 时 ESR 小于 20 mΩ，需核对具体采购料号。
DRC 无法判断该项电容选料是否满足厂家要求。

### 接口、资源和参数

| 核验内容 | 结果与边界 |
| --- | --- |
| Core、Expansion 全部编号焊盘及接口 | 用新网表运行 `verify_split.py`，**2007 项通过、12 项失败，退出码 1**；失败项为上面 10 个网络差异及 ERC、一致性两个总检查。旧报告的 2019 项全通过是历史结果 |
| 98 触点 CSV | 与 Core 新网表交叉核对，98 行，已命名触点无差异；共享脚本还核对两板合同、铜面、MCU 焊盘和 84 路引出 GPIO |
| Expansion 两组排针 | 96 针、84 路 GPIO、触点映射由共享脚本核对，相关检查通过；这不覆盖 Expansion 内部已失败的电源及启动连接 |
| Motor 原理图 | 新导出网表、ERC 后运行 `verify_schematic.py`，471 项通过，退出码 0；覆盖 326 个实体引脚、封装映射和模型路径 |
| Motor 复用功能 | 另对照 DS15137 Rev3 Table 14 检查 TIM4、TIM2、TIM3、I2C1 和 USART2，共 10 个端口复用。原共享解析器只提取 ETH／SPI／USART，本次在临时脚本扩展匹配范围，未修改仓库脚本 |
| Motor 限流估算 | 1.65 V ÷（1820 Ω × 450 µA/A）≈ 2.015 A；1820 Ω × 450 µA/A = 0.819 V/A，算术与设计表一致，未测阈值或温漂 |
| 电池续航表 | 以约 23～26 Wh 可用能量除以平均功耗，近似值与原假设相符；容量、效率、续航和电机系列电流均未经本项目实测 |
| PDF 与图片 | 打开并渲染三套原理图共 16 页，检查现有 Core／Expansion 设计预览、PCB 复查图和 Logo。图片为设计资源，当前源文件优先；未重导出或认证全部 PDF 与新网表同步 |

### 当时的固件与命令

[固件指南](../Firmware/README.md) 中的 preset、工作目录、工具链名称和 ELF 路径均与工程核对。
在干净导出副本使用 CMake 4.4.4、Ninja 1.11.1、Arm GNU GCC 14.3.1，配置退出码 0，构建退出码 0，17 个步骤完成并生成 ELF。
默认 CMake 3.28.1 的首次尝试因不满足最低 3.30 要求而失败。

STM32CubeProgrammer 2.22.0 的 CLI 帮助确认了文档中的参数语法。
没有连接调试器或目标板，未执行实际下载、擦除、复位或 USB 操作。
这次编译只证明当前初始化工程可以构建。
原有 `.ioc2` 的时钟设置仍记录 8 MHz HSE 输入，硬件为 24 MHz；当前生成代码使用内部 HSI，重新生成或启用 HSE 前须先修正配置。

### 旧版复现方式

1. 从提交 `7312a23` 导出临时副本，或在新克隆中检出该提交。
2. 按 [检查工具说明](../Hardware/Shared/design_tools/README.md) 对三板重跑 ERC、新网表、带一致性的 DRC，再运行共享和 Motor 检查脚本。
3. 保留各命令退出码，读取 ERC、DRC、未连接和一致性分项。原生 CLI 未加 `--exit-code-violations` 时，成功写出报告也可能返回 0，不能据此宣称电路通过。
4. 按 [固件指南](../Firmware/README.md#编译) 编译，并确认 ELF 存在。
5. 将结果与本页比较，出现差异时先核对源提交、KiCad 版本、规则、填铜选项和本地库。

共享脚本的 `passed_checks` 仅统计成功项；本次总检查数为 2007 + 12 = 2019。
Motor 脚本将报告日期硬编码为 2026-10-27，本次重跑日期以本页为准，不能据脚本输出日期误判检查时间。

### 当时仍需人工确认

- 先修复 Expansion 的 EN、ESP 启动脚、电阻端点及库符号，再同步 PCB 和导出文件。
- 修正 Core C7 选料，完成 Expansion／Motor 板框、封装孔距、布局布线与制造审查。
- 复核金手指镀层、倒角、公差、连接器插合，现有按键脚距、天线尾线规格和电机线束。
- 完成限流电源上电、两路降压纹波和温升、USB 信号、以太网、ESP 固件与串口、SD 兼容性测试。
- 完成 Motor 启停、堵转限流、再生与停机瞬态、插座线束温升、编码器电流与实际续航测试。
- 在实物硬件上确认 SWD 烧录与运行，记录板版本、固件提交、仪器、负载和原始数据。
- 原创内容的统一许可证由项目所有者决定；本次未新增或变更授权。

当前没有上述实板测试的可复核记录，不填写“通过”或性能数值。
