"""KiCad schematic-only authoring helpers; never reads/writes PCB files."""
from pathlib import Path
from copy import deepcopy
from collections import defaultdict
import uuid, math, json, re
from sexpr import *

ROOT=Path(__file__).resolve().parents[1]
KICAD=Path(r'C:\Program Files\KiCad\10.0\share\kicad')
PROJECT='STM32C5A3VGT6'
ROOT_UUID='577096d6-7077-49d3-a0e9-aa2745bea43b'
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'stm32c5a3-devboard/'+s))
def a(v):return Atom(str(round(v,6)) if isinstance(v,float) else str(v))
def n(key,*v):return [a(key),*v]
def xy(key,x,y,ang=None):return n(key,a(x),a(y),*([a(ang)] if ang is not None else []))
def effects(size=1.27,justify=None,hide=False):
 e=n('effects',n('font',n('size',a(size),a(size))))
 if justify:e.append(n('justify',*[a(s) for s in justify.split()]))
 if hide:e.append(n('hide',a('yes')))
 return e
def property_(name,value,x=0,y=0,ang=0,hidden=False,size=1.27,justify=None):
 return n('property',name,str(value),xy('at',x,y,ang),effects(size,justify,hidden))

class Library:
 def __init__(self):self.syms={};self.standard={};self.footprints={}
 def standard_symbol(self,lib,name):
  key=lib+':'+name
  if key in self.standard:return deepcopy(self.standard[key])
  root=parse((KICAD/'symbols'/(lib+'.kicad_sym')).read_text(encoding='utf-8'))
  src=next(x for x in nodes(root,'symbol') if x[1]==name)
  ext=node(src,'extends')
  if ext:
   s=self.standard_symbol(lib,ext[1]);old=s[1];s[1]=name
   for sub in nodes(s,'symbol'):sub[1]=sub[1].replace(old+'_',name+'_',1)
   for p in nodes(src,'property'):
    prev=prop(s,p[1])
    if prev:s.remove(prev)
    s.append(deepcopy(p))
  else:s=deepcopy(src)
  self.standard[key]=s
  return deepcopy(s)
 def use(self,lib,name):
  local=lib+'__'+name
  if local not in self.syms:
   s=self.standard_symbol(lib,name);old=s[1];s[1]=local
   for sub in nodes(s,'symbol'):sub[1]=sub[1].replace(old+'_',local+'_',1)
   self.syms[local]=s
  return local
 def custom(self,name,ref,units,fp='',datasheet=''):
  s=n('symbol',name,n('pin_names',n('offset',a(1.016))),n('exclude_from_sim',a('no')),n('in_bom',a('yes')),n('on_board',a('yes')),
      property_('Reference',ref,0,5.08),property_('Value',name,0,2.54),property_('Footprint',fp,hidden=True),property_('Datasheet',datasheet,hidden=True))
  for index,spec in enumerate(units,1):
   width=spec.get('w',30.48);height=spec.get('h',max(len(spec.get('left',[])),len(spec.get('right',[])))*2.54+5.08)
   sub=n('symbol',f'{name}_{index}_1',n('rectangle',xy('start',-width/2,height/2),xy('end',width/2,-height/2),n('stroke',n('width',a(.254)),n('type',a('default'))),n('fill',n('type',a('background')))))
   for side in ['left','right','top','bottom']:
    pins=spec.get(side,[])
    for i,p in enumerate(pins):
     num,pname,typ=p[:3]
     if side in ['left','right']:
      x=(-width/2-5.08) if side=='left' else width/2+5.08
      y=height/2-5.08-i*2.54;ang=0 if side=='left' else 180
     else:
      x=(i-(len(pins)-1)/2)*2.54;y=height/2+5.08 if side=='top' else -height/2-5.08;ang=270 if side=='top' else 90
     sub.append(n('pin',a(typ),a('line'),xy('at',x,y,ang),n('length',a(5.08)),n('name',pname,effects(1.0)),n('number',str(num),effects(1.0))))
   s.append(sub)
  self.syms[name]=s
  return name
 def symbol(self,name):return self.syms[name]
 def save(self):
  r=n('kicad_symbol_lib',n('version',a('20250114')),n('generator',a('kicad_symbol_editor')),*self.syms.values())
  (ROOT/'DevBoard.kicad_sym').write_text(dump(r)+'\n',encoding='utf-8')
  (ROOT/'sym-lib-table').write_text('(sym_lib_table\n (lib (name "DevBoard")(type "KiCad")(uri "${KIPRJMOD}/DevBoard.kicad_sym")(options "")(descr "Project schematic symbols"))\n)\n',encoding='utf-8')

class Page:
 def __init__(self,lib,file,title,num,root=False):
  self.lib=lib;self.file=file;self.title=title;self.num=num;self.uuid=ROOT_UUID if root else uid(file)
  self.root=root;self.items=[];self.used=set();self.components=[];self.ports={};self.counter=0;self.wires=[]
 def id(self,tag=''):
  self.counter+=1;return uid(self.file+'/'+tag+'/'+str(self.counter))
 def text(self,text,x,y,size=2.54):
  assert size>=2.54
  self.items.append(n('text',text,xy('at',x,y,0),effects(size,'left top'),n('uuid',self.id('text'))))
 def wire(self,*pts):
  for p,q in zip(pts,pts[1:]):
   if p==q:continue
   self.items.append(n('wire',n('pts',xy('xy',*p),xy('xy',*q)),n('stroke',n('width',a(0)),n('type',a('default'))),n('uuid',self.id('wire'))));self.wires.append((p,q))
 def junction(self,p):self.items.append(n('junction',xy('at',*p),n('diameter',a(0)),n('color',a(0),a(0),a(0),a(0)),n('uuid',self.id('junction'))))
 def label(self,name,p,angle=0,global_=False,hier=False,shape='bidirectional'):
  kind='hierarchical_label' if hier else ('global_label' if global_ else 'label')
  args=[name]
  if kind!='label':args.append(n('shape',a(shape)))
  args.extend([xy('at',*p,angle),effects(1.0,'left' if angle==0 else 'right'),n('uuid',self.id(kind))])
  self.items.append(n(kind,*args))
  if hier:self.ports[name]=(p,shape)
 def net(self,name,p,side='left',length=7.62,hier=False,shape='bidirectional',global_=False):
  dx={'left':-length,'right':length,'up':0,'down':0}[side]
  dy={'left':0,'right':0,'up':-length,'down':length}[side]
  angle={'left':180,'right':0,'up':90,'down':270}[side]
  q=(round(p[0]+dx,6),round(p[1]+dy,6));self.wire(p,q);self.label(name,q,angle,global_=global_,hier=hier,shape=shape);return q
 def nc(self,p):self.items.append(n('no_connect',xy('at',*p),n('uuid',self.id('nc'))))
 def place(self,name,ref,value,x,y,angle=0,unit=1,fp=None,dnp=False,description=None):
  self.used.add(name);libsym=self.lib.symbol(name);instid=uid(ref+'/'+str(unit))
  footprint=fp if fp is not None else prop(libsym,'Footprint')[2]
  if footprint and not footprint.startswith('DevBoard:'):
   self.lib.footprints[footprint]=None
   footprint='DevBoard:'+footprint.replace(':','__')
  inst=n('symbol',n('lib_id','DevBoard:'+name),xy('at',x,y,angle),n('unit',a(unit)),n('exclude_from_sim',a('no')),n('in_bom',a('yes')),n('on_board',a('yes')),n('dnp',a('yes' if dnp else 'no')),n('uuid',instid),
         property_('Reference',ref,x,y-5.08),property_('Value',value,x,y-2.54,size=1.0),property_('Footprint',footprint,hidden=True),property_('Datasheet',prop(libsym,'Datasheet')[2] if prop(libsym,'Datasheet') else '',hidden=True))
  if description:inst.append(property_('Description',description,hidden=True))
  path='/'+ROOT_UUID+('' if self.root else '/'+self.uuid)
  inst.append(n('instances',n('project',PROJECT,n('path',path,n('reference',ref),n('unit',a(unit))))))
  pinpos={};r=math.radians(angle)
  for sub in nodes(libsym,'symbol'):
   m=re.search(r'_(\d+)_(\d+)$',sub[1])
   if not m or int(m.group(1)) not in [0,unit]:continue
   for p in nodes(sub,'pin'):
    px,py=map(float,node(p,'at')[1:3]);num=node(p,'number')[1]
    pinpos[str(num)]=(round(x+px*math.cos(r)-py*math.sin(r),6),round(y-px*math.sin(r)-py*math.cos(r),6))
    inst.append(n('pin',str(num),n('uuid',uid(ref+'/pin/'+str(num)))))
  self.items.append(inst)
  # Device fields sit outside the body, with normal symbol typography.
  bounds=[]
  for sub in nodes(libsym,'symbol'):
   m=re.search(r'_(\d+)_(\d+)$',sub[1])
   if m and int(m.group(1)) in [0,unit]:
    for rect in nodes(sub,'rectangle'):
     for key in ['start','end']:
      v=node(rect,key)
      if v:
       px,py=map(float,v[1:3]);bounds.append((x+px*math.cos(r)-py*math.sin(r),y-px*math.sin(r)-py*math.cos(r)))
  top=min((p[1] for p in bounds),default=y-2.54)
  for key,yy in [('Reference',top-4.0),('Value',top-1.7)]:
   at=node(prop(inst,key),'at');at[1:]=[a(x),a(yy),a(angle%180)]
  if name.startswith('Device__') and angle in [0,180]:
   for key,yy in [('Reference',y-1.27),('Value',y+1.27)]:
    at=node(prop(inst,key),'at');at[1:]=[a(x+3.81),a(yy),a(angle%180)]
    ef=node(prop(inst,key),'effects');ef.append(n('justify',a('left')))
  self.components.append({'ref':ref,'value':value,'fp':footprint,'symbol':name,'unit':unit,'pins':pinpos,'dnp':dnp})
  return pinpos
 def fields(self,ref,x,y):
  for inst in nodes([a('dummy'),*self.items],'symbol'):
   if prop(inst,'Reference')[2]==ref:
    for key,yy in [('Reference',y),('Value',y+2.3)]:node(prop(inst,key),'at')[1:]=[a(x),a(yy),a(float(node(inst,'at')[3])%180)]
 def save(self):
  r=n('kicad_sch',n('version',a('20260306')),n('generator','eeschema'),n('generator_version','10.0'),n('uuid',self.uuid),n('paper','A3'),
      n('title_block',n('title',self.title),n('date','2026-10-18'),n('rev','A2'),n('company','STM32C5A3VGT6 开发板'),n('comment',a(1),'仅原理图；接口电平 3.3V')),
      n('lib_symbols',*[deepcopy(self.lib.syms[k])[:1]+['DevBoard:'+k]+deepcopy(self.lib.syms[k])[2:] for k in sorted(self.used)]),*self.items)
  if self.root:r.append(n('sheet_instances',n('path','/',n('page','1'))))
  r.append(n('embedded_fonts',a('no')))
  (ROOT/self.file).write_text(dump(r)+'\n',encoding='utf-8')

def align_wire(page,p,q,mid=None):
 if p[0]==q[0] or p[1]==q[1]:page.wire(p,q)
 elif mid is None:page.wire(p,(q[0],p[1]),q)
 else:page.wire(p,(mid,p[1]),(mid,q[1]),q)
