"""J-Link SRAM to USART3 on CoralC5 test firmware. No flash or persistent ESP changes."""
import os,pathlib,subprocess,sys,re,shutil,struct,datetime
from pathlib import Path
here=Path(__file__).resolve().parent
jl=os.getenv('JL') or shutil.which('JLink.exe') or r'C:\Program Files\SEGGER\JLink\JLink.exe'
def xfer(commands):
 import tempfile
 with tempfile.TemporaryDirectory(prefix='coralc5-swd-') as d:
  (Path(d)/'t.jlink').write_text("connect\n"+commands+"\nexit\n",'ascii')
  a=subprocess.run([jl,'-NoGui','1','-ExitOnError','1','-AutoConnect','0','-If','SWD','-Speed','400','-Device','STM32C5A3VG','-CommandFile','t.jlink'],cwd=d,capture_output=True,timeout=18)
  out=a.stdout.decode('ascii','replace')
  if a.returncode or 'Could not' in out or 'Cannot' in out:
   print('SWD:',[l for l in out.splitlines() if l.startswith(('J-Link>','Error occurred:','Could not','Cannot','WARNING: CPU'))][-4:])
   raise RuntimeError('SWD communication interrupted')
  result={}
  for k,v in re.findall(r'^([0-9A-Fa-f]{8}) = ((?:[0-9A-Fa-f]{8}[ \t]*)+)',out,re.M):
   for i,num in enumerate(v.split()): result[int(k,16)+i*4]=int(num,16)
  return result
def w4(addr,x):return f'w4 0x{addr:08x} 0x{x:08x}\n'
def cmd(n,arg=0,delay=40):return w4(0x20038204,arg)+w4(0x20038200,n)+f'sleep {delay}\n'
def payload(data):
 v=data+bytes((-len(data))%4)
 return ''.join(w4(0x2003a000+i,int.from_bytes(v[i:i+4],'little')) for i in range(0,len(v),4))+cmd(1,len(data),max(35,len(data)//9+20))
def rompacket(op,data=b''):
 pkt=struct.pack('<BBHI',0,op,len(data),0)+data
 return b'\xc0'+pkt.replace(b'\xdb',b'\xdb\xdd').replace(b'\xc0',b'\xdb\xdc')+b'\xc0'
sync=rompacket(8,b'\x07\x07\x12\x20'+b'\x55'*32)
idreq=rompacket(0x14)
def decode(raw):
 frames=[]
 for p in raw.split(b'\xc0'):
  v=p.replace(b'\xdb\xdc',b'\xc0').replace(b'\xdb\xdd',b'\xdb')
  if len(v)<10:continue
  direction,code,n,value=struct.unpack('<BBHI',v[:8])
  if direction!=1 or n+8!=len(v) or n<2:continue
  frames.append((code,value,v[8:]))
 return frames
def readmsg(program):
 pre=xfer('mem32 0x20038000 8\nmem32 0x20038200 4')
 if (pre.get(0x20038000,0)&0xffffff00)!=0xc5a30000 or pre.get(0x20038018) or pre.get(0x20038200)!=0:raise RuntimeError('Bench firmware missing, faulted or busy')
 act=xfer(program+'mem32 0x20038000 2\nmem32 0x20038040 6\nmem32 0x20038200 4')
 if act.get(0x20038000)!=pre[0x20038000] or act.get(0x20038200)!=0 or act[0x20038004]<pre[0x20038004]:raise RuntimeError('Reset during test or missing handshake')
 n=act[0x20038040];print('STM32 UART3 baud',act[0x20038054],'TX',act[0x20038050],'RX',n,'errors',act[0x20038044],'timeout',act[0x2003804c])
 if not n:return b''
 if 'w4 0x20038200 0x00000004' in program and 'w4 0x20038204 0x00000001' not in program and n>2048:
  # Normal boot of a blank part continuously prints invalid header messages.
  r=xfer('mem32 0x20039000 30')
  return b''.join(struct.pack('<I',r[0x20039000+i*4]) for i in range(48))
 if n>4096:raise RuntimeError('RX ring wrapped, repeat with less output')
 amount=(n+3)//4
 r=xfer('mem32 0x20039000 '+format(amount,'X')+'\nmem32 0x20038040 2')
 if r[0x20038040]>4096 or r[0x20038040]<n:raise RuntimeError('RX ring unstable')
 return b''.join(struct.pack('<I',r[0x20039000+i*4])for i in range(amount))[:n]
def printresults(raw):
 text=raw.decode('ascii','ignore')
 for token in ['ESP-ROM:esp32s3','waiting for download','DOWNLOAD(USB/UART0)','invalid header','ready','OK\r\n','ERROR\r\n']:
  if token in text:print('UART marker',repr(token))
 frames=decode(raw)
 print('Valid framed replies:',len(frames),'SYNC',sum(code==8 and st[:2]==b'\0\0' for code,v,st in frames))
 for op,v,st in frames:
  if op==0x14 and len(st)>=22 and st[20:22]==b'\0\0':
   ident=struct.unpack_from('<I',st,12)[0]
   print('ROM chip ID =',ident,'ESP32-S3' if ident==9 else 'unexpected chip')
  if op not in (8,0x14):print('ROM command',hex(op),'status',st[:2].hex(),'value',hex(v))
if __name__=='__main__':
 probe=cmd(2)+cmd(4,1,850)+payload(sync)+payload(idreq)
 actions={'rom':probe,'sync':cmd(2)+payload(sync)+payload(idreq),'normal':cmd(2)+cmd(4,0,550),'at':cmd(2)+payload(b'AT\r\n')+'sleep 200\n'+payload(b'AT+GMR\r\n')+'sleep 350\n','read':''}
 if len(sys.argv)!=2 or sys.argv[1] not in actions:sys.exit('serial_test.py rom | sync | normal | at | read')
 print(datetime.datetime.now().isoformat(timespec='seconds'),sys.argv[1])
 printresults(readmsg(actions[sys.argv[1]]))
