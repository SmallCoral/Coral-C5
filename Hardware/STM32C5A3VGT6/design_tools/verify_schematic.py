"""Electrical and resource audits beyond ERC; uses schematic/netlist/library files only."""
from pathlib import Path
import json,csv,re,xml.etree.ElementTree as ET
from collections import Counter,defaultdict
from sexpr import *
from pin_functions import parse_alternate_functions

ROOT=Path(__file__).resolve().parents[1]
manifest=json.loads((ROOT/'docs/design_manifest.json').read_text(encoding='utf-8'))
resources=json.loads((ROOT/'docs/resource_audit.json').read_text(encoding='utf-8'))
tree=ET.parse(ROOT/'docs/netlist.xml')
net_by_pin={};nets={}
for net in tree.findall('./nets/net'):
 name=net.attrib['name'];members={(n.attrib['ref'],n.attrib['pin']) for n in net.findall('node')}
 nets[name]=members
 for pin in members:
  assert pin not in net_by_pin,pin
  net_by_pin[pin]=name
checks=[]
def same(title,*pins):
 names=[net_by_pin[p] for p in pins]
 assert len(set(names))==1,(title,list(zip(pins,names)))
 checks.append(title)
def distinct(title,*pins):
 names=[net_by_pin[p] for p in pins]
 assert len(set(names))==len(pins),(title,list(zip(pins,names)))
 checks.append(title)

same('USB DM contacts and ESD input',('J2','A7'),('J2','B7'),('U3','1'))
same('USB DP contacts and ESD input',('J2','A6'),('J2','B6'),('U3','3'))
distinct('USB D+ and D- are separate',('J2','A7'),('J2','A6'))
same('USB DM ESD output and resistor',('U3','6'),('R3','1'))
same('USB DP ESD output and resistor',('U3','4'),('R4','1'))
same('USB DM MCU',('R3','2'),('U1','70'))
same('USB DP MCU',('R4','2'),('U1','71'))
same('USB CC1 5.1k',('J2','A5'),('R1','1'))
same('USB CC2 5.1k',('J2','B5'),('R2','1'))
distinct('CC1 CC2 ground isolation',('J2','A5'),('J2','B5'),('J2','A1'))
same('USB VBUS sense divider',('R52','2'),('R53','1'),('U1','68'))
distinct('USB VBUS and sense and ground distinct',('J2','A4'),('U1','68'),('J2','A1'))
same('STM32 VCAP is capacitor only',('U1','48'),('C7','1'))
same('VREF supply after link',('U1','21'),('C14','1'),('C15','1'),('R5','2'))
same('Reset pin switch and RC',('U1','14'),('SW1','1'),('C16','1'),('R6','2'))
same('User key moved away from PC13 per ES0677',('U1','83'),('SW5','1'),('R49','2'))
same('BOOT0 PH2 pin94',('U1','94'),('SW2','1'),('R7','1'))
same('SWDIO',('U1','72'),('J12','2'))
same('SWCLK',('U1','76'),('J12','3'))
same('SWD target voltage reference',('U1','11'),('J12','1'))
same('SWD ground',('U1','10'),('J12','4'))
distinct('All four SWD contacts separate',('J12','1'),('J12','2'),('J12','3'),('J12','4'))

for title,mp,pp in [('RMII RXD0','3','8'),('RMII RXD1','4','7'),('RMII CRS_DV','82','11'),('MDIO','25','12'),('MDC','16','13'),('RMII TXD0','78','17'),('RMII TXD1','54','18'),('RMII TXEN','52','16'),('PHY RESET','15','15'),('PHY IRQ','19','14')]:same(title,('U1',mp),('U4',pp))
same('50 MHz source both damping resistor inputs',('Y3','3'),('R26','1'),('R27','1'))
same('PHY external clock input',('R26','2'),('U4','5'))
same('MCU external RMII clock',('R27','2'),('U1','24'))
for ph,jp,rp in [('21','1','R17'),('20','2','R18'),('23','3','R19'),('22','6','R20')]:same('Ethernet differential '+ph,('U4',ph),('J3',jp),(rp,'2'))
same('RJ45 center taps and analog supply',('J3','4'),('J3','5'),('U4','1'),('U4','19'),('FB1','2'))
same('PHY core decoupling',('U4','6'),('C25','1'),('C26','1'))
distinct('PHY core and analog and digital and ground rails distinct',('U4','6'),('U4','1'),('U4','9'),('U4','25'))
same('PHY bias',('U4','24'),('R25','1'))
for pin,r in [('8','R10'),('7','R11'),('11','R12')]:same('PHY MODE strap '+pin,('U4',pin),(r,'2'))
same('PHY address zero strap',('U4','10'),('R13','1'))
same('LED1 regulator-on strap',('U4','3'),('R23','1'),('R21','1'))
same('LED1 anode resistor',('R21','2'),('J3','12'))
same('LED1 cathode ground',('J3','11'),('U4','25'))
same('LED2 cathode INTSEL',('U4','2'),('J3','10'),('R24','1'))
same('LED2 anode resistor',('J3','9'),('R22','1'))
same('RJ45 pin8 direct ground per Hanrun A/2 page1',('J3','8'),('U4','25'))
distinct('RJ45 metal shield remains RC coupled',('J3','SH'),('J3','8'))

same('SD SPI clock damping input',('U1','30'),('R43','1'))
same('SD SPI clock card',('R43','2'),('J7','5'))
same('SD SPI MOSI damping input',('U1','32'),('R42','1'))
same('SD SPI MOSI card',('R42','2'),('J7','3'),('R39','2'))
same('SD SPI MISO card',('U1','31'),('J7','7'),('R40','2'))
same('SD SPI CS card',('U1','29'),('J7','2'),('R38','2'))
same('SD detect switch signal',('U1','26'),('J7','10'),('R44','2'))
same('SD detect switch ground',('J7','9'),('J7','6'),('J7','SH'))
distinct('SD CLK MOSI MISO CS DETECT all separate',('J7','5'),('J7','3'),('J7','7'),('J7','2'),('J7','10'))
same('WiFi STM32 TX link input',('U1','47'),('R35','1'))
same('WiFi default AT RX GPIO6',('R35','2'),('U5','20'))
same('WiFi STM32 RX link input',('U1','33'),('R36','1'))
same('WiFi default AT TX GPIO7',('R36','2'),('U5','21'))
distinct('WiFi AT and download UART pins separate',('U5','20'),('U5','21'),('U5','30'),('U5','31'))
same('WiFi download TX',('U5','31'),('J4','3'))
same('WiFi download RX',('U5','30'),('J4','4'))
same('WiFi EN RC',('U5','8'),('C32','1'),('R29','2'),('R30','2'),('SW3','1'),('J4','5'))
same('WiFi boot strap',('U5','23'),('R33','2'),('R34','2'),('SW4','1'),('J4','6'))
distinct('WiFi power, ground, enable, straps and AT UART isolated',('U5','3'),('U5','1'),('U5','8'),('U5','5'),('U5','22'),('U5','23'),('U5','20'),('U5','21'))
same('WiFi host enable control resistor',('U1','34'),('R30','1'))
same('WiFi host boot control resistor',('U1','35'),('R34','1'))
same('5V external input diode anode',('J1','1'),('D1','2'))
same('Buck input and isolated power sources',('D1','1'),('D2','1'),('U2','3'),('U2','2'),('C2','1'),('C3','1'))
same('Buck output feedback and load supply',('L1','2'),('U2','1'),('C4','1'),('C5','1'),('U1','11'),('U5','3'),('J7','4'))
same('Buck switch and bootstrap return',('U2','5'),('L1','1'),('C1','2'))
same('Buck bootstrap supply capacitor',('U2','6'),('C1','1'))
distinct('Buck input output switching bootstrap and ground isolated',('U2','3'),('U2','1'),('U2','5'),('U2','6'),('U2','4'))

# Inspect KiCad's exported connectivity, including every capacitor in the eight
# visibly paralleled groups. ERC alone cannot detect a passive bank on a wrong net.
for title,refs,positive,negative in [
 ('buck input',['C2','C3'],('U2','3'),('U2','4')),
 ('buck output',['C4','C5'],('U1','11'),('U1','10')),
 ('MCU supply',['C8','C9','C10','C11','C12','C13'],('U1','11'),('U1','10')),
 ('MCU reference',['C14','C15'],('U1','21'),('U1','20')),
 ('PHY analog',['C21','C22','C23'],('U4','1'),('U4','25')),
 ('PHY core',['C25','C26'],('U4','6'),('U4','25')),
 ('wireless supply',['C29','C30','C31'],('U5','3'),('U5','1')),
 ('SD supply',['C33','C34'],('J7','4'),('J7','6')),
]:
 same('Parallel bank '+title+' supply',positive,*[(ref,'1') for ref in refs])
 same('Parallel bank '+title+' ground',negative,*[(ref,'2') for ref in refs])

# Every MCU GPIO is a distinct net and has one expansion-header contact.
gpio=manifest['gpio_nets'];mp={int(n):p for n,p in manifest['mcu_pinmap'].items()}
gpiopins=[('U1',str(n)) for n,p in mp.items() if p in gpio]
distinct('All 86 MCU GPIO nets separate',*gpiopins)
distinct('GPIOs separate from both power rails',*gpiopins,('U1','11'),('U1','10'))
rows=list(csv.DictReader((ROOT/'docs/header_pinout.csv').open(encoding='utf-8-sig')))
assert len(rows)==96 and Counter(r['header'] for r in rows)=={'J8':48,'J9':48}
assert len({(r['header'],r['pin']) for r in rows})==96
assert all({int(r['pin']) for r in rows if r['header']==h}==set(range(1,49)) for h in ['J8','J9'])
checks.append('Exactly two 2x24 headers with 96 unique contacts')
for row in rows:
 if row['mcu_pin']:
  raw=mp[int(row['mcu_pin'])]
  if raw not in ['PH0','PH1','PC14','PC15']:same('Header '+row['header']+'.'+row['pin'],('U1',row['mcu_pin']),(row['header'],row['pin']))
  else:
   link=row['series_link'];close='2' if int(row['pin'])%2 else '1'
   same('Clock header link '+row['header']+'.'+row['pin'],(link,close),(row['header'],row['pin']))
   distinct('Clock header isolated before DNP link '+row['header']+'.'+row['pin'],('U1',row['mcu_pin']),(row['header'],row['pin']))
 else:
  source={'GND':('U1','10'),'+3V3':('U1','11'),'+5V_SYS':('U2','3')}[row['net']]
  same('Header power '+row['header']+'.'+row['pin'],source,(row['header'],row['pin']))
assert len({r['mcu_pin'] for r in rows if r['mcu_pin']})==86
placement=json.loads((ROOT/'docs/layout_review/saved_placement.json').read_text(encoding='utf-8'))['footprints']
cx=placement['U1']['at'][0]
for header in ['J8','J9']:
 is_left=placement[header]['at'][0]<cx
 expected=[n for n,p in mp.items() if p in gpio and (placement['U1']['pads'][str(n)]['xy'][0]<cx)==is_left]
 expected.sort(key=lambda n:(placement['U1']['pads'][str(n)]['xy'][1],placement['U1']['pads'][str(n)]['xy'][0]))
 actual=[int(r['mcu_pin']) for r in sorted((r for r in rows if r['header']==header and r['mcu_pin']),key=lambda r:int(r['pin']))]
 assert actual==expected,(header,actual,expected)
 checks.append('Header '+header+' follows physical package pin order from top to bottom')
for pin,r in [('12','R45'),('13','R46'),('8','R47'),('9','R48')]:
 assert any(c['ref']==r and c['dnp'] for p in manifest['pages'] for c in p['components'])
 assert net_by_pin[('U1',pin)] in [net_by_pin[(r,'1')],net_by_pin[(r,'2')]]

# Check the full MCU pin-number map against the supplied datasheet Table13.
source=(ROOT/'docs/sources/DS15137_STM32C5Axxx_Datasheet_Rev3.pdf.txt').read_text(encoding='utf-8')
parsed={}
for line in source.splitlines():
 m=re.match(r'^\s*'+r'(-|\d+)\s+'*8+r'(\S+)\s+(I/O|S)\s',line)
 if m and m.group(7)!='-':
  raw=m.group(9);mname=re.match(r'P[A-Z]\d+',raw)
  parsed[int(m.group(7))]=mname.group(0) if mname else raw
assert parsed==mp,[(n,parsed.get(n),mp.get(n)) for n in set(parsed)|set(mp) if parsed.get(n)!=mp.get(n)]
checks.append('All 100 MCU pin numbers match DS15137 Table13')
af_table=parse_alternate_functions(source)
plan=json.loads((ROOT/'docs/layout_review/pin_plan.json').read_text(encoding='utf-8'))
for item in plan['af_checks']:
 assert af_table[(item['gpio'],item['signal'])]==item['af']
 checks.append('Datasheet AF '+item['gpio']+' '+item['signal']+' AF'+str(item['af']))
assert len({int(plan['assignments'][fn][2:]) for fn in ['PHY_INT','SD_DETECT','USER_KEY']})==3
checks.append('PHY IRQ, SD detect and user key use separate EXTI line numbers')

res={x['local']:x for x in resources}
symbolroot=parse((ROOT/'DevBoard.kicad_sym').read_text(encoding='utf-8'));syms={s[1]:s for s in nodes(symbolroot,'symbol')}
physical={c.attrib['ref']:c for c in tree.findall('./components/comp') if not c.attrib['ref'].startswith('#')}
byref=defaultdict(list)
for p in manifest['pages']:
 for c in p['components']:
  if not c['ref'].startswith('#'):byref[c['ref']].append(c)
for ref,instances in byref.items():
 fp=instances[0]['fp'];assert fp in res,(ref,fp)
 pins=set()
 for ins in instances:pins.update(ins['pins'])
 assert pins==set(res[fp]['pads']),(ref,pins-set(res[fp]['pads']),set(res[fp]['pads'])-pins)
 for model in res[fp]['models']:assert (ROOT/'Models'/model['file']).exists()
checks.append('All physical symbol pin numbers match footprint pads')
free_text=0
for p in manifest['pages']:
 page=parse((ROOT/p['file']).read_text(encoding='utf-8'))
 for t in nodes(page,'text'):
  f=node(node(t,'effects'),'font');assert node(f,'size')[1:]==[Atom('2.54'),Atom('2.54')]
  assert node(f,'face') is None
  free_text+=1
checks.append('All independent notes use default font and 100mil')
erc=json.loads((ROOT/'docs/erc.json').read_text(encoding='utf-8'))
violations=[v for s in erc['sheets'] for v in s['violations']]
assert not violations,violations
baseline=json.loads((ROOT/'docs/original_project/STM32C5A3VGT6.kicad_pro').read_text(encoding='utf-8'))
assert {r['key'] for r in erc['ignored_checks']}=={k for k,v in baseline['erc']['rule_severities'].items() if v=='ignore'}
current_project=json.loads((ROOT/'STM32C5A3VGT6.kicad_pro').read_text(encoding='utf-8'))
# KiCad may save sheet indexes and other project metadata while the user works.
# Preserve that state and compare the ERC settings rather than the entire file.
assert current_project['erc']==baseline['erc']
assert not current_project['erc']['erc_exclusions']
checks.append('Original project ERC configuration preserved, no added exclusions')
result={'passed_checks':len(checks),'checks':checks,'erc_errors':0,'erc_warnings':0,'ignored_checks':erc['ignored_checks'],'schematic_pages':len(manifest['pages']),'physical_components':len(byref),'footprint_bound':len(byref),'model_bound':len(byref),'local_footprint_types':len(res),'independent_chinese_notes_100mil':free_text,
 'generic_model_components':[ref for ref,ins in byref.items() if any(m['generic_substitute'] for m in res[ins[0]['fp']]['models'])],
 'layout_reference_sha256':plan['pcb_sha256'],'verified_alternate_functions':len(plan['af_checks'])}
(ROOT/'docs/verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
with (ROOT/'docs/BOM.csv').open('w',encoding='utf-8-sig',newline='') as f:
 writer=csv.writer(f);writer.writerow(['Reference','Value','Footprint','DNP','3D_model'])
 for ref,ins in sorted(byref.items(),key=lambda x:(re.match(r'\D+',x[0])[0],int(re.search(r'\d+',x[0])[0]))):
  c=ins[0];writer.writerow([ref,c['value'],c['fp'],c['dnp'],';'.join(m['file'] for m in res[c['fp']]['models'])])
print(json.dumps({k:v for k,v in result.items() if k!='checks'},ensure_ascii=False))
