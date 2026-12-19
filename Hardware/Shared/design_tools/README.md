# KiCad 检查步骤

[2026-12-19 三板复查](../../../docs/validation.md#三板复查)使用 KiCad 10.0.8。只看 Expansion 的工艺检查时，可以直接用[主工程复查命令](../../../docs/validation.md#主工程复查命令)。以下 PowerShell 命令在仓库根目录依次执行，安装路径不同请先修改 `$bin`。

**检查脚本会写入网表、CSV 和 JSON。** 请在副本中检查。手工修改过的工程不要重跑生成器，也不要在原板保存重填铜结果。

## 准备独立副本

以下命令导出 Git **暂存区**。在刚克隆的仓库中，暂存区与 HEAD 一致。本地尚未暂存的修改和未跟踪文件不会包含在内，先用 `git status` 检查范围。临时克隆给需要读取提交号的脚本提供 Git 元数据。Motor 的接线端子 STEP 路径较长，请使用短的临时目录。这里的 `core.longpaths` 只对本次导出有效。

```powershell
$bin = 'C:/Program Files/KiCad/10.0/bin'
$cli = Join-Path $bin 'kicad-cli.exe'
$py = Join-Path $bin 'python.exe'
git --version
git status --short
git rev-parse HEAD
& $cli version
& $py --version
$tmp = Join-Path $env:TEMP ('C5-' + [guid]::NewGuid().ToString('N').Substring(0,10))
git clone --quiet --local --no-checkout . $tmp
if ($LASTEXITCODE) { throw '无法建立临时仓库' }
$prefix = $tmp.Replace('\','/') + '/'
git -c core.longpaths=true checkout-index --all "--prefix=$prefix"
if ($LASTEXITCODE) { throw '暂存区导出失败' }
Push-Location -LiteralPath $tmp
```

## 导出新网表并运行 ERC、DRC

```powershell
foreach ($name in 'Core','Expansion','Motor') {
    $dir = "Hardware/CoralC5-$name"
    $base = "$dir/CoralC5-$name"
    Get-FileHash "$base.kicad_pcb" -Algorithm SHA256
    & $cli sch export netlist --format kicadxml -o "$dir/docs/netlist.xml" "$base.kicad_sch"
    if ($LASTEXITCODE) { throw "$name 网表导出失败" }
    & $cli sch erc --format json --severity-all --exit-code-violations -o "$dir/docs/erc.json" "$base.kicad_sch"
    "$name ERC $LASTEXITCODE"
    if ($LASTEXITCODE -notin 0,5) { throw "$name ERC 执行失败" }
    $opts = @('--schematic-parity','--severity-all','--all-track-errors','--format','json','--exit-code-violations')
    & $cli pcb drc @opts -o "$dir/docs/drc-saved.json" "$base.kicad_pcb"
    "$name DRC saved $LASTEXITCODE"
    if ($LASTEXITCODE -notin 0,5) { throw "$name 已存铜区 DRC 执行失败" }
    & $cli pcb drc @opts --refill-zones -o "$dir/docs/drc.json" "$base.kicad_pcb"
    "$name DRC refill $LASTEXITCODE"
    if ($LASTEXITCODE -notin 0,5) { throw "$name 重填铜区 DRC 执行失败" }
}
```

退出码 5 表示检出违规。上面的循环保留报错并继续检查其他板。分别查看 DRC 的 `violations`、`unconnected_items` 和 `schematic_parity`。未使用 `--save-board`，重填铜只在内存中进行。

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
Pop-Location
$tmp
```

**阅读 Motor 检查结果**　先看 KiCad 原生报告，再对照功能引脚、位号关联和模型检查。`verify_schematic.py` 同时比较 2026-11-08 的历史基线。本次仍有 [4 项差异](../../../docs/validation.md#motor-修正范围)，其中一项预期 J1 未绑定模型。脚本的 `date`、`motor_pcb_update_pending` 和 `pcb_drc_run` 保留旧版含义。判断本次连通性请看刚导出的网表、`drc-saved.json` 和 `drc.json`。新增差异应另行定位。

**历史脚本** [verify_split.py](verify_split.py) 假设旧版 Expansion B1 的 J8/J9 和 C3，且会重写两板 BOM。上面的命令跳过它。B4-S 应使用当前网表、[98 触点表](../interface.csv)和[排针表](../../CoralC5-Expansion/docs/header_pinout.csv)复核。

| 工具 | 核对范围 |
| --- | --- |
| [verify_split.py](verify_split.py) | 历史 Core 和 Expansion B1 的编号焊盘、98 触点、84 路 GPIO、排针、USB 电阻与本地资源。读取 [legacy_baseline.json](../legacy_baseline.json)，重写这两板的 BOM 和检查报告 |
| [verify_schematic.py](../../CoralC5-Motor/tools/verify_schematic.py) | 调用 [verify_layout_pinplan.py](../../CoralC5-Motor/tools/verify_layout_pinplan.py)，比较 Motor 电路、规划基线、器件库与原生网表。旧 PDF 检查只核验快照 |
| [verify_functional_pinout.py](../../CoralC5-Motor/tools/verify_functional_pinout.py) | 对照 Core、Motor 两份新网表和 ST 引脚资料，重写功能 CSV 和检查报告 |
| [verify_pcb_sync.py](../../CoralC5-Motor/tools/verify_pcb_sync.py) | 按层次路径与符号 UUID 查找封装，检查关联和焊盘网络。报告保存在副本的 `docs/sync.json` |
| [verify_3d_models.py](../../CoralC5-Motor/tools/verify_3d_models.py) | 核对模型文件、绑定及来源记录，不能据此认定实物插合通过 |

`sexpr.py` 解析 KiCad 文件，`pin_functions.py` 读取本地 DS15137 复用表。检查日期以实际运行时间为准，部分脚本沿用引脚规划日期或旧的限制说明。结果和仍需处理的问题见[验证与待办](../../../docs/validation.md)。
