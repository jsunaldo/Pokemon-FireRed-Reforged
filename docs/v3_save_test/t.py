import socket, sys, time, re, struct, subprocess, os
MAP='/private/tmp/save_test/pokefirered_modern.map'
def sym(n):
    m=re.search(r'^\s+(0x[0-9a-f]+)\s+'+re.escape(n)+r'$',open(MAP).read(),re.M); return int(m.group(1),16)
class G:
    def __init__(s):
        for _ in range(100):
            try: s.s=socket.create_connection(('127.0.0.1',2345)); break
            except OSError: time.sleep(0.2)
        s.s.settimeout(10); s.buf=b''
    def pkt(s):
        while True:
            while b'#' not in s.buf or len(s.buf)<s.buf.index(b'#')+3: s.buf+=s.s.recv(65536)
            i=s.buf.find(b'$'); j=s.buf.index(b'#',i); p=s.buf[i+1:j]; s.buf=s.buf[j+3:]; s.s.sendall(b'+'); return p.decode()
    def cmd(s,d):
        s.s.sendall(('$%s#%02x'%(d,sum(d.encode())&255)).encode())
        while True:
            r=s.pkt()
            if r[:1] not in 'ST': return r
    def read(s,a,n):
        out=b''
        for o in range(0,n,128):
            out+=bytes.fromhex(s.cmd('m%x,%x'%(a+o,min(128,n-o))))
        return out
rom, wait = sys.argv[1], float(sys.argv[2])
p=subprocess.Popen(['/Applications/mGBA.app/Contents/MacOS/mGBA','-g','-C','fpsTarget=600','-C','audioSync=0','-C','videoSync=0',rom],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
g=G(); g.s.sendall(b'$c#63'); time.sleep(wait); g.s.sendall(b'\x03'); 
while True:
    r=g.pkt()
    if r[:1] in 'ST': break
d=g.read(sym('gSaveTest'),160); v=struct.unpack('<40I',d)
names="MAGIC PHASE DONE SAVE_STATUS SET_OK CLEARED_OK RELOAD_OK LEGACY_OK T_NORMAL_OPP T_NORMAL_SPECIES T2_OPP T2_SPECIES T2_LEVEL T3_OPP T0_OPP T2_FLAG768 T2_FLAG414 BOOT_VERIFY FILESTATUS OOB SB2SIZE SB1SIZE BOOTCHK SB2PTR SB1PTR SB1F BOOTLEG".split()
for i,n in enumerate(names): print('%-16s %d (0x%x)'%(n,v[i],v[i]))
g.s.sendall(b'$c#63'); time.sleep(0.5)
subprocess.run(['osascript','-e','tell application "mGBA" to quit'],capture_output=True)
try: p.wait(15)
except Exception: p.terminate(); p.wait()
