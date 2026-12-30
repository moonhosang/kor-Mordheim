"""번역 + 글꼴 → build/resources.assets, build/Assembly-CSharp.dll
resources.assets는 원본을 통째로 다시 쓰지 않는다. 새 내용을 파일 끝에 붙이고 목차의 위치·크기만 고친다."""
import sys, re, json, os, struct, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + '/tools')
import loc, split, qa
GAME = 'D:/SteamLibrary/steamapps/common/mordheim/mordheim_Data/'
def korean(partial=False):
    head, o = loc.split(open(R + '/backup/loc_en.json', encoding='utf-8', newline='').read()); K = json.load(open(R + '/work/keys.json')); N = split.names(R)
    ids = {t: int(i) for i, t in json.load(open(R + '/work/units.json', encoding='utf-8')).items()}; T = {int(l.split('\t')[0]): l.rstrip('\n').split('\t')[1] for l in open(R + '/work/ko.tsv', encoding='utf-8')}; miss = set(); out = head
    def one(t):
        a = split.auto(t, N)
        if a is not None: return a
        if t not in ids: return t
        if ids[t] not in T: miss.add(ids[t]); return t
        return T[ids[t]]
    for a, h, v, d in o:
        k = K.get(h) or ''; e = split.enc(v)
        if k.startswith('key_') and len(e) == 1: r = e                              # 자판 글자. 능력치 약어 W, S와 글자가 같다
        elif split.auto(e, N) is not None: r = split.auto(e, N)
        elif split.mech(k, v):
            L = []
            for l in e.split('⏎'):
                t, n = split.tmpl(l.strip()); x = one(t)
                L.append(re.sub(r'⟨(\d+)⟩', lambda m: n[int(m[1]) - 1], x))
            r = re.sub(r'(?<!\d)([12])손', lambda m: {'1': '한손', '2': '양손'}[m[1]], '⏎'.join(L))
        else: r = one(e)
        if k.startswith('item_enchant_name_') and r.endswith('의'): r += ' '      # 아이템 이름 앞에 붙는다: "학살의 검"
        r = split.dec(r); assert '"' not in r and '⟨' not in r, (h, r); out += a + r + d
    if miss and not partial: sys.exit(f'번역 안 된 줄 {len(miss)}: {sorted(miss)[:20]}')
    print('안 된 줄', len(miss)); json.loads(re.sub(r',\s*}\s*$', '}', out), strict=False) if '\\' not in out else None
    return out
def dll():
    """get_LocalizedName: 이름 + " " + 강화 → 강화 + 이름, RuneMark: "#종류 #이름" → "#이름#종류" """
    b = bytearray(open(R + '/backup/Assembly-CSharp.dll', 'rb').read())
    il = open(R + '/build/asm.il', encoding='utf-8-sig', errors='replace').read()
    # 1) Item.get_LocalizedName 끝부분. [A 이름 16바이트][ldstr " " 5][B 강화 32][concat]
    p = re.compile(rb'(\x28....\x02\x28....\x6f....)(\x72....)(\x02\x28....\x39\x10\x00\x00\x00\x02\x28....\x6f....\x38\x05\x00\x00\x00\x7e(....))(\x28....\x2a)', re.S); m = p.findall(bytes(b)); assert len(m) == 1, len(m)
    m = p.search(b); b[m.start():m.end()] = m[3] + b'\x7e' + m[4] + m[1] + m[5]
    # 2) RuneMark 생성자. "#" [종류: ldarg.0 call brfalse/bne ldstr br ldstr] " #" [이름: ldarg.0 call] concat4
    q = re.compile(rb'(\x72....)(\x02\x28....[\x16-\x1e]?[\x39\x3a\x3b\x40]\x0a\x00\x00\x00\x72....\x38\x05\x00\x00\x00\x72....)(\x72....)(\x02\x28....)(\x28....\x28....\x2a)', re.S); m = q.findall(bytes(b)); assert len(m) == 1, len(m)
    m = q.search(b); b[m.start():m.end()] = m[1] + m[4] + m[1] + m[2] + m[5]
    open(R + '/build/Assembly-CSharp.dll', 'wb').write(b); print('dll', sum(x != y for x, y in zip(b, open(R + '/backup/Assembly-CSharp.dll', 'rb').read())))
def assets(text, dst):
    import UnityPy
    src = GAME + 'resources.assets'; e = UnityPy.load(src); f = list(e.files.values())[0]; O = f.objects; size = os.path.getsize(src); data = f.header.data_offset
    al = lambda b: b + b'\0' * (-len(b) % 4)
    new = {}
    t = O[1577].get_raw_data(); n = struct.unpack_from('<I', t)[0]; p = 4 + n + (-n % 4); m = struct.unpack_from('<I', t, p)[0]; j = text.encode('utf-8')
    new[1577] = t[:p] + al(struct.pack('<I', len(j)) + j) + t[p + 4 + m + (-m % 4):]
    for i, name, ko in ((2690, 'ARIAL', 'ARIAL'), (2692, 'TrajanPro-Bold', 'Trajan'), (2698, 'TrajanPro-Regular', 'Trajan')):
        t = O[i].get_raw_data(); old = open(R + f'/build/src_{name}.ttf', 'rb').read(); g = open(R + f'/build/{ko}.ttf', 'rb').read(); key = struct.pack('<I', len(old)) + old; assert t.count(key) == 1
        p = t.index(key); new[i] = t[:p] + al(struct.pack('<I', len(g)) + g) + t[p + len(al(key)):]
    shutil.copyfile(src, dst) if not os.path.exists(dst) or os.path.getsize(dst) < size else None
    with open(src, 'rb') as s, open(dst, 'r+b') as h:
        meta = bytearray(s.read(data)); pos = (size + 15) & ~15; h.seek(size); h.truncate(); h.write(b'\0' * (pos - size))
        for i, b in sorted(new.items()):
            q = struct.pack('<qII', i, O[i].byte_start - data, O[i].byte_size); assert meta.count(q) == 1
            a = meta.index(q); meta[a:a + 16] = struct.pack('<qII', i, pos - data, len(b)); b += b'\0' * (-len(b) % 16); h.write(b); pos += len(b)
        struct.pack_into('>I', meta, 4, pos); h.seek(0); h.write(meta)
    print('assets', size, '→', pos)
def bundle(dst):
    """은신처·전투 화면 번들에 따로 든 글꼴 사본도 바꾼다. 원래 블록은 압축된 채로 두고 목차 블록과 맨 끝만 새로 쓴다."""
    import unityfs as U, UnityPy
    b = open(R + '/backup/scene_prefabs.assetbundle', 'rb').read(); a = U.parse(b); B = a['blocks']; assert len(a['nodes']) == 1 and all(x[0] == 131072 for x in B[:-1])
    f = [o for o in UnityPy.load(R + '/backup/scene_prefabs.assetbundle').objects]; F = {o.read().m_Name: o for o in f if o.type.name == 'Font'}; h = f[0].assets_file.header; size = a['nodes'][0][1]; data = h.data_offset
    al = lambda b: b + b'\0' * (-len(b) % 4); raw = b''.join(U.block(b, x) for x in B[:(data + 131071) // 131072]); meta = bytearray(raw); tail = bytearray(U.block(b, B[-1])); base = size - len(tail)
    for i, name, ko in ((0, 'ARIAL', 'ARIAL'), (0, 'TrajanPro-Bold', 'Trajan'), (0, 'TrajanPro-Regular', 'Trajan')):
        o = F[name]; t = o.get_raw_data(); old = open(R + f'/build/src_{name}.ttf', 'rb').read(); g = open(R + f'/build/{ko}.ttf', 'rb').read(); key = struct.pack('<I', len(old)) + old; assert t.count(key) == 1
        p = t.index(key); n = t[:p] + al(struct.pack('<I', len(g)) + g) + t[p + len(al(key)):]; tail += b'\0' * (-(base + len(tail)) % 16)
        q = struct.pack('<qII', o.path_id, o.byte_start - data, o.byte_size); assert meta.count(q) == 1; k = meta.index(q); meta[k:k + 16] = struct.pack('<qII', o.path_id, base + len(tail) - data, len(n)); tail += n
    struct.pack_into('>I', meta, 4, base + len(tail)); m = len(meta) // 131072
    new = [(meta[i * 131072:(i + 1) * 131072], 0) if meta[i * 131072:(i + 1) * 131072] != raw[i * 131072:(i + 1) * 131072] else (b[B[i][3]:B[i][3] + B[i][1]], 3) for i in range(m)] + [(b[x[3]:x[3] + x[1]], x[2]) for x in B[m:-1]]
    blocks = [(131072, len(c), fl) for c, fl in new] + [(min(131072, len(tail) - i), min(131072, len(tail) - i), 0) for i in range(0, len(tail), 131072)]; body = b''.join(bytes(c) for c, _ in new) + bytes(tail)
    n = a['nodes'][0]; info = a['hash'] + struct.pack('>I', len(blocks)) + b''.join(struct.pack('>IIH', *x) for x in blocks) + struct.pack('>IqqI', 1, 0, base + len(tail), n[2]) + n[3].encode() + b'\0'
    import lz4.block; z = lz4.block.compress(info, mode='high_compression', store_size=False); head = b[:a['hdr'] - 20]
    open(dst, 'wb').write(head + struct.pack('>qIII', a['hdr'] + len(z) + len(body), len(z), len(info), a['fl']) + z + body); open(R + '/build/bundle_tail.txt', 'w').write(str(len(tail)))
    e = {o.read().m_Name: o.read_typetree() for o in UnityPy.load(dst).objects if o.type.name == 'Font'}; assert bytes(e['TrajanPro-Bold']['m_FontData']) == open(R + '/build/Trajan.ttf', 'rb').read(); print('bundle', len(b), '→', os.path.getsize(dst))
if __name__ == '__main__':
    t = korean('--partial' in sys.argv); open(R + '/build/loc_ko.json', 'w', encoding='utf-8', newline='').write(t)
    dst = sys.argv[1]; dll(); assets(t, dst + '/resources.assets'); bundle(R + '/build/scene_prefabs.assetbundle')
