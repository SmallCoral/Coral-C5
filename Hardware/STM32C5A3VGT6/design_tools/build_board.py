"""Generate the development-board schematics and resource bindings only."""
from schematic import *
from pathlib import Path
import shutil,csv

lib=Library()
R=lib.use('Device','R');C=lib.use('Device','C');L=lib.use('Device','L');LED=lib.use('Device','LED')
D=lib.use('Device','D_Schottky');SW=lib.use('Switch','SW_Push');J2=lib.use('Connector_Generic','Conn_01x02')
J6=lib.use('Connector_Generic','Conn_01x06');JH=lib.use('Connector_Generic','Conn_02x24_Odd_Even');JSWD=lib.use('Connector_Generic','Conn_01x04')
# Extra schematic row spacing keeps the adjacent oscillator isolation links legible.
# This only changes the project symbol drawing; the physical footprint stays 2.54 mm.
for sub in nodes(lib.symbol(JH),'symbol'):
 for pin in nodes(sub,'pin'):
  at=node(pin,'at');at[2]=a(float(at[2])*2)
 for rect in nodes(sub,'rectangle'):
  for key in ['start','end']:
   at=node(rect,key);at[2]=a(float(at[2])*2)
JP=lib.use('Jumper','Jumper_2_Open');XTAL=lib.use('Device','Crystal_GND24');LSE=lib.use('Device','Crystal')
USB=lib.use('Connector','USB_C_Receptacle_USB2.0_16P');ESD=lib.use('Power_Protection','USBLC6-2SC6')
BUCK=lib.use('Regulator_Switching','AP63203WU');PHY=lib.use('Interface_Ethernet','LAN8720A')
SD=lib.use('Connector','Micro_SD_Card_Det_Hirose_DM3AT');XO=lib.use('Oscillator','ASE-xxxMHz')
FLAG=lib.use('power','PWR_FLAG')
# VDDCR is the internal 1.2 V regulator output when REGOFF is low.
for sub in nodes(lib.symbol(PHY),'symbol'):
 for pin in nodes(sub,'pin'):
  if node(pin,'number')[1]=='6':pin[1]=a('power_out')

FP_R='Resistor_SMD:R_0603_1608Metric';FP_C='Capacitor_SMD:C_0603_1608Metric'
FP_C1206='Capacitor_SMD:C_1206_3216Metric';FP_H='Connector_PinHeader_2.54mm:PinHeader_2x24_P2.54mm_Vertical'
FP_J2='Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical';FP_J6='Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical'
FP_SW='Button_Switch_THT:SW_PUSH_6mm';FP_LED='LED_SMD:LED_0603_1608Metric';FP_XTAL='Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm'
FP_SD='Connector_Card:microSD_HC_Hirose_DM3AT-SF-PEJM5';FP_RJ='Connector_RJ:RJ45_Hanrun_HR911105A_Horizontal'
FP_USB='Connector_USB:USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal'

# MCU LQFP100 pin numbers transcribed from DS15137 Rev3, Table13; verified again by an independent table parser.
PINMAP={1:'PE2',2:'PE3',3:'PE4',4:'PE5',5:'PE6',6:'PH15',7:'PC13',8:'PC14',9:'PC15',10:'VSS',11:'VDD',12:'PH0',13:'PH1',14:'NRST',15:'PC0',16:'PC1',17:'PC2',18:'PC3',19:'PH4',20:'VREF-',21:'VREF+',22:'PH5',23:'PA0',24:'PA1',25:'PA2',26:'PA3',27:'VSS',28:'VDD',29:'PA4',30:'PA5',31:'PA6',32:'PA7',33:'PC4',34:'PC5',35:'PB0',36:'PB1',37:'PB2',38:'PE7',39:'PE8',40:'PE9',41:'PE10',42:'PE11',43:'PE12',44:'PE13',45:'PE14',46:'PE15',47:'PB10',48:'VCAP',49:'VSS',50:'VDD',51:'PB12',52:'PB13',53:'PB14',54:'PB15',55:'PD8',56:'PD9',57:'PD10',58:'PD11',59:'PD12',60:'PD13',61:'PD14',62:'PD15',63:'PC6',64:'PC7',65:'PC8',66:'PC9',67:'PA8',68:'PA9',69:'PA10',70:'PA11',71:'PA12',72:'PA13',73:'PH3',74:'VSS',75:'VDD',76:'PA14',77:'PA15',78:'PC10',79:'PC11',80:'PC12',81:'PD0',82:'PD1',83:'PD2',84:'PD3',85:'PD4',86:'PD5',87:'PD6',88:'PD7',89:'PB3',90:'PB4',91:'PB5',92:'PB6',93:'PB7',94:'PH2',95:'PB8',96:'PB9',97:'PE0',98:'PE1',99:'VSS',100:'VDD'}
PLAN=json.loads((ROOT/'docs/layout_review/pin_plan.json').read_text(encoding='utf-8'))
ASSIGN=PLAN['assignments']
FNS={gpio:fn for fn,gpio in ASSIGN.items()}
assert len(FNS)==len(ASSIGN)
NET={p:p+'_'+FNS[p] if p in FNS else p for p in PINMAP.values() if p.startswith('P')}
SIG={fn:NET[gpio] for fn,gpio in ASSIGN.items()}
MCU_UNITS=[]
for port in ['A','B','C','D','E','H']:
 pins=sorted(((no,p,'bidirectional') for no,p in PINMAP.items() if p.startswith('P'+port)),key=lambda r:int(r[1][2:]))
 if port=='C':pins=[r for r in pins if r[1] not in ['PC14','PC15']]
 if port=='H':pins.extend([(8,'PC14 / OSC32_IN','bidirectional'),(9,'PC15 / OSC32_OUT','bidirectional')])
 spec={'w':25.4,'h':len(pins)*2.54+7.62,'left':pins}
 if port=='H':spec['left']=[r for r in pins if r[0]!=94];spec['right']=[(94,'PH2 / BOOT0','bidirectional')]
 MCU_UNITS.append(spec)
MCU_UNITS.append({'w':30.48,'h':25.4,'left':[(11,'VDD','power_in'),(28,'VDD','power_in'),(50,'VDD','power_in'),(75,'VDD','power_in'),(100,'VDD','power_in'),(21,'VREF+','power_in'),(14,'NRST','input')],
 'right':[(10,'VSS','power_in'),(27,'VSS','power_in'),(49,'VSS','power_in'),(74,'VSS','power_in'),(99,'VSS','power_in'),(20,'VREF-','power_in'),(48,'VCAP','power_out')]})
MCU=lib.custom('STM32C5A3VGT6','U',MCU_UNITS,'Package_QFP:LQFP-100_14x14mm_P0.5mm','https://www.st.com/resource/en/datasheet/stm32c5a3vg.pdf')

ESP_GND=[1,2,11,14,*range(36,54)]
ESP_NC=[4,7,9,10,15,17,24,25,28,29,32,33,34,35]
esp_left=[(8,'EN','input'),(5,'GPIO2 / STRAP','bidirectional'),(22,'GPIO8 / STRAP','bidirectional'),(23,'GPIO9 / BOOT','bidirectional'),(20,'GPIO6 / AT_RX','bidirectional'),(21,'GPIO7 / AT_TX','bidirectional'),(26,'GPIO18 / USB_D-','bidirectional'),(27,'GPIO19 / USB_D+','bidirectional')]
esp_right=[(12,'GPIO0','bidirectional'),(13,'GPIO1','bidirectional'),(6,'GPIO3','bidirectional'),(18,'GPIO4 / AT_RTS','bidirectional'),(19,'GPIO5 / AT_CTS','bidirectional'),(30,'GPIO20 / U0RXD','input'),(31,'GPIO21 / U0TXD','output'),(16,'GPIO10','bidirectional')]
ESP=lib.custom('ESP32-C3-MINI-1U-N4X','U',[{'w':45.72,'h':30.48,'left':esp_left,'right':esp_right,'top':[(3,'3V3','power_in')],'bottom':[(i,'GND','power_in') for i in ESP_GND]},
 {'w':20.32,'h':43.18,'left':[(i,'NC','no_connect') for i in ESP_NC]}], 'Espressif:ESP32-C3-MINI-1U','https://documentation.espressif.com/esp32-c3-mini-1_datasheet_en.pdf')
RJ=lib.custom('HR911105A','J',[{'w':27.94,'h':45.72,'left':[(1,'TD+','passive'),(2,'TD-','passive'),(3,'RD+','passive'),(6,'RD-','passive'),(4,'TCT','passive'),(5,'RCT','passive'),(7,'NC','no_connect'),(8,'CHASSIS','passive'),(12,'LED1_A','passive'),(11,'LED1_K','passive'),(9,'LED2_A','passive'),(10,'LED2_K','passive')],
 'right':[('SH','SHIELD','passive')]}],FP_RJ,'https://www.hanrun.com/rj45_100/154.html')

pages=[]
def page(file,title,num):
 p=Page(lib,file,title,num);pages.append(p);return p
def rail(p,name,pt,side='right',length=5.08):return p.net(name,pt,side,length,global_=True)
def resistor(p,ref,val,x,y,angle=0,fp=FP_R,dnp=False):return p.place(R,ref,val,x,y,angle,fp=fp,dnp=dnp)
def capacitor(p,ref,val,x,y,fp=FP_C):return p.place(C,ref,val,x,y,fp=fp)
def powercap(p,ref,val,x,y,top='+3V3',fp=FP_C):
 q=capacitor(p,ref,val,x,y,fp);rail(p,top,q['1'],'left');rail(p,'GND',q['2'],'left');return q
def pull(p,ref,val,x,y,signal,up=True):
 r=resistor(p,ref,val,x,y);rail(p,'+3V3' if up else 'GND',r['1'],'left');rail(p,signal,r['2'],'right');return r
def port(p,name,pt,side='left',shape='bidirectional'):
 return p.net(name,pt,side,7.62,hier=True,shape=shape)
def connect(p,p1,p2,x=None):align_wire(p,p1,p2,x)

def drop_rail(p,name,pt,side='left',length=5.08):
 # Remove only the short power-label branch created for this exact pin.
 dx={'left':-length,'right':length,'up':0,'down':0}[side]
 dy={'left':0,'right':0,'up':-length,'down':length}[side]
 end=(round(pt[0]+dx,6),round(pt[1]+dy,6))
 keep=[]
 for item in p.items:
  if item[0]==a('wire'):
   ends=[tuple(map(float,x[1:3])) for x in nodes(node(item,'pts'),'xy')]
   if set(ends)=={pt,end}:continue
  if item[0]==a('global_label') and item[1]==name and tuple(map(float,node(item,'at')[1:3]))==end:continue
  keep.append(item)
 p.items=keep

def cap_bank(p,refs,supply,top_y,bottom_y):
 caps=[next(c for c in p.components if c['ref']==ref) for ref in refs]
 xs=sorted(c['pins']['1'][0] for c in caps)
 for cap in caps:
  for pin,net,bus_y in [('1',supply,top_y),('2','GND',bottom_y)]:
   pt=cap['pins'][pin];drop_rail(p,net,pt)
   p.wire(pt,(pt[0],bus_y))
 for bus_y,net in [(top_y,supply),(bottom_y,'GND')]:
  p.wire((xs[0],bus_y),(xs[-1],bus_y))
  for x in xs[1:-1]:p.junction((x,bus_y))
  rail(p,net,(xs[0],bus_y),'left')
 return (xs[0],top_y),(xs[-1],top_y)

# Page 2: 5 V input with USB back-feed isolation, 3.3 V / 2 A buck, native USB FS.
p=page('02_Power_USB.kicad_sch','电源输入、三点三伏降压与原生 USB',2)
p.text('外部五伏为满载主电源，USB 供电跳帽默认断开',20,15)
j=p.place(J2,'J1','5V INPUT / 2A',35.56,50.8,fp=FP_J2)
rail(p,'GND',j['2'],'left')
d=p.place(D,'D1','SS34',68.58,50.8,180,fp='Diode_SMD:D_SMC')
connect(p,j['1'],d['A'] if 'A' in d else d['2'])
rail(p,'+5V_SYS',d['K'] if 'K' in d else d['1'])
u=p.place(BUCK,'U2','AP63203WU-7',139.7,60.96)
rail(p,'+5V_SYS',u['3'],'left')
connect(p,u['2'],(119.38,63.5));connect(p,(119.38,63.5),(119.38,58.42));p.junction((119.38,58.42));p.wire((119.38,58.42),u['3'])
rail(p,'GND',u['4'],'left')
l=p.place(L,'L1','6.8uH / SRN6045TA-6R8M',180.34,58.42,90,fp='Inductor_SMD:L_Bourns_SRN6045TA')
connect(p,u['5'],l['1'])
connect(p,l['2'],(205.74,58.42));rail(p,'+3V3',(205.74,58.42))
connect(p,u['1'],(205.74,63.5));p.wire((205.74,63.5),(205.74,58.42));p.junction((205.74,58.42))
c=capacitor(p,'C1','100nF / 50V',162.56,78.74)
connect(p,u['6'],c['1']);connect(p,c['2'],(152.4,82.55));p.wire((152.4,82.55),(152.4,58.42));p.junction((152.4,58.42))
powercap(p,'C2','10uF / 16V X7R',101.6,83.82,'+5V_SYS',FP_C1206)
powercap(p,'C3','100nF / 16V',83.82,83.82,'+5V_SYS')
for ref,x in [('C4',205.74),('C5',233.68)]:powercap(p,ref,'22uF / 10V X7R',x,83.82,fp=FP_C1206)
for i,(net,x,y) in enumerate([('+5V_SYS',110.49,35.56),('+3V3',260.35,55.88),('GND',285.75,55.88)],1):
 q=p.place(FLAG,f'#FLG0{i}', 'PWR_FLAG',x,y,fp='');rail(p,net,q['1'],'left')
p.text('输入、输出电容采用较大封装以保留直流偏压后的有效容量',20,104.14)
p.text('电感饱和电流大于峰值限流，反馈端直接采样三点三伏',20,114.3)

us=p.place(USB,'J2','USB-C / USB2.0 FS',43.18,182.88,fp=FP_USB)
for pin in ['A8','B8']:p.nc(us[pin])
for pin in ['A1','SH']:rail(p,'GND',us[pin],'left')
# Stacked VBUS and GND pins in the library represent all four physical contacts.
rail(p,'USB_VBUS',us['A4'],'right')
for ref,pin,x,y in [('R1','A5',81.28,172.72),('R2','B5',106.68,175.26)]:
 rr=resistor(p,ref,'5.1k / 1%',x,y,90)
 connect(p,us[pin],rr['1']);rail(p,'GND',rr['2'])
es=p.place(ESD,'U3','USBLC6-2SC6',134.62,180.34)
for pins,pin,xmid in [(['A7','B7'],'1',96.52),(['A6','B6'],'3',106.68)]:
 for pinusb in pins:connect(p,us[pinusb],(xmid,es[pin][1]));p.wire((xmid,es[pin][1]),es[pin]);p.junction((xmid,es[pin][1]))
rail(p,'USB_VBUS',es['5'],'right',7.62);rail(p,'GND',es['2'],'right')
for pin,net,ref,x,y in [('6',NET['PA11'],'R3',162.56,180.34),('4',NET['PA12'],'R4',162.56,182.88)]:
 rr=resistor(p,ref,'22',x,y,90);connect(p,es[pin],rr['1']);port(p,net,rr['2'],'right')
jp=p.place(JP,'JP1','USB POWER / OPEN',246.38,167.64,fp=FP_J2)
rail(p,'USB_VBUS',jp['1'],'left')
dd=p.place(D,'D2','SS14',279.4,167.64,180,fp='Diode_SMD:D_SMA')
connect(p,jp['2'],dd['2']);rail(p,'+5V_SYS',dd['1'])
powercap(p,'C6','1uF / 16V',223.52,205.74,'USB_VBUS')
rr=resistor(p,'R52','100k / 1%',279.4,205.74);rail(p,'USB_VBUS',rr['1'],'left')
rr2=resistor(p,'R53','150k / 1%',279.4,223.52);p.wire(rr['2'],rr2['1']);rail(p,'GND',rr2['2'])
mid=(279.4,214.63);p.junction(mid);p.wire(rr['2'],mid);port(p,NET['PA9'],mid,'right',shape='output')
port(p,'+3V3',(335.28,50.8),'right',shape='output');port(p,'GND',(335.28,60.96),'right',shape='passive')
rail(p,'+3V3',(335.28,50.8),'left');rail(p,'GND',(335.28,60.96),'left')
p.text('闭合 JP1 仅供低负载调试；无线与网口同时工作时使用 J1 外部电源',20,237.49)
p.text('USB 仅设备模式；禁止从排针向三点三伏反向供电',20,247.65)

# Page 3: seven-unit MCU, visible power wiring, HSE/LSE, reset and boot.
p=page('03_MCU.kicad_sch','主控端口、供电、复位与时钟',3)
p.text('主控 STM32C5A3VGT6；所有可用 GPIO 均引出至扩展页',15,12.7)
unitpos=[(58.42,66.04),(132.08,66.04),(205.74,66.04),(279.4,66.04),(353.06,66.04),(327.66,223.52)]
periph_ports=set(NET[x] for x in FNS if FNS[x].startswith(('ETH_','PHY_','SD_','WIFI_','USB_')))
all_pins={}
for unit,(x,y) in enumerate(unitpos,1):
 pins=p.place(MCU,'U1','STM32C5A3VGT6',x,y,unit=unit)
 all_pins.update(pins)
 for no,pt in pins.items():
  raw=PINMAP[int(no)]
  # Oscillator pins are wired directly to their crystals below on this same module.
  if raw not in ['PH0','PH1','PC14','PC15']:p.net(NET[raw],pt,'right' if no=='94' else 'left',7.62,global_=True)
up=p.place(MCU,'U1','STM32C5A3VGT6',58.42,152.4,unit=7)
leftx=30.48;rightx=86.36
for no in ['11','28','50','75','100']:
 p.wire(up[no],(leftx,up[no][1]))
p.wire((leftx,up['11'][1]),(leftx,up['100'][1]));rail(p,'+3V3',(leftx,up['11'][1]),'left')
for no in ['10','27','49','74','99','20']:p.wire(up[no],(rightx,up[no][1]))
p.wire((rightx,up['10'][1]),(rightx,up['20'][1]));rail(p,'GND',(rightx,up['20'][1]),'right')
for no in ['28','50','75']:p.junction((leftx,up[no][1]))
for no in ['27','49','74','99']:p.junction((rightx,up[no][1]))
rr=resistor(p,'R5','0 / VREF LINK',22.86,157.48,90)
connect(p,rr['2'],up['21']);rail(p,'+3V3',rr['1'],'left')
p.net('VREF_MCU',up['21'],'left',2.54,global_=True)
q=p.place(FLAG,'#FLG04','PWR_FLAG',203.2,186.69,fp='');rail(p,'VREF_MCU',q['1'],'left')
rail(p,'NRST',up['14'],'left')
cc=capacitor(p,'C7','2.2uF / 6.3V X7R',101.6,161.29)
connect(p,up['48'],cc['1']);rail(p,'GND',cc['2'],'right')
for i,x in enumerate([139.7,172.72,205.74,238.76,271.78],8):powercap(p,'C'+str(i),'100nF / 16V',x,134.62)
powercap(p,'C13','4.7uF / 10V',304.8,134.62)
powercap(p,'C14','1uF / 10V',139.7,165.1,'VREF_MCU');powercap(p,'C15','100nF / 16V',177.8,165.1,'VREF_MCU')
rr=resistor(p,'R6','10k',73.66,175.26);rail(p,'+3V3',rr['1'],'left')
cc=capacitor(p,'C16','100nF / 16V',101.6,182.88);rail(p,'GND',cc['2'],'right')
p.wire(up['14'],(30.48,up['14'][1]),(30.48,179.07),cc['1']);p.wire(rr['2'],(73.66,179.07));p.junction((73.66,179.07))
sw=p.place(SW,'SW1','RESET',50.8,193.04,fp=FP_SW);p.wire((30.48,179.07),(30.48,193.04),sw['1']);p.junction((30.48,179.07));rail(p,'GND',sw['2'])
rr=resistor(p,'R7','10k / BOOT0',358.14,226.06);p.wire(rr['1'],(358.14,all_pins['94'][1]),all_pins['94']);rail(p,'GND',rr['2'],'right')
sw=p.place(SW,'SW2','BOOT0',375.92,all_pins['94'][1],fp=FP_SW);p.wire(all_pins['94'],sw['1']);p.junction((358.14,all_pins['94'][1]));rail(p,'+3V3',sw['2'])

# Crystal connections run directly into the oscillator unit.
xt=p.place(XTAL,'Y1','24MHz / CL18pF',259.08,207.01,fp=FP_XTAL)
p.wire(xt['1'],(238.76,207.01),(238.76,194.31),(302.26,194.31),(302.26,all_pins['12'][1]),all_pins['12'])
p.wire(xt['3'],(289.56,207.01),(289.56,all_pins['13'][1]),all_pins['13'])
rail(p,'GND',xt['2'],'right')
for ref,x,pin in [('C17',238.76,'1'),('C18',279.4,'3')]:
 cc=capacitor(p,ref,'27pF / C0G',x,219.71);p.wire(xt[pin],(x,207.01),cc['1']);p.junction((x,207.01));rail(p,'GND',cc['2'],'left')
p.label(NET['PH0'],(238.76,207.01),180,global_=True);p.label(NET['PH1'],(279.4,207.01),0,global_=True)
xt=p.place(LSE,'Y2','32.768kHz / CL7pF',259.08,245.11,fp='Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm')
p.wire(xt['1'],(238.76,245.11),(238.76,240.03),(294.64,240.03),(294.64,all_pins['8'][1]),all_pins['8'])
p.wire(xt['2'],(279.4,245.11),(302.26,245.11),(302.26,all_pins['9'][1]),all_pins['9'])
for ref,x,pin in [('C19',238.76,'1'),('C20',279.4,'2')]:
 cc=capacitor(p,ref,'8.2pF / C0G',x,255.27);p.wire(xt[pin],(x,245.11),cc['1']);p.junction((x,245.11));rail(p,'GND',cc['2'],'left')
p.label(NET['PC14'],(238.76,245.11),180,global_=True);p.label(NET['PC15'],(279.4,245.11),0,global_=True)
port(p,'+3V3',(370.84,160.02),'left',shape='input');rail(p,'+3V3',(370.84,160.02))
port(p,'GND',(370.84,170.18),'left',shape='passive');rail(p,'GND',(370.84,170.18))
for i,net in enumerate(sorted(periph_ports)):
 xx=35.56+(i//9)*60.96;yy=205.74+(i%9)*5.08
 port(p,net,(xx,yy),'left');rail(p,net,(xx,yy),'right',2.54)
for i,net in enumerate([NET['PA13'],NET['PA14']]):
 port(p,net,(157.48,231.14+5.08*i),'left');rail(p,net,(157.48,231.14+5.08*i))
p.text('五组供电引脚各配一颗去耦；VCAP 只接电容',15,265.43)
p.text('LSE 禁用最低驱动档；PC13 保持静态；晶体负载电容首板测频微调',15,275.59)

# Page 4 Ethernet: external 50 MHz clock uses the standard RMII REF_CLK input mode.
p=page('04_Ethernet.kicad_sch','百兆以太网 PHY 与集成变压器网口',4)
p.text('LAN8720A，PHY 地址零；自动协商全部十兆与百兆模式',20,15)
ph=p.place(PHY,'U4','LAN8720A-CP-TR',142.24,124.46)
for no,fn in [('8','ETH_RXD0'),('7','ETH_RXD1'),('11','ETH_CRS_DV'),('12','ETH_MDIO'),('13','ETH_MDC'),('15','PHY_NRST'),('14','PHY_INT'),('16','ETH_TXEN'),('17','ETH_TXD0'),('18','ETH_TXD1')]:port(p,SIG[fn],ph[no],'left')
rail(p,'GND',ph['25'],'right');p.nc(ph['4'])
for ref,no,x in [('R10','8',63.5),('R11','7',78.74),('R12','11',93.98)]:
 rr=resistor(p,ref,'10k / MODE=111',x,91.44);rail(p,'+3V3',rr['1'],'left');connect(p,rr['2'],ph[no],x)
rr=resistor(p,'R13','10k / PHYAD0=0',86.36,157.48);rail(p,'GND',rr['2']);connect(p,ph['10'],rr['1'],96.52)
rr=resistor(p,'R14','1.5k / MDIO',53.34,119.38);rail(p,'+3V3',rr['1'],'right');connect(p,rr['2'],ph['12'],40.64)
rr=resistor(p,'R15','10k / RESET',73.66,180.34);rail(p,'+3V3',rr['1'],'left');connect(p,rr['2'],ph['15'],78.74)
rr=resistor(p,'R16','10k / IRQ',106.68,182.88);rail(p,'+3V3',rr['1'],'left');connect(p,rr['2'],ph['14'],111.76)

rj=p.place(RJ,'J3','HR911105A',302.26,129.54)
for no,rno in [('21','1'),('20','2'),('23','3'),('22','6')]:connect(p,ph[no],rj[rno])
for ref,no,x in [('R17','21',193.04),('R18','20',210.82),('R19','23',228.6),('R20','22',246.38)]:
 rr=resistor(p,ref,'49.9 / 1%',x,96.52);rail(p,'+3V3_ETH',rr['1'],'left');p.wire(rr['2'],(x,ph[no][1]));p.junction((x,ph[no][1]))
ct=(274.32,rj['4'][1]);p.wire(rj['4'],ct,(274.32,rj['5'][1]),rj['5']);p.junction((274.32,rj['5'][1]));rail(p,'+3V3_ETH',ct,'left')
p.nc(rj['7'])
rail(p,'GND',rj['8'],'left');rail(p,'CHASSIS',rj['SH'],'right')
# LED1 sources current when REGOFF=0; LED2 sinks when nINTSEL=1.
rr=resistor(p,'R21','330',243.84,132.08,90);p.wire(ph['3'],rr['1']);p.wire(rr['2'],rj['12'])
rail(p,'GND',rj['11'],'left')
rr=resistor(p,'R22','330',274.32,165.1);p.wire(rj['9'],(274.32,rj['9'][1]),rr['1']);rail(p,'+3V3_ETH',rr['2'],'right')
p.wire(ph['2'],(205.74,134.62),(205.74,rj['10'][1]),rj['10'])
rr=resistor(p,'R23','10k / REGOFF=0',177.8,177.8);p.wire(rr['1'],(177.8,132.08));p.junction((177.8,132.08));rail(p,'GND',rr['2'])
rr=resistor(p,'R24','10k / INTSEL=1',228.6,165.1);rail(p,'+3V3_ETH',rr['2'],'left');p.wire(rr['1'],(228.6,rj['10'][1]));p.junction((228.6,rj['10'][1]))
rr=resistor(p,'R25','12.1k / 1%',193.04,154.94);connect(p,ph['24'],rr['1']);rail(p,'GND',rr['2'])

# PHY power and core regulator decoupling, with an analog supply ferrite.
fb=p.place(L,'FB1','BLM18AG601SN1D / 600R@100M',63.5,45.72,90,fp='Inductor_SMD:L_0603_1608Metric')
rail(p,'+3V3',fb['1'],'left');rail(p,'+3V3_ETH',fb['2'])
for no in ['1','19']:rail(p,'+3V3_ETH',ph[no],'up',5.08)
rail(p,'+3V3',ph['9'],'up',7.62)
rail(p,'PHY_1V2',ph['6'],'up',15.24)
q=p.place(FLAG,'#FLG05','PWR_FLAG',317.5,66.04,fp='');rail(p,'+3V3_ETH',q['1'],'left')
for ref,val,x,y,net in [('C21','100nF',106.68,45.72,'+3V3_ETH'),('C22','100nF',142.24,45.72,'+3V3_ETH'),('C23','10uF / 10V',177.8,45.72,'+3V3_ETH'),('C24','100nF',213.36,45.72,'+3V3'),('C25','1uF / 6.3V',248.92,45.72,'PHY_1V2'),('C26','470pF / C0G',289.56,45.72,'PHY_1V2')]:powercap(p,ref,val,x,y,net)
xo=p.place(XO,'Y3','ASE-50.000MHZ-LC-T',50.8,154.94,fp='Oscillator:Oscillator_SMD_Abracon_ASE-4Pin_3.2x2.5mm')
rail(p,'+3V3',xo['4'],'left');rail(p,'GND',xo['2'],'right');rail(p,'+3V3',xo['1'],'left')
powercap(p,'C27','10nF',38.1,180.34)
rr=resistor(p,'R26','22 / CLK PHY',86.36,142.24,90);p.wire(xo['3'],(63.5,xo['3'][1]),(63.5,142.24),rr['1']);p.wire(rr['2'],ph['5'])
rr=resistor(p,'R27','22 / CLK MCU',86.36,167.64,90);p.wire((63.5,xo['3'][1]),(63.5,167.64),rr['1']);p.junction((63.5,xo['3'][1]));port(p,SIG['ETH_REFCLK'],rr['2'],'right',shape='output')
powercap(p,'C28','1nF / 2kV',274.32,231.14,'CHASSIS',FP_C1206)
rr=resistor(p,'R28','1M / SHIELD BLEED',322.58,231.14);rail(p,'CHASSIS',rr['1'],'left');rail(p,'GND',rr['2'])
port(p,'+3V3',(370.84,43.18),'left',shape='input');rail(p,'+3V3',(370.84,43.18))
port(p,'GND',(370.84,53.34),'left',shape='passive');rail(p,'GND',(370.84,53.34))
p.text('外部五十兆时钟分别串联阻尼后送入 PHY 与主控',20,266.7)
p.text('网口无 PoE；八脚按厂商推荐接地，屏蔽壳通过高压电容与泄放电阻接地',20,276.86)

# Page 5: Espressif module includes its RF network and MHF III connector.
p=page('05_WiFi_BLE.kicad_sch','无线模块、外置天线与下载接口',5)
p.text('无线模块自带 MHF III 天线座，接二点四吉赫兹五十欧天线',20,15)
esp=p.place(ESP,'U5','ESP32-C3-MINI-1U-N4X',182.88,114.3,unit=1)
rail(p,'+3V3',esp['3'],'left')
for no in ESP_GND:p.wire(esp[str(no)],(esp[str(no)][0],144.78))
p.wire((min(esp[str(no)][0] for no in ESP_GND),144.78),(max(esp[str(no)][0] for no in ESP_GND),144.78));rail(p,'GND',(182.88,144.78),'down');p.junction((182.88,144.78))
for no in ESP_GND[1:-1]:p.junction((esp[str(no)][0],144.78))
for ref,val,x in [('C29','10uF / 10V',127),('C30','100nF / 16V',160.02),('C31','22uF / 10V',223.52)]:powercap(p,ref,val,x,58.42,fp=FP_C1206 if ref=='C31' else FP_C)
pull(p,'R29','10k / EN',58.42,68.58,'ESP_EN',True)
cc=powercap(p,'C32','1uF / EN DELAY',91.44,91.44,'ESP_EN')
rail(p,'ESP_EN',esp['8'],'left')
rr=resistor(p,'R30','1k / HOST EN',50.8,101.6,90);port(p,SIG['WIFI_EN'],rr['1'],'left');rail(p,'ESP_EN',rr['2'])
for ref,no,x in [('R31','5',50.8),('R32','22',76.2),('R33','23',101.6)]:
 rr=resistor(p,ref,'10k / STRAP',x,157.48);rail(p,'+3V3',rr['1'],'left');connect(p,rr['2'],esp[no],x)
rr=resistor(p,'R34','1k / HOST BOOT',93.98,182.88,90);port(p,SIG['WIFI_BOOT'],rr['1'],'left');rail(p,'ESP_BOOT',rr['2']);rail(p,'ESP_BOOT',esp['23'],'left',3.81)
sw=p.place(SW,'SW3','ESP RESET',48.26,208.28,fp=FP_SW);rail(p,'ESP_EN',sw['1'],'left');rail(p,'GND',sw['2'])
sw=p.place(SW,'SW4','ESP DOWNLOAD',114.3,208.28,fp=FP_SW);rail(p,'ESP_BOOT',sw['1'],'left');rail(p,'GND',sw['2'])
for no,fn,ref,x,y in [('20','WIFI_TX','R35',121.92,114.3),('21','WIFI_RX','R36',121.92,116.84)]:
 rr=resistor(p,ref,'1k',x,y,90);port(p,SIG[fn],rr['1'],'left');connect(p,rr['2'],esp[no])
for no in ['26','27',*map(str,[12,13,6,18,19,30,31,16])]:p.net('ESP_'+node(next(pin for sub in nodes(lib.symbol(ESP),'symbol') for pin in nodes(sub,'pin') if node(pin,'number')[1]==no),'name')[1].split(' /')[0],esp[no],'right' if no not in ['26','27'] else 'left',global_=True)
j=p.place(J6,'J4','ESP UART / 3V3 LOGIC',292.1,91.44,fp=FP_J6)
for no,net in [('1','+3V3'),('2','GND'),('3','ESP_GPIO21'),('4','ESP_GPIO20'),('5','ESP_EN'),('6','ESP_BOOT')]:rail(p,net,j[no],'left')
j=p.place(J6,'J5','ESP AUX GPIO',292.1,147.32,fp=FP_J6)
for no,net in [('1','ESP_GPIO0'),('2','ESP_GPIO1'),('3','ESP_GPIO3'),('4','ESP_GPIO10'),('5','ESP_GPIO18'),('6','ESP_GPIO19')]:rail(p,net,j[no],'left')
j=p.place(J6,'J6','ESP FLOW / AT UART',292.1,198.12,fp=FP_J6)
for no,net in [('1','ESP_GPIO4'),('2','ESP_GPIO5'),('3',SIG['WIFI_TX']),('4',SIG['WIFI_RX']),('5','+3V3'),('6','GND')]:rail(p,net,j[no],'left')
unused=p.place(ESP,'U5','ESP32-C3-MINI-1U-N4X',378.46,154.94,unit=2)
for pt in unused.values():p.nc(pt)
port(p,'+3V3',(368.3,45.72),'left',shape='input');rail(p,'+3V3',(368.3,45.72));port(p,'GND',(368.3,55.88),'left',shape='passive');rail(p,'GND',(368.3,55.88))
p.text('主控 USART3 接默认 AT 串口；J4 的 UART0 独立用于下载',20,243.84)
p.text('默认使用无硬件流控模式；J6 预留模块的流控信号',20,254)
p.text('MHF III 不兼容常见大号 U.FL 插头；天线通过模块上的连接器接入',20,264.16)

# Page 6 SPI microSD with explicit pullups and card-detect switch.
p=page('06_microSD.kicad_sch','SPI 模式 microSD 存储接口',6)
p.text('主控 SPI1，三点三伏供电；不支持 SDMMC 四位总线',20,15)
sd=p.place(SD,'J7','Hirose DM3AT-SF-PEJM5',243.84,119.38,fp=FP_SD)
sig=[('1','SD_DAT2'),('2',SIG['SD_CS']),('3','SD_DI'),('7',SIG['SD_MISO']),('8','SD_DAT1')]
for i,(pin,net) in enumerate(sig):
 x=93.98+i*20.32;rr=resistor(p,'R'+str(37+i),'10k',x,71.12);rail(p,'+3V3',rr['1'],'left');p.wire(rr['2'],(x,sd[pin][1]),sd[pin]);p.junction((x,sd[pin][1]));p.label(net,(x,sd[pin][1]),0,global_=net in NET.values())
port(p,SIG['SD_CS'],(50.8,sd['2'][1]),'left');p.wire((50.8,sd['2'][1]),sd['2'])
port(p,SIG['SD_MISO'],(50.8,sd['7'][1]),'left');p.wire((50.8,sd['7'][1]),sd['7'])
rr=resistor(p,'R42','22',60.96,sd['3'][1],90);port(p,SIG['SD_MOSI'],rr['1'],'left');p.wire(rr['2'],sd['3'])
rr=resistor(p,'R43','22',60.96,sd['5'][1],90);port(p,SIG['SD_SCK'],rr['1'],'left');p.wire(rr['2'],sd['5'])
rail(p,'+3V3',sd['4'],'left');rail(p,'GND',sd['6'],'left');rail(p,'GND',sd['SH'],'right')
rail(p,'GND',sd['9'],'left');port(p,SIG['SD_DETECT'],sd['10'],'left')
rr=resistor(p,'R44','10k / DETECT',165.1,170.18);rail(p,'+3V3',rr['1'],'left');connect(p,rr['2'],sd['10'],180.34)
for ref,val,x in [('C33','10uF / 10V',254),('C34','100nF / 16V',294.64)]:powercap(p,ref,val,x,58.42)
port(p,'+3V3',(365.76,43.18),'left',shape='input');rail(p,'+3V3',(365.76,43.18));port(p,'GND',(365.76,53.34),'left',shape='passive');rail(p,'GND',(365.76,53.34))
p.text('CMD 与全部数据线保留上拉；未使用的数据线不接地',20,218.44)
p.text('卡检测低电平表示插卡；初始化时钟不超过四百千赫兹',20,228.6)
p.text('未配置独立电源开关，固件应在插拔后重新初始化文件系统',20,238.76)

# Page 7: 86 GPIOs, debug connector, user button and two LEDs.
p=page('07_Headers_Debug.kicad_sch','全引脚扩展、调试与用户交互',7)
p.text('排针按主控封装脚号排列；板左侧为 J9，右侧为 J8；板载功能与排针共用',15,12.7)
headerrows=[]
for header,x in [('J9',101.6),('J8',279.4)]:
 layout=PLAN['headers'][header];raws=layout['gpio_order']
 h=p.place(JH,header,layout['side'].upper()+' GPIO / 2x24 / 2.54mm',x,83.82,fp=FP_H)
 names=[NET[r] for r in raws]
 names += [layout['power_pins'][str(no)] for no in range(44,49)]
 assert len(names)==48
 for no,net in enumerate(names,1):
  pt=h[str(no)];side='left' if no%2 else 'right'
  # Four oscillator nets are disconnected from expansion headers by DNP links.
  if net in [NET[k] for k in ['PH0','PH1','PC14','PC15']]:
   spacing=50.8 if net in [NET['PH0'],NET['PH1']] else 17.78
   offset=-spacing if side=='left' else spacing
   rr=resistor(p,'R'+str(45+['PH0','PH1','PC14','PC15'].index(next(k for k in ['PH0','PH1','PC14','PC15'] if NET[k]==net))),'0 / DNP',pt[0]+offset,pt[1],90,dnp=True)
   close,far=(rr['2'],rr['1']) if side=='left' else (rr['1'],rr['2'])
   p.wire(pt,close);rail(p,net,far,side)
  else:rail(p,net,pt,side)
  clock_links={NET[k]:'R'+str(45+j) for j,k in enumerate(['PH0','PH1','PC14','PC15'])}
  headerrows.append({'header':header,'pin':no,'board_side':layout['side'],'net':net,'mcu_pin':next((n for n,k in PINMAP.items() if NET.get(k)==net),''),'shared_function':FNS.get(raws[no-1],'') if no<=len(raws) else 'POWER','series_link':clock_links.get(net,''),'default_connected':net not in clock_links})

sw=p.place(JSWD,'J12','SWD / JST B4B-XH-A / 2.50mm',73.66,167.64,fp='Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical')
for pin,net in [('1','+3V3'),('2',NET['PA13']),('3',NET['PA14']),('4','GND')]:rail(p,net,sw[pin],'left')
for i,net in enumerate([NET['PA13'],NET['PA14']]):port(p,net,(45.72,205.74+i*5.08),'left');rail(p,net,(45.72,205.74+i*5.08))
button=p.place(SW,'SW5','USER / PD2',172.72,172.72,fp=FP_SW);rail(p,NET['PD2'],button['1'],'left');rail(p,'GND',button['2'])
pull(p,'R49','10k',160.02,144.78,NET['PD2'],True)
for ref,rref,raw,col,x in [('D3','R50','PE2','GREEN',251.46),('D4','R51','PE3','BLUE',327.66)]:
 rr=resistor(p,rref,'1k',x,157.48,90);rail(p,NET[raw],rr['1'],'left')
 led=p.place(LED,ref,col,x+25.4,157.48,180,fp=FP_LED);p.wire(rr['2'],led['2']);rail(p,'GND',led['1'])
port(p,'+3V3',(228.6,210.82),'left',shape='input');rail(p,'+3V3',(228.6,210.82));port(p,'GND',(228.6,220.98),'left',shape='passive');rail(p,'GND',(228.6,220.98))
p.text('四个晶体引脚通过默认不装的零欧电阻预留，使用晶体时保持断开',15,243.84)
p.text('排针为三点三伏逻辑；带板载外设的引脚不得与外部推挽输出对接',15,254)
p.text('扩展供电建议限于三百毫安；主电源输入仍使用电源页 J1',15,264.16)
p.text('四线调试接口依次为电平参考、数据、时钟、地；复位使用板载按键',15,228.6)

# True hierarchical overview. Main peripheral signals are short real electrical wires.
root=Page(lib,PROJECT+'.kicad_sch','STM32C5A3VGT6 多功能开发板总览',1,root=True)
root.text('百兆网口、无线外置天线、存储卡与全引脚扩展',20,15)
def sheet(page,x,y,w,h,left,right):
 s=n('sheet',xy('at',x,y),xy('size',w,h),n('stroke',n('width',a(.254)),n('type',a('default'))),n('fill',n('color',a(0),a(0),a(0),a(0))),n('uuid',page.uuid),
     property_('Sheetname',page.title,x,y-1.27,size=1.27,justify='left'),property_('Sheetfile',page.file,x,y+h+1.27,size=1.0,justify='left'))
 pp={}
 for side,pins in [('left',left),('right',right)]:
  for name,dy in pins:
   assert name in page.ports,(page.file,name)
   pt=(x if side=='left' else x+w,y+dy)
   s.append(n('pin',name,a(page.ports[name][1]),xy('at',*pt,180 if side=='left' else 0),effects(1.0),n('uuid',uid(page.file+'/sheetpin/'+name))))
   pp[name]=pt
 s.append(n('instances',n('project',PROJECT,n('path','/'+ROOT_UUID,n('page',str(page.num))))))
 root.items.append(s);return pp
power,mc,eth,wifi,sd,headers=pages
ethnets=[SIG[k] for k in ['ETH_REFCLK','ETH_MDIO','ETH_MDC','ETH_CRS_DV','ETH_RXD0','ETH_RXD1','ETH_TXD0','ETH_TXEN','ETH_TXD1','PHY_NRST','PHY_INT']]
wifinets=[SIG[k] for k in ['WIFI_EN','WIFI_BOOT','WIFI_TX','WIFI_RX']]
sdnets=[SIG[k] for k in ['SD_CS','SD_SCK','SD_MISO','SD_MOSI','SD_DETECT']]
debugnets=[NET['PA13'],NET['PA14']]
mc_left=[('+3V3',10.16),('GND',15.24),(NET['PA11'],30.48),(NET['PA12'],35.56),(NET['PA9'],40.64)]+[(net,100.33+i*5.08) for i,net in enumerate(debugnets)]
mc_right=[(net,10.16+i*5.08) for i,net in enumerate(ethnets)]+[(net,88.9+i*5.08) for i,net in enumerate(wifinets)]+[(net,134.62+i*5.08) for i,net in enumerate(sdnets)]
m=sheet(mc,154.94,48.26,99.06,172.72,mc_left,mc_right)
pw=sheet(power,20.32,48.26,99.06,66.04,[],[('+3V3',10.16),('GND',15.24),(NET['PA11'],30.48),(NET['PA12'],35.56),(NET['PA9'],40.64)])
for net in pw:root.wire(pw[net],m[net])
et=sheet(eth,289.56,48.26,106.68,71.12,[(net,10.16+i*5.08) for i,net in enumerate(ethnets)],[('+3V3',10.16),('GND',15.24)])
wf=sheet(wifi,289.56,127,106.68,35.56,[(net,10.16+i*5.08) for i,net in enumerate(wifinets)],[('+3V3',10.16),('GND',15.24)])
sdh=sheet(sd,289.56,172.72,106.68,40.64,[(net,10.16+i*5.08) for i,net in enumerate(sdnets)],[('+3V3',10.16),('GND',15.24)])
for mapping in [et,wf,sdh]:
 for net in mapping:
  if net not in ['+3V3','GND']:root.wire(m[net],mapping[net])
  else:rail(root,net,mapping[net],'right',2.54)
hd=sheet(headers,20.32,137.16,99.06,73.66,[],[(net,11.43+i*5.08) for i,net in enumerate(debugnets)]+[('+3V3',48.26),('GND',53.34)])
for net in debugnets:root.wire(hd[net],m[net])
for net in ['+3V3','GND']:rail(root,net,hd[net],'right')
root.text('电源主入口为五伏两安；无线使用前接好匹配的外置天线',20,238.76)
root.text('全部外设均可同时使用；共用排针引脚须按功能分配表配置',20,248.92)
root.text('本工程仅完成原理图与元件库绑定，后续板级工作另行开展',20,259.08)
for text,x,y in [('外部五伏输入\n三点三伏降压\nUSB 全速设备',30.48,66.04),('主控与复位时钟\n端口功能分配',167.64,111.76),('RMII PHY\n集成变压器与指示灯',325.12,99.06),('无线通信与下载\n模块自带外置天线座',325.12,144.78),('SPI 存储卡\n卡检测与上拉',325.12,195.58),('八十六路 GPIO\nSWD 调试与按键指示',30.48,170.18)]:root.text(text,x,y)
pages[0].fields('D1',68.58,42.0);pages[0].fields('D2',279.4,159.5);pages[0].fields('U3',134.62,169.0)
pages[0].fields('R1',81.28,164.2);pages[0].fields('R2',106.68,166.2)
pages[0].fields('R3',165.1,172.72);pages[0].fields('R4',165.1,187.96)
pages[4].fields('R42',60.96,106.0);pages[4].fields('R43',60.96,124.0)
pages[3].fields('R35',121.92,108.0);pages[3].fields('R36',121.92,122.0)
pages[3].fields('R30',50.8,94.0)
pages[4].fields('J7',243.84,96.52)
pages[5].fields('D3',276.86,149.86);pages[5].fields('D4',353.06,149.86)
pages[1].fields('Y1',259.08,197.0);pages[1].fields('Y2',259.08,234.0)
pages[2].fields('U4',170.18,86.36);pages[2].fields('Y3',50.8,137.16)
# Parallel each local decoupling group with visible common supply and return buses.
# Different voltage domains remain separate; no capacitor is wired in series.
cap_bank(pages[0],['C3','C2'],'+5V_SYS',73.66,93.98)
cap_bank(pages[0],['C4','C5'],'+3V3',73.66,93.98)
pages[0].wire((101.6,73.66),(101.6,58.42),(119.38,58.42));pages[0].junction((119.38,58.42))
pages[0].junction((101.6,73.66))
pages[0].wire((205.74,73.66),(205.74,58.42));pages[0].junction((205.74,58.42))
pages[0].junction((205.74,73.66))
p=pages[1]
cap_bank(p,['C8','C9','C10','C11','C12','C13'],'+3V3',119.38,146.05)
drop_rail(p,'+3V3',(139.7,119.38));drop_rail(p,'GND',(139.7,146.05))
p.wire((30.48,144.78),(30.48,119.38),(139.7,119.38));p.junction((30.48,144.78))
p.wire((86.36,146.05),(139.7,146.05));p.junction((86.36,146.05))
p.junction((139.7,119.38));p.junction((139.7,146.05))
cap_bank(p,['C14','C15'],'VREF_MCU',154.94,177.8)
cap_bank(pages[2],['C21','C22','C23'],'+3V3_ETH',33.02,58.42)
drop_rail(pages[2],'+3V3_ETH',(106.68,33.02))
pages[2].wire((106.68,33.02),(106.68,25.4));rail(pages[2],'+3V3_ETH',(106.68,25.4),'left')
cap_bank(pages[2],['C25','C26'],'PHY_1V2',33.02,58.42)
fbpins=next(c['pins'] for c in pages[2].components if c['ref']=='FB1')
drop_rail(pages[2],'+3V3_ETH',fbpins['2'],'right')
pages[2].wire(fbpins['2'],(86.36,45.72),(86.36,33.02),(106.68,33.02))
pages[2].junction((106.68,33.02))
cap_bank(pages[3],['C29','C30','C31'],'+3V3',45.72,76.2)
cap_bank(pages[4],['C33','C34'],'+3V3',45.72,76.2)

if __name__=='__main__':
 backup=ROOT/'docs'/'original_project';backup.mkdir(exist_ok=True)
 for name in [PROJECT+'.kicad_sch',PROJECT+'.kicad_pro']:
  if not (backup/name).exists():shutil.copy2(ROOT/name,backup/name)
 lib.save()
 for pg in [root,*pages]:pg.save()
 report={'pages':[{'file':pg.file,'title':pg.title,'components':pg.components,'ports':pg.ports} for pg in [root,*pages]],'footprints':list(lib.footprints),'mcu_pinmap':PINMAP,'gpio_nets':NET}
 (ROOT/'docs'/'design_manifest.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
 with (ROOT/'docs'/'header_pinout.csv').open('w',encoding='utf-8-sig',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=headerrows[0].keys());wr.writeheader();wr.writerows(headerrows)
 print('Saved',len(pages)+1,'schematic pages;',len({c['ref'] for pg in pages for c in pg.components if not c['ref'].startswith('#')}),'physical components;',len(lib.footprints),'footprints')
