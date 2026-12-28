"""Run the actual ARM Ethernet frame handler out of bench.bin with emulated SRAM. Not a cable test."""
import pathlib,struct,subprocess,unicorn
from unicorn import Uc,UC_ARCH_ARM,UC_MODE_THUMB,UC_MODE_MCLASS
from unicorn.arm_const import UC_ARM_REG_SP,UC_ARM_REG_LR,UC_ARM_REG_R0,UC_ARM_REG_R1
from pathlib import Path
import random
s={k:int(a,16) for a,_,k in (l.split() for l in subprocess.check_output(['arm-none-eabi-nm','-n','bench.elf'],text=True).splitlines() if len(l.split())==3)}
F=0x08000000;S=0x20000000
u=Uc(UC_ARCH_ARM,UC_MODE_THUMB|UC_MODE_MCLASS)
u.mem_map(F,65536);u.mem_write(F,Path("bench.bin").read_bytes());u.mem_map(S,262144);u.mem_map(0x40028000,8192)
def get(a):return int.from_bytes(u.mem_read(a,4),'little')
def packet(b):
 u.mem_write(s['rbuf'],b)
 i=get(s['ti']);p=s['td']+16*i;u.mem_write(p,bytes(16))
 u.reg_write(UC_ARM_REG_SP,S+0x40000);u.reg_write(UC_ARM_REG_LR,F+0xf001)
 u.reg_write(UC_ARM_REG_R0,s['rbuf']);u.reg_write(UC_ARM_REG_R1,len(b))
 u.emu_start(s['handle']|1,F+0xf000,count=200000)
 if i==get(s['ti']):return b''
 assert (get(p+12)&0xf0000000)==0xb0000000
 return bytes(u.mem_read(get(p),get(p+8)))
def checksum(b):
 if len(b)%2:b+=b'\0'
 n=sum(int.from_bytes(b[i:i+2],'big')for i in range(0,len(b),2))
 while n>>16:n=(n>>16)+(n&65535)
 return struct.pack('!H',65535-n)
peer=bytes.fromhex('020102030405');board=bytes.fromhex('02c5a3000020')
remote=bytes([192,168,0,3]);local=bytes([192,168,0,32])
arp=b'\xff'*6+peer+bytes.fromhex('08060001080006040001')+peer+remote+bytes(6)+local+bytes(18)
a=packet(arp)
assert a==peer+board+bytes.fromhex('08060001080006040002')+board+local+peer+remote+bytes(18),a.hex()
assert not packet(arp[:41]+b'\x45'+arp[42:])
print("Offline ARM handler: ARP reply and unrelated ARP drop OK")
r=random.Random(3)
for size in (0,1,15,32,55,512,1471,1472):
 data=r.randbytes(size)
 icmp=bytes.fromhex('080000001234abcd')+data
 icmp=icmp[:2]+checksum(icmp)+icmp[4:]
 ip=bytes.fromhex('4500')+struct.pack('!H',28+size)+bytes.fromhex('2233400040010000')+remote+local
 ip=ip[:10]+checksum(ip)+ip[12:]
 b=board+peer+bytes.fromhex('0800')+ip+icmp
 c=packet(b)
 assert c[:12]==peer+board and c[26:34]==local+remote and c[34:36]==bytes(2)
 assert c[38:42+size]==icmp[4:] and checksum(c[14:34])==checksum(c[34:42+size])==bytes(2)
 assert not packet(b[:22]+b'\x10'+b[23:])
 assert not packet(b[:-1]+bytes([b[-1]^2]))
 assert not packet(b[:-1])
print("Offline ARM handler: 8 echo sizes (0..1472) OK; 24 damaged/truncated inputs dropped")
