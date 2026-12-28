# Expansion B4-S 联调固件 V4

适用硬件为 STM32C5A3VGT6 Core、Expansion B4-S 和四线 J-Link。V4 是独立的裸机测试程序。只使用三灯与网口时无需 ESP 跳线。串口测试要通过 J-Link 从电脑发命令。

[已验证的 8 KiB 镜像](../../outputs/Expansion-Bench-20261226/bench.bin) · [主程序](bench-v4/bench.c) · [以太网](bench-v4/net.inc) · [链接脚本](bench-v4/bench.ld) · [实板结果](../../outputs/Expansion-Bench-20261226/README.md)

## 用 J-Link 烧录

1. 断电插好 Core。SW6 拨到 USB，按 [CN4 丝印和针序](../../Hardware/CoralC5-Expansion/README.md#cn4-调试口)接好调试线，再接底板顶部 USB-C 供电和 J-Link。目标电压参考来自 Core。
2. 在仓库根目录用 PowerShell 进入镜像目录，核对摘要后连接。实测工具为 [J-Link Commander](https://kb.segger.com/J-Link_Commander) V9.82，SWD 400 kHz。下例使用本次验证机的安装位置，安装目录不同时请修改 `JL`。
3. 确认连到目标 Cortex-M33 后再写入。此操作会覆盖原 STM32 应用，不写 ESP32。需要保留原程序时先备份。

```powershell
Set-Location outputs/Expansion-Bench-20261226
Get-FileHash bench.bin -Algorithm SHA256
$env:JL = Join-Path $env:ProgramFiles 'SEGGER/JLink/JLink.exe'
& $env:JL -Device STM32C5A3VG -If SWD -Speed 400 -AutoConnect 1
```

镜像 SHA-256 为 `C0A7E9269BB996E0B778319587069E6170E6FA7A15C30DCB0742AD3DC837E11F`。在 J-Link Commander 内逐条执行，看到 `Verify successful` 后才复位和运行。

```text
loadfile bench.bin 0x08000000
verifybin bench.bin 0x08000000
r
g
exit
```

底板 LD1 → LD2 → LD3 → 全亮 → 全灭，每步 1.2 秒。三灯循环与网口协商会自动运行。PB14 的手动测量不在此循环中。

## 复测 J3

将 J3 直连电脑的有线网卡，使用独立测试网段。板端固定为 `192.168.0.32`，只处理来自 `192.168.0.3` 的测试流量，没有 DHCP。为直连网卡使用 `192.168.0.3/24`，避免另一块网卡占用同一网段。链路建立后在电脑上执行。

```powershell
ping -4 -n 4 -w 800 192.168.0.32
```

[短测脚本](bench-v4/boundping.py)和[变长回显脚本](bench-v4/mixed100.py)针对本次 Windows 实验台，启动前要求 Realtek USB GbE、接口索引 16 及直连路由均匹配。换电脑时可先用普通 ping，脚本拒绝启动只说明环境检查未通过。两份脚本都不会配置网卡。

## 复测 ESP32-S3

仅用于能进入标准 UART 下载模式的 ESP32-S3。断开电源、J-Link 和外接线后，按[实物方向示意](../../outputs/Expansion-Bench-20261226/ESP32-J4-J6.png)临时接两根信号线。同板已共地，不另接电源或地线。

| ESP 下载口 | STM32 侧 | 数据方向 |
| --- | --- | --- |
| J4.3 TX0 | J6.4 PB4 | ESP → STM32 |
| J4.4 RX0 | J6.3 PB3 | STM32 → ESP |

接回 USB 和 J-Link，确认 V4 正在运行，退出占用探针的调试会话。使用普通 Python 3 解释器，保留断言。将 `JLink.exe` 加入 PATH 或通过环境变量 `JL` 指定路径。另开终端，从仓库根目录运行。

```powershell
Set-Location Firmware/Expansion/bench-v4
python serial_test.py rom
```

如果只出现 `waiting for download`，保持供电，再执行 `python serial_test.py sync`。只有看到 `ROM chip ID = 9` 才继续。下面两条分开执行，第一条应返回 40 个 SYNC 包和 5 个正确 ID。

```powershell
python onboard.py echo
python onboard.py remap
```

[串口工具](bench-v4/serial_test.py)通过 SWD 操作 V4 的 RAM 命令区。PB5 控制 EN，PD7 控制 IO0。[板载链路测试](bench-v4/onboard.py)临时将 ESP 的 UART0 改到 IO18 接收、IO17 发送，再复测相同报文，最后重启 ESP 清除映射。中途退出时可以执行 `python serial_test.py normal`，或断电后取下跳线再上电。

这项测试验证 [ESP ROM 串口协议](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/advanced-topics/serial-protocol.html)，未写入 Flash。首次从 STM32 给空模组下载应用可采用同一组 UART0 跳线和控制脚，参考[乐鑫 STM32 串口烧录示例](https://github.com/espressif/esp-serial-flasher/tree/master/examples/stm32_example)。V4 未集成镜像传输、Flash 擦写或应用校验。板载 IO17/18 在本次测试中依赖上面的临时映射。

## 从源码构建

从仓库根目录运行，需 PowerShell、Arm GNU 工具链及仓库内 Core 工程的设备和 CMSIS 头文件。构建脚本只生成本地文件，不连接调试器。可选的离线测试使用 Python 3.12、uv 和 Unicorn 2.1.4。

```powershell
Set-Location Firmware/Expansion/bench-v4
arm-none-eabi-gcc --version
./build.ps1
Get-FileHash bench.bin -Algorithm SHA256
uv run --no-project --python 3.12 --with unicorn==2.1.4 python offline.py
```

[构建脚本](bench-v4/build.ps1)填充镜像到 8,192 字节。用 Arm GNU GCC 14.3.1 可对照上方摘要。[离线测试](bench-v4/offline.py)执行已编译的报文处理逻辑，PHY、DMA、供电和实际收发仍需接板验证。
