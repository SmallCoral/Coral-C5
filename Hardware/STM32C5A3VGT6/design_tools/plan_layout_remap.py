"""Read the saved PCB placement at the user's request; never modify the board.

Emit a schematic pin plan and compare every alternate function with DS15137.
The schematic generator consumes the JSON plan, not the PCB file.
"""
from pathlib import Path
import json,math,hashlib,csv,re,shutil
from sexpr import parse,node,nodes,prop
from pin_functions import parse_alternate_functions

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/layout_review';OUT.mkdir(exist_ok=True)
BACKUP=ROOT/'docs/before_layout_remap';BACKUP.mkdir(exist_ok=True)
for src in [*ROOT.glob('*.kicad_sch'),ROOT/'DevBoard.kicad_sym',ROOT/'README_原理图说明.md',
            ROOT/'docs/header_pinout.csv',ROOT/'docs/design_manifest.json',
            ROOT/'design_tools/build_board.py',ROOT/'design_tools/verify_schematic.py']:
 dest=BACKUP/src.name
 if not dest.exists():shutil.copy2(src,dest)

pcb_file=ROOT/'STM32C5A3VGT6.kicad_pcb'
raw=pcb_file.read_bytes();pcb=parse(raw.decode('utf-8'))
parts={}
for fp in nodes(pcb,'footprint'):
 ref=prop(fp,'Reference')[2];at=node(fp,'at');x,y=map(float,at[1:3]);angle=float(at[3]) if len(at)>3 else 0
 pads={};r=math.radians(angle)
 for pad in nodes(fp,'pad'):
  pos=node(pad,'at');px,py=map(float,pos[1:3]);net=node(pad,'net')
  pads[pad[1]]={'xy':[round(x+px*math.cos(r)+py*math.sin(r),6),round(y-px*math.sin(r)+py*math.cos(r),6)],
                'net':net[-1] if net else None}
 parts[ref]={'at':[x,y,angle],'value':prop(fp,'Value')[2],'footprint':fp[1],'pads':pads}
snapshot={'board_file':str(pcb_file),'sha256':hashlib.sha256(raw).hexdigest(),'footprints':parts,
          'segments':len(nodes(pcb,'segment')),'vias':len(nodes(pcb,'via'))}
(OUT/'saved_placement.json').write_text(json.dumps(snapshot,ensure_ascii=False,indent=2),encoding='utf-8')

original=json.loads((BACKUP/'design_manifest.json').read_text(encoding='utf-8'))
pinmap={int(k):v for k,v in original['mcu_pinmap'].items()}
gpios=set(original['gpio_nets'])
previous={net[len(port)+1:]:port for port,net in original['gpio_nets'].items() if net!=port}
assigned={**previous,
 'ETH_CRS_DV':'PD1','ETH_RXD0':'PE4','ETH_RXD1':'PE5','ETH_TXD0':'PC10',
 'PHY_NRST':'PC0','PHY_INT':'PH4',
 'SD_MOSI':'PA7','SD_DETECT':'PA3',
 'WIFI_TX':'PB10','WIFI_RX':'PC4','WIFI_EN':'PC5','WIFI_BOOT':'PB0'}
assert len(set(assigned.values()))==len(assigned)

# Parse tokens and their AF-column positions from Table 14, including wrapped cells.
source=(ROOT/'docs/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf.txt').read_text(encoding='utf-8')
functions=parse_alternate_functions(source)

expected={
 'ETH_REFCLK':('ETH1_RMII_REF_CLK',10),'ETH_MDIO':('ETH1_MDIO',10),'ETH_MDC':('ETH1_MDC',10),
 'ETH_CRS_DV':('ETH1_RMII_CRS_DV',10),'ETH_RXD0':('ETH1_RMII_RXD0',10),'ETH_RXD1':('ETH1_RMII_RXD1',10),
 'ETH_TXD0':('ETH1_RMII_TXD0',10),'ETH_TXEN':('ETH1_RMII_TX_EN',10),'ETH_TXD1':('ETH1_RMII_TXD1',10),
 'SD_SCK':('SPI1_SCK',5),'SD_MISO':('SPI1_MISO',5),'SD_MOSI':('SPI1_MOSI',5),
 'WIFI_TX':('USART3_TX',7),'WIFI_RX':('USART3_RX',7)}
af_checks=[]
for fn,(signal,af) in expected.items():
 got=functions.get((assigned[fn],signal))
 assert got==af,(fn,assigned[fn],signal,got,af)
 af_checks.append({'function':fn,'gpio':assigned[fn],'signal':signal,'af':af,'source':'DS15137 Rev3 Table14'})

# GPIOs on each physical side are ordered by Y, following the 45-degree package perimeter.
center=parts['U1']['at'];headers={}
for ref in ['J8','J9']:
 side='left' if parts[ref]['at'][0]<center[0] else 'right'
 numbers=[n for n,p in pinmap.items() if p in gpios and (parts['U1']['pads'][str(n)]['xy'][0]<center[0])==(side=='left')]
 numbers.sort(key=lambda n:(parts['U1']['pads'][str(n)]['xy'][1],parts['U1']['pads'][str(n)]['xy'][0]))
 assert len(numbers)==43,(ref,len(numbers))
 assert parts[ref]['pads']['1']['xy'][1]<parts[ref]['pads']['47']['xy'][1]
 headers[ref]={'side':side,'gpio_pin_numbers':numbers,'gpio_order':[pinmap[n] for n in numbers],
               'power_pins':{44:'+3V3',45:'GND',46:'+5V_SYS',47:'+3V3',48:'GND'}}
assert len({n for h in headers.values() for n in h['gpio_pin_numbers']})==86

targets={'ETH_REFCLK':('R27','2'),'ETH_MDIO':('U4','12'),'ETH_MDC':('U4','13'),
 'ETH_CRS_DV':('U4','11'),'ETH_RXD0':('U4','8'),'ETH_RXD1':('U4','7'),
 'ETH_TXD0':('U4','17'),'ETH_TXEN':('U4','16'),'ETH_TXD1':('U4','18'),
 'PHY_NRST':('U4','15'),'PHY_INT':('U4','14'),'SD_CS':('J7','2'),'SD_SCK':('R43','1'),
 'SD_MISO':('J7','7'),'SD_MOSI':('R42','1'),'SD_DETECT':('J7','10'),
 'WIFI_TX':('R35','1'),'WIFI_RX':('R36','1'),'WIFI_EN':('R30','1'),'WIFI_BOOT':('R34','1')}
inverse={p:n for n,p in pinmap.items()};changes=[]
for fn,partpin in targets.items():
 old,new=previous[fn],assigned[fn];target=parts[partpin[0]]['pads'][partpin[1]]['xy']
 def distance(gpio):return round(math.dist(parts['U1']['pads'][str(inverse[gpio])]['xy'],target),2)
 changes.append({'function':fn,'previous_gpio':old,'previous_mcu_pin':inverse[old],
                 'gpio':new,'mcu_pin':inverse[new],'af':expected[fn][1] if fn in expected else 'GPIO',
                 'target':'.'.join(partpin),'old_straight_mm':distance(old),'new_straight_mm':distance(new)})
plan={'pcb_sha256':snapshot['sha256'],'mcu_position':center,'assignments':assigned,'headers':headers,
      'af_checks':af_checks,'peripheral_connections':changes,
      'note':'Placement-based schematic pin plan. The PCB file remains unchanged.'}
(OUT/'pin_plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
with (OUT/'peripheral_pin_changes.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=changes[0].keys());w.writeheader();w.writerows(changes)
print(json.dumps({'mcu':center,'headers':headers,'changed_peripheral_pins':sum(c['gpio']!=c['previous_gpio'] for c in changes),'validated_alternate_functions':len(af_checks)},ensure_ascii=False))
