from pathlib import Path
from html import escape
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent
NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)
root = ET.parse(OUT / 'core-top-original.svg').getroot()
native = ''.join(ET.tostring(c, encoding='unicode') for c in root if c.tag == f'{{{NS}}}g')

def text(x, y, value, size=25, color='#173947', weight=400, anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>'

def panel(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="white" stroke="#d6e3e6" stroke-width="2"/>'

def pcb(x, y, w, h, view):
    a,b,c,d = view
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{a} {b} {c} {d}"><rect x="{a}" y="{b}" width="{c}" height="{d}" fill="#10272c"/>{native}</svg>'

def arrow(points, color):
    return f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3.5" stroke-linejoin="round" marker-end="url(#{"minus" if color==BLUE else "plus"})"/>'

def pad_label(x,y,n,color,r=30):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" fill-opacity="0.18" stroke="{color}" stroke-width="3"/>' + text(x,y+9,str(n),27,'#ffffff',700,'middle')

BLUE='#168be5'
ORANGE='#db5932'
s = [f'<svg xmlns="{NS}" xmlns:xlink="http://www.w3.org/1999/xlink" width="1800" height="1280" viewBox="0 0 1800 1280">',
 '<defs><marker id="minus" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#168be5"/></marker><marker id="plus" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#db5932"/></marker></defs>',
 '<rect width="1800" height="1280" fill="#f1f6f7"/>',
 '<g font-family="Microsoft YaHei, Noto Sans CJK SC, sans-serif">',
 text(44,55,'Core LED 焊接方向',38,weight=700),
 text(45,99,'元件面俯视 · USB 接口在右侧 · 金手指在下方 · 图中方向与 PCB 一致',25,'#516e79'),
 panel(40,132,800,916),panel(865,132,895,420),panel(865,576,895,472),
 text(69,178,'定位图｜当前 PCB 的丝印与焊盘开窗',27,weight=700),
 pcb(70,205,740,544,(0,0,69.977,51.435)),
 '<circle cx="408.78" cy="286.30" r="17" fill="none" stroke="#40dbe0" stroke-width="4"/>',
 '<circle cx="712.49" cy="432.40" r="17" fill="none" stroke="#40dbe0" stroke-width="4"/>',
 '<rect x="445" y="221" width="155" height="39" rx="8" fill="#10272c" stroke="#40dbe0" stroke-width="2"/>',
 text(458,248,'D4 红色灯',23,'#6ce6e7',700),
 '<path d="M445 249 L421 270" fill="none" stroke="#40dbe0" stroke-width="2.5"/>',
 '<rect x="652" y="377" width="155" height="39" rx="8" fill="#10272c" stroke="#40dbe0" stroke-width="2"/>',
 text(665,404,'D3 黄绿灯',23,'#6ce6e7',700),
 '<path d="M713 416 L713 415" fill="none" stroke="#40dbe0" stroke-width="2.5"/>',
 text(684,606,'USB 接口 →',21,'#6ce6e7',700),
 text(76,805,'两颗 LED 的焊盘定义相同',27,weight=700),
 text(76,852,'蓝色 1 脚 = K = 负极，接 GND',26,BLUE,700),
 text(76,896,'橙色 2 脚 = A = 正极',26,ORANGE,700),
 text(76,967,'黄色三边框：封口短边在负极一端。',25),
 text(76,1008,'开口端对应正极。',25),
 text(895,177,'D3｜黄绿色电源灯',29,weight=700),
 text(895,215,'左负，右正',23,'#516e79'),
 pcb(1050,205,550,300,(58.8,20.6,4.4,2.4)),
 pad_label(1195.3125,317.5,1,BLUE),pad_label(1392.1875,317.5,2,ORANGE),
 text(892,286,'负极 K（−）',25,BLUE,700),text(892,322,'1 脚 / GND',21,BLUE),
 arrow('1020,339 1120,339 1163,323',BLUE),
 text(1594,286,'正极 A（+）',25,ORANGE,700),text(1594,322,'2 脚',21,ORANGE),
 arrow('1590,340 1462,340 1424,324',ORANGE),
 text(895,526,'丝印封口在左侧，LED 的阴极 K 朝左。',24,weight=700),
 text(895,622,'D4｜红色用户灯',29,weight=700),
 text(895,661,'左上负，右下正',23,'#516e79'),
 pcb(1110,630,400,400,(30.05,5.55,4.6,4.6)),
 pad_label(1234.066,767.443,1,BLUE,26),pad_label(1330.039,864.2858,2,ORANGE,26),
 text(900,749,'负极 K（−）',25,BLUE,700),text(900,785,'1 脚 / GND',21,BLUE),
 arrow('1055,758 1158,758 1207,765',BLUE),
 text(1550,862,'正极 A（+）',25,ORANGE,700),text(1550,898,'2 脚',21,ORANGE),
 arrow('1530,876 1404,876 1359,868',ORANGE),
 '<rect x="890" y="987" width="840" height="45" fill="white"/>',
 text(895,1020,'丝印封口在左上，LED 的阴极 K 朝左上。',24,weight=700),
 '<rect x="40" y="1073" width="1720" height="166" rx="18" fill="#e3eef1"/>',
 text(68,1116,'焊接：先确认 LED 实物的阴极 K，再把 K 对准图中的蓝色 1 脚。',27,weight=700),
 text(68,1160,'LED 本体色点、缺口或背面符号的含义，需要按实际购买型号确认；图中未假设本体标记。',23),
 text(68,1204,'黄色线 = PCB 原始丝印　紫色块 = 焊盘开窗　蓝色标注 = 负极　橙色标注 = 正极',23),
 text(44,1262,'依据当前 CoralC5-Core.kicad_pcb 的 F.SilkS / F.Mask 直接绘制 · KiCad 10.0.6 · 2026-11-05',17,'#607b85'),
 '</g></svg>']
(OUT/'Core_LED_焊接方向.svg').write_text(''.join(s),encoding='utf-8')
print('SVG saved:', OUT/'Core_LED_焊接方向.svg')
