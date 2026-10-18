"""Write the placement-based pin-change report; check the input PCB stayed intact."""
from pathlib import Path
import json,csv,hashlib

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'docs/layout_review'
plan=json.loads((OUT/'pin_plan.json').read_text(encoding='utf-8'))
saved=json.loads((OUT/'saved_placement.json').read_text(encoding='utf-8'))
verified=json.loads((ROOT/'docs/verification.json').read_text(encoding='utf-8'))
rows=list(csv.DictReader((ROOT/'docs/header_pinout.csv').open(encoding='utf-8-sig')))
actual=hashlib.sha256((ROOT/'STM32C5A3VGT6.kicad_pcb').read_bytes()).hexdigest()
assert actual==plan['pcb_sha256'],'PCB has changed since the placement snapshot; review the new saved placement.'
lookup={(r['header'],int(r['pin'])):r for r in rows}

lines=['# A2 引脚调整说明','',
 '依据用户已保存的 PCB 布局调整原理图。主控 U1 中心为 (188.000, 84.000)mm，旋转 45°；J9 位于左侧，J8 位于右侧。网口/PHY 位于左下、microSD 位于下方、无线模块位于右下。',
 '',
 '**PCB 文件未修改，现有器件位置均未移动，也未执行布线。当前 PCB 文件仍保存 A1 网络；新的线序和外设连接已写入 A2 原理图。需要从原理图更新 PCB 后，才会显示新的飞线。**',
 '',
 '原理图和封装的器件标识保持稳定，沿用现有 U1、J8、J9 及其他器件；没有新增或删除实体器件。修改前的原理图、针脚表和说明保存在 `../before_layout_remap/`。',
 '',
 '## 排针顺序',
 '',
 '| 接口 | 板上位置 | GPIO 封装脚号方向 | 数量 |',
 '| --- | --- | --- | --- |',
 '| J9 | 左侧 | 76→100→1→25，跳过非 GPIO 专用脚 | 43 路 GPIO + 5 个电源针 |',
 '| J8 | 右侧 | 75→26，跳过非 GPIO 专用脚 | 43 路 GPIO + 5 个电源针 |',
 '',
 '以下为元件面顶视图，1/2 脚朝上，47/48 脚朝下。每格先列排针脚号，再列网络名和 MCU 封装脚号。星号表示经默认不装的零欧电阻预留，使用晶体时保持断开。',
 '',
 '| 排 | J9 左列（奇数） | J9 右列（偶数） | J8 左列（奇数） | J8 右列（偶数） |',
 '| --- | --- | --- | --- | --- |']
def cell(header,pin):
 r=lookup[header,pin];txt=f"{pin}: {r['net']}"
 if r['mcu_pin']:txt+=f" · U1.{r['mcu_pin']}"
 if r['series_link']:txt+=f" *({r['series_link']})"
 return txt
for row in range(24):
 odd=row*2+1;even=odd+1
 lines.append('| '+str(row+1)+' | '+' | '.join(cell(h,p) for h,p in [('J9',odd),('J9',even),('J8',odd),('J8',even)])+' |')
lines += ['',
 '两组接口的 44-48 脚均为 3.3V、GND、+5V_SYS、3.3V、GND。共 86 路 GPIO，其中 82 路直接连接，4 路晶体引脚经 R45-R48 预留。',
 '',
 '## 外设分配与固件变更',
 '',
 'SPI1 保留给 SD 卡，SCK/MISO/MOSI 集中在 PA5/PA6/PA7；无线模块改为 USART3，使用 PB10/PC4。网口优先选用芯片左侧的可用复用引脚；TX_EN 在 PA5 被 SPI1 占用后使用 PB13，LQFP100 的 RMII TXD1 使用 PB15。这两根发送信号仍需从右侧引出。',
 '',
 'PHY 中断 PH4、SD 检测 PA3、用户按键 PD2 分别使用 EXTI4、EXTI3、EXTI2，避免选择同一个外部中断线号。USB、SWD、晶体、BOOT0、用户按键和 LED 分配保留。外置天线继续通过 ESP32-C3 模块上的 MHF III 座连接。',
 '',
 '| 功能 | A1 GPIO | A2 GPIO | MCU 封装脚号 | 配置 |',
 '| --- | --- | --- | --- | --- |']
for c in plan['peripheral_connections']:
 lines.append(f"| {c['function']} | {c['previous_gpio']} | {c['gpio']} | {c['mcu_pin']} | "+(f"AF{c['af']}" if c['af']!='GPIO' else 'GPIO')+' |')
lines += ['',
 '固件需把无线 AT 驱动从 USART2 改为 USART3，并按上表更新 GPIO、复用和 EXTI 配置。ESP32-C3 内部 AT 串口仍为 GPIO6/GPIO7，独立下载串口仍为 GPIO20/GPIO21。SD 驱动仍用 SPI1；网口仍用 RMII、PHY 地址 0、外部 50MHz 时钟。当前任务未修改或烧录固件。',
 '',
 '## 核对结果',
 '',
 f"- KiCad ERC 为 {verified['erc_errors']} 错误、{verified['erc_warnings']} 警告，另通过 {verified['passed_checks']} 项连接及资源检查。",
 '- 两组排针全部 96 个针位已检查，86 路 GPIO 无遗漏；GPIO 顺序已与保存的 U1 焊盘坐标核对。',
 '- 14 项外设复用已按用户提供的 DS15137 Rev3 Table14 解析核对；100 个 MCU 封装脚号按 Table13 核对。',
 '- 115 个实体器件均保留封装和模型引用；U4、J3、Y3 仍使用已标注的通用替代外形模型。',
 '- 依据位置作了同侧分配和引脚排列；未进行实际布线、等长、信号完整性或时序验算。CSV 中的直线距离只作几何参考，不代表最终走线长度。',
 '',
 'PCB 输入文件 SHA-256（修改前后相同）：',
 '',
 '`'+actual+'`',
 '',
 '相关文件：`../header_pinout.csv`、`peripheral_pin_changes.csv`、`pin_plan.json`、`../STM32C5A3VGT6_Schematic.pdf`。',
 '']
(OUT/'引脚调整说明.md').write_text('\n'.join(lines),encoding='utf-8')
(OUT/'pcb_preservation.json').write_text(json.dumps({'before_sha256':plan['pcb_sha256'],'after_sha256':actual,'unchanged':True},indent=2),encoding='utf-8')
print('Saved layout-based pin report; PCB SHA-256 unchanged:',actual)
