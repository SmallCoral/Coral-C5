"""Bind project-local footprints and models, without any PCB access."""
from pathlib import Path
import json,shutil
from sexpr import *

ROOT=Path(__file__).resolve().parents[1]
KICAD=Path(r'C:\Program Files\KiCad\10.0\share\kicad')
PRETTY=ROOT/'DevBoard.pretty';MODELS=ROOT/'Models'
PRETTY.mkdir(exist_ok=True);MODELS.mkdir(exist_ok=True)

def vrml(name,boxes):
 text='#VRML V2.0 utf8\n# GENERIC SUBSTITUTE MODEL: nominal envelope, not an exact manufacturer model.\n'
 for center,size,color in boxes:
  c=' '.join(str(round(v/2.54,6)) for v in center);s=' '.join(str(round(v/2.54,6)) for v in size)
  text+=f'Transform {{ translation {c} children [ Shape {{ appearance Appearance {{ material Material {{ diffuseColor {color} }} }} geometry Box {{ size {s} }} }} ] }}\n'
 path=MODELS/name;path.write_text(text,encoding='utf-8');return path.name

qfn=[((0,0,.5),(4,4,.8),'0.12 0.12 0.12'),((0,0,.06),(2.5,2.5,.12),'0.7 0.7 0.7')]
for v in [-1.25,-.75,-.25,.25,.75,1.25]:
 qfn.extend([((-1.85,v,.08),(.5,.25,.16),'0.7 0.7 0.7'),((1.85,v,.08),(.5,.25,.16),'0.7 0.7 0.7'),((v,-1.85,.08),(.25,.5,.16),'0.7 0.7 0.7'),((v,1.85,.08),(.25,.5,.16),'0.7 0.7 0.7')])
GENERIC={
 'VQFN-24-1EP_4x4mm_P0.5mm_EP2.5x2.5mm.step':vrml('GENERIC_LAN8720A_QFN24.wrl',qfn),
 'RJ45_Hanrun_HR911105A_Horizontal.step':vrml('GENERIC_HR911105A_ENVELOPE.wrl',[((4.44,-3.8,6.5),(16,21.3,13),'0.65 0.65 0.65'),((4.44,-14.55,6.5),(11.5,.1,8.5),'0.08 0.08 0.08')]),
 'Oscillator_SMD_Abracon_ASE-4Pin_3.2x2.5mm.step':vrml('GENERIC_ASE_3225.wrl',[((0,0,.65),(3.2,2.5,1.2),'0.65 0.65 0.65')]+[((x,y,.05),(.9,.8,.1),'0.7 0.6 0.3') for x in [-1.1,1.1] for y in [-.8,.8]]),
}

data=json.loads((ROOT/'docs'/'design_manifest.json').read_text(encoding='utf-8'))
report=[]
for original in data['footprints']:
 lib,name=original.split(':',1)
 localname=original.replace(':','__')
 if lib=='Espressif':src=ROOT/'docs'/'library_sources'/'Espressif_MINI1U.kicad_mod'
 else:src=KICAD/'footprints'/(lib+'.pretty')/(name+'.kicad_mod')
 assert src.exists(),src
 obj=parse(src.read_text(encoding='utf-8'));obj[1]=localname
 models=[]
 for m in nodes(obj,'model'):
  fname=Path(m[1]).name
  if lib=='Espressif':source=MODELS/fname
  else:source=Path(m[1].replace('${KICAD10_3DMODEL_DIR}',str(KICAD/'3dmodels')))
  substitute=False
  if not source.exists():
   assert fname in GENERIC,('missing model',fname)
   fname=GENERIC[fname];source=MODELS/fname;substitute=True
  elif source.parent!=MODELS:shutil.copy2(source,MODELS/fname)
  m[1]='${KIPRJMOD}/Models/'+fname
  models.append({'file':fname,'generic_substitute':substitute})
 assert models,('no model',original)
 pads=sorted({x[1] for x in nodes(obj,'pad') if x[1]})
 (PRETTY/(localname+'.kicad_mod')).write_text(dump(obj)+'\n',encoding='utf-8')
 report.append({'original':original,'local':'DevBoard:'+localname,'pads':pads,'models':models})
(ROOT/'fp-lib-table').write_text('(fp_lib_table\n (lib (name "DevBoard")(type "KiCad")(uri "${KIPRJMOD}/DevBoard.pretty")(options "")(descr "Project footprints with portable model bindings"))\n)\n',encoding='utf-8')
(ROOT/'docs'/'resource_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('Bound',len(report),'footprints;',sum(len(x['models']) for x in report),'model references;',sum(m['generic_substitute'] for x in report for m in x['models']),'generic substitutes')
