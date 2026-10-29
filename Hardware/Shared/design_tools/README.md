# 硬件检查工具

这里的 `verify_split.py` 检查 Core 与 Expansion，Motor 使用其自身的检查脚本。
直接编辑 KiCad 工程后再核验，不能重跑旧生成器覆盖用户的手工布局与布线。
检查脚本是设计过程中的辅助工具，不是制造放行工具。

## 输入和副作用

| 工具 | 输入与检查范围 | 会写入的文件 |
| --- | --- | --- |
| `verify_split.py` | 两板 PCB、新网表、ERC／DRC、manifest、本地库、DS15137 文本、共享接口与排针表；核对焊盘、GPIO、铜面、供电与资源 | 两板 BOM、两板 verification.json、Shared/verification.json |
| `sexpr.py` | KiCad S 表达式解析 | 供其他脚本调用 |
| `pin_functions.py` | 本地 DS15137 Rev3 Table 14 的 ETH／SPI／USART 复用功能 | 供其他脚本调用；不解析所有定时器或 I2C 复用 |
| [Motor verify_schematic.py](../../CoralC5-Motor/tools/verify_schematic.py) | Motor 新网表、ERC、原理图和本地封装模型 | Motor docs/verification.json |
| [Motor check_visual.py](../../CoralC5-Motor/tools/check_visual.py) | Motor 已导出 PDF 的文字／导线及文字交叠 | Motor docs/visual_check.json |

**只核验文档时，在完整临时副本运行下面的命令。**
否则会覆盖仓库已有的 BOM 和历史报告。
脚本写出的结果必须连同实际运行日期解读，Motor 原理图脚本的日期字段当前硬编码为 2026-10-27。

## 重新导出与检查

示例从**临时副本的仓库根目录**执行。
下面两个安装路径是本次 Windows 环境的真实路径，其他机器应先替换为自己的 KiCad 10 安装位置。
每个原生命令成功生成报告后继续检查其内容，违规不应被当作通过。

```powershell
$kicadCli = 'D:/KiCad/10.0/bin/kicad-cli.exe'
$kicadPython = 'D:/KiCad/10.0/bin/python.exe'
& $kicadCli version

foreach ($boardName in @('CoralC5-Core', 'CoralC5-Expansion', 'CoralC5-Motor')) {
    $boardDir = Join-Path 'Hardware' $boardName
    $schematic = Join-Path $boardDir ($boardName + '.kicad_sch')
    $pcb = Join-Path $boardDir ($boardName + '.kicad_pcb')
    & $kicadCli sch erc --format json --output (Join-Path $boardDir 'docs/erc.json') $schematic
    if ($LASTEXITCODE -ne 0) { throw "ERC command failed: $boardName" }
    & $kicadCli sch export netlist --format kicadxml --output (Join-Path $boardDir 'docs/netlist.xml') $schematic
    if ($LASTEXITCODE -ne 0) { throw "Netlist export failed: $boardName" }
    & $kicadCli pcb drc --schematic-parity --refill-zones --format json --output (Join-Path $boardDir 'docs/drc.json') $pcb
    if ($LASTEXITCODE -ne 0) { throw "DRC command failed: $boardName" }
}

& $kicadPython Hardware/Shared/design_tools/verify_split.py
$splitExit = $LASTEXITCODE
& $kicadPython Hardware/CoralC5-Motor/tools/verify_schematic.py
$motorExit = $LASTEXITCODE
Write-Output "Shared verifier exit: $splitExit; Motor verifier exit: $motorExit"
```

ERC／DRC 默认会在发现违规后仍成功保存报告。
自动化放行可使用原生 `--exit-code-violations`，人工检查时应分别读取违规、未连接和一致性字段。
这里的模板为收集全部报告而保留默认返回行为，没有使用 `--save-board`，不会将填铜结果保存回 PCB。

2026-10-29 本次实际执行上述检查顺序，共享检查退出 1、Motor 原理图检查退出 0。
具体失败项见 [验证记录](../../../docs/validation.md)，不能继续沿用旧的 2019 项全通过结论。

## 检查边界

共享脚本检查 C5-EDGE-3 的实际焊盘坐标和铜面，两板合同、98 触点和排针表须一致。
不能使用边缘连接器焊盘的 `GetLayer()` 返回值推断触点铜面。
被明确取消的元件在 manifest 的 `retired_references` 或 `removed_board_features` 中注明。

脚本允许 `hole_clearance` 和 `track_dangling` 出现在设计过程的 DRC 中，不代表这些违规已豁免制造要求。
它不以所有未连接项清零作为通过条件，必须另读原生 DRC。
`passed_checks` 只数成功项，失败列表非空时返回非零。

Motor 的 `build_schematic.py` 和 `compact_layout.py` 会改动原理图，不能当作只读检查运行。
版面检查只针对输入 PDF，若 PDF 没有重新导出，不能代表最新原理图。
原始位号基线、旧 PCB 哈希和一次性归档记录是历史证据，不证明仓库之外的本机归档仍可取得。
