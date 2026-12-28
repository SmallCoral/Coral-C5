# Expansion B4-S 实板联调记录

2026-12-26 · STM32C5A3VGT6 Core · 底板 USB 供电 · 四线 J-Link · J3 直连 Windows 电脑的 Realtek USB GbE 网卡

[复测步骤与固件源码](../../Firmware/Expansion/README.md) · [V4 镜像](bench.bin) · [供电测点](../Expansion-DC-20261226/README.md) · [三板静态检查](../../docs/validation.md)

## 实测结论

| 项目 | 结果 | 怎么看 |
| --- | --- | --- |
| SWD | 识别 Cortex-M33，系列 ID `0x45A`，Flash 1 MiB | J-Link Commander V9.82。早期灯测程序单步 PC 从 `0x08000730` 到 `0x08000734`，随后继续运行。V4 写入首 8 KiB，写入后和第二次复位前都通过回读。[探针输出节选](records/jlink-excerpts.txt) |
| 指示灯 | LD1、LD2、LD3 均能点亮 | 初期只有后两灯亮，补焊底板 J14 后现场确认 LD1 也亮。V4 按单灯、全亮、全灭轮换。[LD1 与 Q1](LD1-Q1.png) |
| 百兆网口 | LAN8742A 地址 0，ID `0007 C131`，协商到 100 Mbit/s 全双工 | [普通 ping](records/v4regular.txt) 4/4，TTL 64。两次复位后变长回显共 200/200 |
| ESP32-S3 | 115200 8N1，两条信号路径双向收发成功 | [J4 临时线](records/v4retryj4.txt)和[IO17/18 板载线](records/v4retryio17.txt)各 5 轮，均为 SYNC 40/40、ID 9 返回 5/5，STM32 各发 280 字节、收 730 字节，分轮错误及超时计数均为 0 |
| PB14 | 临时输出高电平，现场确认成功 | U1.53 → J13 / J14.B24 → [CN10.19](PB14.png)，以 CN10.1 为地。输入、输出位均为 1，未记录具体电压。该设置复位后失效 |

探针曾提示旧固件的指令和数据缓存支持受限。联调固件没有启用缓存。节选中 `v4/bench.bin` 是当时临时目录中的 V4 文件名，烧录时请使用[归档镜像与校验值](../../Firmware/Expansion/README.md#用-j-link-烧录)。

## J3 链路与回显

电脑 `192.168.0.3/24` 直连板端 `192.168.0.32`，板端 MAC 为 `02-C5-A3-00-00-20`。V4 通过硬件 MDIO 读取 PHY，写入通告值 `0x01E1` 和控制值 `0x1200` 发起自动协商。两次 J-Link 复位后链路建立，寄存器 31 均为 `0x1058`。

| 操作 | 链路建立 | 载荷范围 | 回包及内容比对 | 最小 / 平均 / 最大 RTT |
| --- | ---: | --- | ---: | --- |
| [第一次](records/v4mixed1.txt) | 约 1.62 s | 16～1472 字节，10 种长度 | 100 / 100 | 1 / 2.42 / 81 ms |
| [再次复位](records/v4mixed2.txt) | 约 1.82 s | 同上 | 100 / 100 | 1 / 1.76 / 3 ms |

两轮结束时，板端 MAC 接收 CRC、对齐错误和 ICMP 校验失败计数均为零。此处测量的是协商状态和回显，未进行吞吐量、长期压力或独立断电冷启动测试。

**复现异常时**，先确认供电档位，再核对 J14 接触。早期出现[地址解析未完成](records/directping1.txt)、[已有物理链路却无回包](records/edgeping4.txt)及[再次超时](records/repairping1.txt)。重新接回后 PE12 上拉响应恢复，硬件 MDIO 能稳定读取 PHY ID。曾读到模式寄存器 18 为 `0x6000`、初始控制寄存器为 `0x0000`，与预期的绑带状态存在差异，根因未独立确定。匹配 [10 Mbit/s 半双工](records/known10ping.txt)和启用 [100 Mbit/s 全双工](records/known100ping.txt)后分别通过 3/3，最终程序主动启动协商。

## ESP32-S3 的验证边界

使用[两根临时线](ESP32-J4-J6.png)接入 ROM UART0。[第一次](records/v4retryrom.txt)看到等待下载提示但没有有效帧，[再次同步](records/v4retrysync.txt)后得到 ID 9。第二条路径通过临时寄存器设置将 UART0 切换至 IO18 接收、IO17 发送，回读确认切换后才复测，最后经 EN 重启。

本次未写 ESP32 Flash。正常启动仍有 `invalid header` 提示，不能确认模组内存在可启动的应用。没有测试 AT 服务、Wi-Fi、蓝牙或无线烧录。

## 测点速查

[复位和 PA5](Core-check.png) · [U6 三伏三支路](U6-3V3.png) · [Core 金手指 B 面](Core-J13-B.png) · [J14 与 PHY](J14-PHY-taps.png) · [发送端与 MDIO 通断](TX-pairs.png)

图中标称电压用于定位，不代表测量记录。做通断检查前断开供电、调试器、网线和其他外接线，确认电压归零。不要在通电时使用电阻或通断档。
