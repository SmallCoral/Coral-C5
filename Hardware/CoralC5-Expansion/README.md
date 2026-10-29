# CoralC5-Expansion

Expansion B1 是 Core 的网络与存储底板。
用 KiCad 10 打开 [工程](CoralC5-Expansion.kicad_pro)，或查看 [7 页原理图 PDF](docs/CoralC5-Expansion_Schematic.pdf)。

**当前原理图存在电源使能和 ESP 启动网络错误，且与 PCB 不一致；先修复这些问题，再供电或继续布线。**
本次复核数量、具体焊盘与检查边界见 [验证与待办](../../docs/validation.md#expansion)。
旧 PDF 和 JSON 是历史导出，不能作为当前检查通过的依据。

## 硬件设计

| 模块 | 设计内容 |
| --- | --- |
| 核心板插槽 | J14，C5-EDGE-3，自定义针序，必须与同版 Core 配对 |
| 网口 | LAN8720A、外部 50 MHz 振荡器与 HR911105A；RMII 连接 MCU |
| 无线 | ESP32-C3-MINI-1U，外置天线座为 MHF III；预定 USART3 AT 串口 |
| 存储 | microSD，SPI3 模式，另有卡检测 |
| 扩展 | J9／J8 各为 2×24 排针；[完整针脚表](docs/header_pinout.csv) |
| 调试 | J12 四针 XH 2.50 mm SWD，TP5 为 NRST，TP6 为 VREF_MCU |
| 电源 | J1 设计输入稳压 5 V／2 A，经 D1 接 +5V_SYS；U6 AP63203 给本板外设生成 +3V3_EXP |
| PCB | 暂定 100 × 86 mm、四层、名义板厚 1.60 mm，当前没有走线 |

+3V3_EXP 与 Core 的 +3V3 不并联。
排针与 SWD 上的 +3V3 来自 Core，外接负载预算合计 100 mA，尚未实测。
U6 EN 的当前连接需先按设计意图修正。

完整主控端口与调试针序由 [共享接口说明](../Shared/interface.md) 维护，烧录步骤见 [固件指南](../../Firmware/README.md)。
J9.31／32 为 PC14／PC15，J9.33／34 不连接，PH0／PH1 留在 Core HSE 回路。
SW3／SW4 为 ESP 复位与下载按键，采用 SD-1107 两脚贴片参考封装，采购前核对实物。

## 布局与资料

![Expansion 历史初步布局渲染，非实物照片](docs/placement_top.png)

上图为仓库已有的初步布局，不能代替最新 PCB 或插合检查。
J14 固定焊盘孔距问题尚未解决，去耦回路仍需按最新摆放复核。
历史布局分析见 [2026-10-23 全检](../Shared/full_review_2026-10-23.md)。

[BOM](docs/BOM.csv)、本地库和 `Models/` 随工程保存。
U4、J3、Y3 及两个按键使用通用外形模型，精确间隙仍需查图纸。
模型与符号的来源见 [第三方来源](../../THIRD_PARTY.md)。
当前固件没有实现以太网、ESP AT 或 SD 应用，不能依据外围电路表述为功能已可用。
