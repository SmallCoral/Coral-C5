"""Windows ICMP for the direct CoralC5 bench cable. One fixed peer, no settings changed."""
import ctypes as c, socket, datetime, struct, subprocess, time, sys
from ctypes.wintypes import DWORD, WORD,HANDLE, BOOL, LPVOID
src, dst='192.168.0.3', '192.168.0.32'
def addr(ip):return int.from_bytes(socket.inet_aton(ip),'little')
def require_link():
    ps=r"""$ErrorActionPreference='Stop'
    $n=Get-NetAdapter -InterfaceIndex 16
    if($n.Status -ne 'Up' -or $n.InterfaceDescription -notmatch 'Realtek USB GbE') {throw 'No link on Realtek 16'}
    $a=Get-NetIPAddress -InterfaceIndex 16 -AddressFamily IPv4 | Where-Object {$_.IPAddress -eq '192.168.0.3' -and $_.AddressState -eq 'Preferred'}
    $r=Find-NetRoute -LocalIPAddress 192.168.0.3 -RemoteIPAddress 192.168.0.32
    if(!$a -or !($r | Where-Object {$_.InterfaceIndex -eq 16 -and $_.NextHop -eq '0.0.0.0' -and $_.DestinationPrefix -eq '192.168.0.0/24'})) {throw 'No direct route on Realtek 16'}
    Write-Output "Interface 16 Realtek $($n.LinkSpeed) / source 192.168.0.3 on-link 192.168.0.32" """
    p=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',ps],capture_output=True,timeout=12)
    if p.returncode:sys.exit('Link or direct IPv4 route unavailable, no ping sent')
    print(p.stdout.decode('ascii','replace').strip())
def test():
    require_link()
    dh=c.WinDLL('iphlpapi',use_last_error=True)
    fn=dh.IcmpCreateFile;fn.argtypes=[];fn.restype=HANDLE
    cl=dh.IcmpCloseHandle;cl.argtypes=[HANDLE];cl.restype=BOOL
    ping=dh.IcmpSendEcho2Ex;ping.restype=DWORD
    ping.argtypes=[HANDLE,HANDLE,LPVOID,LPVOID,DWORD,DWORD,LPVOID,WORD,LPVOID,LPVOID,DWORD,DWORD]
    h=fn()
    if not h or h==HANDLE(-1).value:raise c.WinError(c.get_last_error())
    count=0
    try:
        for i in range(3):
            data=(f'CoralC5-Echo-Direct-{i:02}').encode().ljust(32,b'-')
            p=c.create_string_buffer(data)
            buf=c.create_string_buffer(1024)
            c.set_last_error(0)
            n=ping(h,None,None,None,addr(src),addr(dst),p,len(data),None,buf,len(buf),1100)
            stamp=datetime.datetime.now().isoformat(timespec='milliseconds')
            if not n: print(stamp,i,'no echo, Win32 error',c.get_last_error())
            else:
                rid,status,rtt,size=struct.unpack_from('<4sIIH',buf.raw)
                same=socket.inet_ntoa(rid)==dst and status==0 and size==len(data) and data in buf.raw
                print(stamp,i,'status',status,'RTT ms',rtt,'target and payload OK',same)
                count+=same
            if i<2: time.sleep(0.25)
    finally:cl(h)
    print('Replies',count,'/ 3')
    return 0 if count==3 else 1
if __name__=='__main__':sys.exit(test())
