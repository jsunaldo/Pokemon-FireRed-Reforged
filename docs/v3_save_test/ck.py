import struct,sys
d=open(sys.argv[1],'rb').read()
def ck(b):
    s=0
    for i in range(0,len(b)//4*4,4): s=(s+struct.unpack_from('<I',b,i)[0])&0xffffffff
    return ((s>>16)+s)&0xffff
sizes={0:0xF24,1:3968,2:3968,3:3968,4:0x3D68-3*3968,13:0x8344-8*3968}
for i in range(0,28):
    s=d[i*4096:(i+1)*4096]; sig=struct.unpack_from('<I',s,0xFF8)[0]
    if sig!=0x8012025: continue
    sid,chk,_,cnt=struct.unpack_from('<HHII',s,0xFF4)
    print(i,'id',sid,hex(chk),hex(ck(s[:sizes.get(sid,3968)])),cnt)
