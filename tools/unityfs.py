import struct,lz4.block,lzma
def cstr(b,p): e=b.find(b'\0',p); return bytes(b[p:e]).decode(),e+1
def parse(b):
    p=12 if b[:8]==b'UnityFS\0' else 13; v,p=cstr(b,p); r,p=cstr(b,p); size,cs,us,fl=struct.unpack_from('>qIII',b,p); p+=20
    p+=b[:8]!=b'UnityFS\0'
    i=b[-cs:] if fl&0x80 else b[p:p+cs]; q=p if fl&0x80 else p+cs; k=fl&63
    d=lz4.block.decompress(i,uncompressed_size=us) if k in(2,3) else i; assert k!=1
    o=16; n,=struct.unpack_from('>I',d,o); o+=4; bl=[]
    for _ in range(n): u,c,f=struct.unpack_from('>IIH',d,o); o+=10; bl.append((u,c,f,q)); q+=c
    n,=struct.unpack_from('>I',d,o); o+=4; nd=[]
    for _ in range(n): a,s,st=struct.unpack_from('>qqI',d,o); o+=20; name,o=cstr(d,o); nd.append((a,s,st,name))
    return dict(hdr=p,fl=fl,hash=d[:16],blocks=bl,nodes=nd,end=q,size=size,ver=(v,r))
def block(b,x): u,c,f,q=x; return b[q:q+c] if f&63==0 else lz4.block.decompress(b[q:q+c],uncompressed_size=u)
