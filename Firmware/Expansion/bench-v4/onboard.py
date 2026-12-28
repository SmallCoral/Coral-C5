"""Only on an ESP32-S3 in standard UART download mode. Volatile IO mux settings only."""
import serial_test as s
from serial_test import struct,decode,payload,cmd,readmsg,rompacket,idreq,sync
import sys
mux17,mux18,mux43,mux44=0x60009048,0x6000904C,0x600090B0,0x600090B4
rxfunc,tx17,tx43,en1=0x60004184,0x60004598,0x60004600,0x6000402C
regs=[mux17,mux18,mux43,mux44,rxfunc,tx17,tx43,en1]
def read(a):
 assert a in regs
 return payload(rompacket(0x0a,struct.pack('<I',a)))
def write(a,d,m):
 assert a in regs
 return payload(rompacket(0x09,struct.pack('<IIII',a,d,m,0)))
def probe():
 x=decode(readmsg(cmd(2)+payload(idreq)+''.join(read(r) for r in regs)))
 valid=[b for k,v,b in x if k==0x14 and len(b)>=22 and b[20:22]==bytes(2) and int.from_bytes(b[12:16],'little')==9]
 if not valid:raise RuntimeError("ESP32-S3 ROM not confirmed")
 vals=[v for code,v,b in x if code==10 and b[:2]==bytes(2)]
 if len(vals)!=len(regs):raise RuntimeError("No complete readback for the IO registers")
 print('ESP32-S3 id 9.', 'I/O readbacks:', ' '.join(hex(v) for v in vals))
 return dict(zip(regs,vals))
def change():
 old=probe()
 if old[en1]&(1<<11) or (old[mux43]>>12)&7 or (old[mux44]>>12)&7:raise RuntimeError('Unexpected UART0 state')
 # Read UART0 from IO18 via the GPIO matrix, with weak pull-up. IO44 is input only.
 a=cmd(2)+write(mux18,0x1300,0x7380)+write(rxfunc,0x80|18,0xff)
 a+=write(mux44,0x1000,0x7380)
 # Prepare a high-impedance path for IO43 before routing the same TXD signal to IO17.
 a+=write(tx43,0x500,0xfff)+write(tx17,12,0xfff)+write(mux17,0x1800,0x7f80)+write(mux43,0x1000,0x7380)
 c=decode(readmsg(a));print("I/O replies",sum(1 for k,v,b in c if k==9 and b[:2]==bytes(2)))
 new=probe()
 assert new[tx17]&0xfff==12 and new[rxfunc]&255==146
 assert (new[mux43]&0x7380)==0x1000 and new[tx43]&0xfff==0x500 and new[en1]&(1<<11)==0
 assert new[mux44]&0x7380==0x1000 and new[mux17]&0x7f80==0x1800 and new[mux18]&0x7380==0x1300
 print('UART0 now RX IO18, TX IO17. GPIO43 output disabled, GPIO44 input disabled.')
def exercise():
 raw=readmsg(cmd(2)+(payload(sync)+payload(idreq))*5)
 t=decode(raw)
 ids=sum(1 for k,v,b in t if k==20 and len(b)>=22 and b[20:22]==b'\0\0' and b[12:16]==bytes([9,0,0,0]))
 sy=sum(1 for k,v,b in t if k==8 and b[:2]==b'\0\0')
 print('5 rounds: ROM SYNC packets',sy,'of 40, chip-ID=9',ids,'of 5')
 assert ids==5 and sy==40
if __name__=='__main__':
 if sys.argv[1]=='remap':
  try:
   change();exercise()
  finally:
   print("Rebooting ESP32-S3 normally to clear temporary settings")
   s.printresults(readmsg(cmd(2)+cmd(4,0,600)))
 elif sys.argv[1]=='read':probe()
 elif sys.argv[1]=='echo':exercise()
