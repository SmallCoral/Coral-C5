from pathlib import Path
from urllib.request import Request,urlopen
from sexpr import *
import json

ROOT=Path(__file__).resolve().parents[1]
LIB=Path(r'C:\Program Files\KiCad\10.0\share\kicad')
TARGETS={
 'Espressif_MINI1U.kicad_mod':'https://raw.githubusercontent.com/espressif/kicad-libraries/main/footprints/Espressif.pretty/ESP32-C3-MINI-1U.kicad_mod',
 'Espressif.kicad_sym':'https://raw.githubusercontent.com/espressif/kicad-libraries/main/symbols/Espressif.kicad_sym',
}
out=ROOT/'docs'/'library_sources';out.mkdir(exist_ok=True)
for name,url in TARGETS.items():
 try:
  data=urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read()
  (out/name).write_bytes(data)
  obj=parse(data.decode('utf-8'))
  if name.endswith('kicad_mod'):
   print('MODELS',nodes(obj,'model'));print('PAD COUNT',len(nodes(obj,'pad')))
  else:
   for s in nodes(obj,'symbol'):
    if 'ESP32-C3-MINI-1U' in s[1]:print('SYMBOL',s[1],node(s,'extends'),prop(s,'Footprint'))
 except Exception as e:print('FETCH FAILED',name,str(e))

queries={
 'Device':['R','C','L','LED','D_Schottky','Ferrite_Bead','Crystal','Crystal_GND24','Polyfuse'],
 'Connector_Generic':['Conn_02x12_Odd_Even','Conn_01x06','Conn_02x05_Odd_Even','Conn_01x02'],
 'Switch':['SW_Push'], 'Oscillator':['ASE-xxxMHz'],
 'Connector':['RJ45_LED_Shielded','Micro_SD_Card_Det2'],
 'Jumper':['Jumper_2_Open'], 'Interface_CAN_LIN':['SN65HVD230'],
 'Memory_Flash':['W25Q64JVSS'],
}
for lib,names in queries.items():
 p=LIB/'symbols'/(lib+'.kicad_sym')
 r=parse(p.read_text(encoding='utf-8'))
 for name in names:
  s=next((x for x in nodes(r,'symbol') if x[1]==name),None)
  print(lib,name, bool(s),node(s,'extends') if s else '')
  if s and lib in ['Oscillator','Connector','Interface_CAN_LIN']:
   for sub in nodes(s,'symbol'):
    for pin in nodes(sub,'pin'):print(' ',node(pin,'number')[1],node(pin,'name')[1],node(pin,'at')[1:])
