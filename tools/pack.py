"""빌드 결과물을 '게임 원본과의 차이'로 바꿔 work/payload.bin 에 담음. 원본 파일의 내용은 들어가지 않음"""
import hashlib, os, struct, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GAME = 'D:/SteamLibrary/steamapps/common/mordheim/mordheim_Data/'; B = 12

def delta(a, b):
    """b 를 (a 의 어디서 몇 바이트 복사, 새 바이트) 의 나열로 바꿈"""
    idx = {}
    for i in range(0, len(a) - B + 1): idx.setdefault(a[i:i + B], i)
    ops = []; lit = bytearray(); i = 0; near = 0
    while i < len(b):
        k = b[i:i + B]; j = near + i if 0 <= near + i <= len(a) - B and a[near + i:near + i + B] == k and len(k) == B else idx.get(k)
        if j is None: lit.append(b[i]); i += 1; continue
        n = B
        while i + n < len(b) and j + n < len(a) and a[j + n] == b[i + n]: n += 1
        ops.append((bytes(lit), j, n)); lit.clear(); near = j - i; i += n
    ops.append((bytes(lit), 0, 0))
    return struct.pack('<I', len(ops)) + b''.join(struct.pack('<III', len(l), j, n) for l, j, n in ops) + b''.join(l for l, _, _ in ops)

def inplace(a, b):
    """제자리에서 일부만 바뀌거나 뒤에 덧붙은 큰 파일용. 형식은 delta 와 같음"""
    n = min(len(a), len(b)); d = np.nonzero(np.frombuffer(a, 'u1', n) != np.frombuffer(b, 'u1', n))[0]; ops = []; at = 0
    if len(d):
        cut = np.nonzero(np.diff(d) > 24)[0]; S = np.r_[d[0], d[cut + 1]]; E = np.r_[d[cut], d[-1]] + 1
        lit = b''
        for x, y in zip(S.tolist(), E.tolist()): ops.append((lit, at, x - at)); lit = b[x:y]; at = y
    else: lit = b''
    ops += [(lit, at, n - at), (b[n:], 0, 0)]
    return struct.pack('<I', len(ops)) + b''.join(struct.pack('<III', len(l), j, c) for l, j, c in ops) + b''.join(l for l, _, _ in ops)

def appended(a, b, lo, hi):
    """앞은 제자리 수정, 뒤는 덧붙은 파일. 덧붙은 글꼴에 든 원래 글리프는 원본 [lo:hi]에서 복사하게 해서 배포본에 넣지 않음"""
    x, y = inplace(a, b[:len(a)]), delta(a[lo:hi], b[len(a):]); n, m = struct.unpack_from('<I', x)[0], struct.unpack_from('<I', y)[0]
    h = bytearray(y[4:4 + m * 12])
    for i in range(m): struct.pack_into('<I', h, i * 12 + 4, struct.unpack_from('<I', h, i * 12 + 4)[0] + lo)
    return struct.pack('<I', n + m) + x[4:4 + n * 12] + bytes(h) + x[4 + n * 12:] + y[4 + m * 12:]

def apply(a, d):
    n, = struct.unpack_from('<I', d); q = 4 + n * 12; o = bytearray()
    for i in range(n):
        l, j, c = struct.unpack_from('<III', d, 4 + i * 12); o += d[q:q + l]; q += l; o += a[j:j + c]
    return bytes(o)

def bundle(a, b, font):
    """블록 목차가 앞에서 늘어나 전체가 밀린 번들. 원래 압축 블록은 원본에서, 글꼴은 resources.assets 원본 구간에서 복사"""
    import unityfs as U
    x, y = U.parse(a), U.parse(b); ops = []; lit = b[:y['blocks'][0][3]]; n = len(x['blocks']) - 1
    for i in range(n):
        p, q = x['blocks'][i], y['blocks'][i]; s, t = a[p[3]:p[3] + p[1]], b[q[3]:q[3] + q[1]]
        if s == t: ops.append((lit, p[3], p[1])); lit = b''
        else: lit += t
    ops.append((lit, 0, 0)); d = delta(font, b[y['blocks'][n][3]:]); m, = struct.unpack_from('<I', d); h = bytearray(d[4:4 + m * 12])
    for i in range(m): struct.pack_into('<I', h, i * 12 + 4, struct.unpack_from('<I', h, i * 12 + 4)[0] + len(a))
    return struct.pack('<I', len(ops) + m) + b''.join(struct.pack('<III', len(l), j, c) for l, j, c in ops) + bytes(h) + b''.join(l for l, _, _ in ops) + d[4 + m * 12:]

LO, HI = 89591944, 91832792          # resources.assets 원본에서 글꼴이 든 구간
if __name__ == '__main__':
    big = open(GAME + 'resources.assets', 'rb').read(); font = big[LO:HI]; t = open(ROOT + '/build/src_TrajanPro-Regular.ttf', 'rb').read(); out = []
    SCENE = 'mordheim_Data/StreamingAssets/asset_bundle/scene_prefabs.assetbundle'
    for rel, src, p in (('mordheim_Data/resources.assets', None, sys.argv[1] + '/resources.assets'), ('mordheim_Data/Managed/Assembly-CSharp.dll', '/backup/Assembly-CSharp.dll', ROOT + '/build/Assembly-CSharp.dll'), (SCENE, '/backup/scene_prefabs.assetbundle', ROOT + '/build/scene_prefabs.assetbundle')):
        a = open(ROOT + src, 'rb').read() if src else big; b = open(p, 'rb').read(); k = 0
        if not src: d = appended(a, b, LO, HI)
        elif rel == SCENE: d = bundle(a, b, font); k = len(font)
        else: d = inplace(a, b)
        assert apply(a + font if k else a, d) == b
        assert not any(t[i:i + 64] in d for i in range(4096, len(t) - 64, 997)), '상용 글꼴 조각이 들어감'
        out.append((rel, hashlib.sha1(a).digest(), hashlib.sha1(b).digest(), d, k)); print(rel, len(d))
    raw = struct.pack('<I', len(out))
    for rel, x, y, d, k in out: e = rel.encode(); raw += struct.pack('<I', len(e)) + e + x + y + struct.pack('<I', len(d)) + d + struct.pack('<II', LO if k else 0, k)
    z = zlib.compressobj(9, zlib.DEFLATED, -15); z = z.compress(raw) + z.flush()
    open(os.path.join(ROOT, 'work', 'payload.bin'), 'wb').write(z); print('payload', len(z) // 1024, 'KB')
