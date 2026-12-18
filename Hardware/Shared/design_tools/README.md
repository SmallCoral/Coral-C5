# KiCad 检查步骤

先复制当前工作区的 `Hardware/` 到临时目录。脚本会写回 BOM、CSV、网表和 JSON。不要在手工编辑的工程里运行生成器或保存重填铜结果。下面的 PowerShell 命令从仓库根目录执行，适用于 KiCad 10.0.6。安装路径不同请修改 `$bin`。

**Expansion B4-S 主板与布线副本使用 [KiCad 10.0.8 复查步骤](../../../docs/validation.md#2026-12-18-expansion-b4-s-压缩布局与正面丝印)。** `verify_split.py` 仍假设 B1 的 Core 插槽、J8/J9 和 C3。下文涉及 Expansion 的跨板、旧 PCB 和导出命令仅适用于历史工程，不能用于判定 B4-S 或生成当前板的采购表。

## 准备独立副本

```powershell
$bin = 'C:/Program Files/KiCad/10.0/bin'
$cli = Join-Path $bin 'kicad-cli.exe'
$py = Join-Path $bin 'python.exe'
git --version
& $cli version
& $py --version
$tmp = Join-Path $env:TEMP ('Coral-C5-' + [guid]::NewGuid().ToString('N'))
git clone --quiet --local --no-checkout . $tmp
if ($LASTEXITCODE) { throw '无法建立临时仓库' }
Copy-Item -LiteralPath 'Hardware' -Destination (Join-Path $tmp 'Hardware') -Recurse
Push-Location -LiteralPath $tmp
```

检查脚本会读取 Git 提交号。临时克隆提供提交信息，复制的目录还包含原工作区未提交的设计改动。记录检查日期、源提交和改动范围。

## 导出新网表并运行 ERC、DRC

```powershell
foreach ($name in 'Core','Expansion','Motor') {
    $dir = "Hardware/CoralC5-$name"
    $base = "$dir/CoralC5-$name"
    & $cli sch export netlist --format kicadxml -o "$dir/docs/netlist.xml" "$base.kicad_sch"
    if ($LASTEXITCODE) { throw "$name 网表导出失败" }
    & $cli sch erc --format json --exit-code-violations -o "$dir/docs/erc.json" "$base.kicad_sch"
    "$name ERC $LASTEXITCODE"
    if ($LASTEXITCODE -notin 0,5) { throw "$name ERC 执行失败" }
    & $cli pcb drc --schematic-parity --refill-zones --format json --exit-code-violations -o "$dir/docs/drc.json" "$base.kicad_pcb"
    "$name DRC $LASTEXITCODE"
    if ($LASTEXITCODE -notin 0,5) { throw "$name DRC 执行失败" }
}
```

本次返回 5 的命令检出了违规。继续收集其余检查结果，保留失败。分别读取 DRC 的 `violations`、`unconnected_items` 和 `schematic_parity`。命令没有使用 `--save-board`。

## 核对接口、资源和 PCB 关联

```powershell
$m = 'Hardware/CoralC5-Motor'
Copy-Item -LiteralPath 'Hardware/CoralC5-Core/docs/netlist.xml' -Destination "$m/docs/core_netlist.xml"
& $py "$m/tools/verify_schematic.py"
"Motor 原理图及资源 $LASTEXITCODE"
& $py "$m/tools/verify_functional_pinout.py"
"Motor 功能引脚 $LASTEXITCODE"
& $py "$m/tools/verify_pcb_sync.py" --netlist "$m/docs/netlist.xml" --output "$m/docs/sync.json"
"Motor 关联 $LASTEXITCODE"
& $py "$m/tools/verify_3d_models.py" --output "$m/docs/models.json"
"Motor 模型 $LASTEXITCODE"
& $py Hardware/Shared/design_tools/verify_split.py
"Core 与 Expansion $LASTEXITCODE"
Pop-Location
$tmp
```

| 工具 | 核对范围 |
| --- | --- |
| [verify_split.py](verify_split.py) | Core 和 Expansion 的编号焊盘、98 触点、84 路 GPIO、排针、USB 电阻与本地资源。读取 [legacy_baseline.json](../legacy_baseline.json)，重写这两板的 BOM 和检查报告 |
| [verify_schematic.py](../../CoralC5-Motor/tools/verify_schematic.py) | 调用 [verify_layout_pinplan.py](../../CoralC5-Motor/tools/verify_layout_pinplan.py)，比较 Motor 电路、规划基线、器件库与原生网表。旧 PDF 检查只核验快照 |
| [verify_functional_pinout.py](../../CoralC5-Motor/tools/verify_functional_pinout.py) | 对照 Core、Motor 两份新网表和 ST 引脚资料，重写功能 CSV 和检查报告 |
| [verify_pcb_sync.py](../../CoralC5-Motor/tools/verify_pcb_sync.py) | 按层次路径与符号 UUID 查找封装，检查关联和焊盘网络。报告保存在副本的 `docs/sync.json` |
| [verify_3d_models.py](../../CoralC5-Motor/tools/verify_3d_models.py) | 核对模型文件、绑定及来源记录，不能据此认定实物插合通过 |

`sexpr.py` 解析 KiCad 文件，`pin_functions.py` 读取本地 DS15137 复用表。检查日期以实际运行时间为准，部分脚本沿用引脚规划日期或旧的限制说明。结果和仍需处理的问题见[验证与待办](../../../docs/validation.md)。
