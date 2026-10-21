# 双板检查工具

当前设计以两套 KiCad 工程为准，直接在 KiCad 中修改。一次性拆分和初始摆放脚本已随旧工程归档，避免重新生成时覆盖后续修改。

verify_split.py 检查两套工程的元件归属、全部编号焊盘网络（含未连接脚）、金手指、两组排针、供电与机械接点，并更新 BOM 和检查记录。已开始布线的板还检查铜线网络是否存在于原理图，报告实际布线阶段和焊盘数量。主动移除的历史元件在各板 design_manifest.json 的 retired_references 中注明原因；其余原始元件仍须保留。失败项会完整写入报告，脚本返回非零状态，不会沿用旧的通过记录。sexpr.py 负责解析 KiCad 文件，pin_functions.py 从本地 DS15137 文本读取复用功能。它们都在本目录，检查不再依赖已移出的单板工程。

接口按 C5-EDGE-2 的实际 MCU 焊盘坐标检查：下半信号对应正面 B 排，上半信号对应背面 A 排，各排从左到右排序。铜面以实际层集合判断，不能使用边缘连接器焊盘的 GetLayer() 返回值。两板接口合同、排针表中的金手指触点号也必须一致。

先用 KiCad CLI 对两套主原理图执行 ERC，并导出 kicadxml 格式的 docs/netlist.xml，再对 PCB 执行带 schematic-parity 的 JSON DRC。随后用 KiCad 10 自带的 Python 执行下面的检查。

```powershell
& "D:\KiCad\10.0\bin\python.exe" Hardware/Shared/design_tools/verify_split.py
```

检查脚本对应 B1 设计进行中的连通性检查，允许文档中列出的五处封装孔距问题，未连接项和布线过程中的悬空线端在原生 DRC 报告中保留，悬空线端不计作器件摆放碰撞，不能作为制板放行检查。后续调整电路后，应同步修改对应功能连接条件。原单板的 115 个器件位号基线和 PCB 哈希保存在 Shared/legacy_baseline.json，归档时已经核对旧 PCB 内容。Python 示例路径应按本机 KiCad 安装位置调整。
