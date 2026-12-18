# CoralC5-Expansion 布线参考图

> **历史图集，2026-12-14。** 以下图示为使用 MSK-1132-2H 的分模块版本。当前 B4-S 已改为 Core 直插，见[双层板总览](../../../CoralC5-Expansion-Modules/README.md)和[实际走线](../../../CoralC5-Expansion-Modules/traces.png)。

以下 12 张图按模块副本的元件面俯视。图中红、蓝实线取自当时的独立副本，金色为焊盘，虚线是局部建议路径或净空标注。当时主板已有独立的手动布局和局部布线，图中没有跨区布线，3.3 V 与 GND 均留空。不能把这些图用于制板或测量阻抗。

![全部模块](../../../CoralC5-Expansion-Modules/routing.png)

| 图号 | 图页 | 器件与接口 |
| --- | --- | --- |
| 01 | [无线模组与下载口](01-esp32.png) | ESP32-S3-WROOM-1  /  UART0 + USART3 |
| 02 | [百兆以太网](02-ethernet.png) | LAN8742A  /  RMII + RJ45 |
| 03 | [单对以太网](03-t1s.png) | LAN8651  /  10BASE-T1S |
| 04A | [USB-C 与输入保护](04a-usb.png) | USB FS  /  USBLC6-2SC6 + STEF05 |
| 04B | [四针 SWD 调试口](04b-jlink.png) | J-Link  /  JST B4B-XH-A  /  2.50 mm |
| 05 | [双路供电与降压](05-power.png) | MSK-1132-2H  /  AP63205 + AP63203 |
| 06A | [主控与扩展排针](06a-mcu.png) | STM32C5A3VGT6  /  UNO + 2 × 19 |
| 06B | [时钟、复位与电流测量](06b-clock.png) | STM32C5A3  /  HSE + LSE + IDD |
| 07A | [CAN FD 接口](07a-can.png) | MCP2562FD  /  ESDCAN03 |
| 07B | [LIN 总线与外供](07b-lin.png) | TJA1027T  /  LIN + VBAT |
| 08 | [按键与指示灯](08-ui.png) | USER  /  GPIO + VBUS + 5V |
| 09 | [存储卡接口](09-sd.png) | microSD  /  SPI3 |

电源图中的绿色虚线表示主电流路径，紫色虚线表示栅极控制。交叉处无电气连接，需另行规划换层和回流。SW6 触点定义见[电源说明](../../README.md#两档电源选择)。
