"""영문 → 번역 묶음. work/src/NN.txt (번호<TAB>키<TAB>영문), work/units.json (번호→영문 원형)"""
import sys, re, json, os
sys.path.insert(0, os.path.dirname(__file__)); import loc
COL = {'#ff6600ff':'o','#ffcc5fff':'y','#ffcc66ff':'z','#9900ccff':'p','#529fffff':'b','#b65df5ff':'v'}
NUM = re.compile(r'(?<![\w{#])\d+(?:\.\d+)?')
def enc(s):                      # 색 태그를 짧게, 줄바꿈을 ⏎로
    s = s.replace('\r\n', '\n').replace('\r', '\n').replace('\\“', '“').replace('\\”', '”')
    s = re.sub(r'<color=(#\w+)>', lambda m: '<%s>' % COL.get(m[1], m[1]), s).replace('</color>', '</>')
    return s.replace('\n', '⏎').replace('\t', ' ')
def dec(s):
    s = s.replace('⏎', '\n'); inv = {v: k for k, v in COL.items()}
    return re.sub(r'<(#\w+|[%s])>' % ''.join(inv), lambda m: '<color=%s>' % inv.get(m[1], m[1]), s).replace('</>', '</color>')
def tmpl(l):                     # 숫자를 ⟨1⟩ ⟨2⟩ … 로
    n = []
    parts = re.split(r'(<[^>]*>|\{\d\})', l)
    for i in range(0, len(parts), 2):
        def f(m): n.append(m[0]); return '⟨%d⟩' % len(n)
        parts[i] = NUM.sub(f, parts[i])
    return ''.join(parts), n
MECH = re.compile(r'(enchant_desc|skill_desc|item_enchant|perk_desc|warband_skill_desc|item_desc|attribute_desc|item_name_book|task_desc|faction_rank)')
def mech(k, v): return bool(MECH.match(k or '')) or (not k and bool(re.search(r'Effect Type:|Effect:</|Effect:<|Target:</|Mastery</|Mastery:', v)))
AUTO = re.compile(r'^(<\w>)?\s*(Master Formula|Formula|Training): (.*?)\s*(</>)?$')
def names(root):
    return json.load(open(root + '/work/names.json', encoding='utf-8'))
def auto(e, N):
    """이름표로 바로 정해지는 값"""
    m = AUTO.match(e)
    if m:
        x = N.get(m[3].lower())
        if m[3] == 'Unknown': x = '미지의'
        if x: r = {'Master Formula': f'{x} 상급 제조법', 'Formula': f'{x} 제조법', 'Training': f'훈련서: {x}'}[m[2]]; return (m[1] or '') + r + (m[4] or '')
    m = re.match(r'^(<[^>]+>)?(\s*)(.*?)(\s*)(</>)?$', e)
    if m and m[3].lower() in N: return (m[1] or '') + N[m[3].lower()] + (m[5] or '')
if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    _, o = loc.split(open(root + '/backup/loc_en.json', encoding='utf-8', newline='').read()); K = json.load(open(root + '/work/keys.json')); N = names(root)
    U = {}; rows = []
    def add(k, t, m):
        if t in U or not re.search('[A-Za-z]', re.sub(r'<[^>]*>', '', t)): return
        if auto(t, N) is not None: return
        U[t] = len(U) + 1; rows.append((U[t], k or '-', t, m))
    for _, h, v, _ in o:
        k = K.get(h); e = enc(v)
        if auto(e, N) is not None: continue
        if mech(k, v):
            for l in e.split('⏎'): add(k, tmpl(l.strip())[0], 1)
        else: add(k, e, 0)
    json.dump({i: t for t, i in U.items()}, open(root + '/work/units.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    W = lambda r: sum(len(x[2]) for x in r)
    story = re.compile(r'mission_(camp|victory|defeated)|unit_desc|main_camp|cut_scene|com_wb_desc|hideout_history|faction_(rank|cons)|injury_retire')
    def grp(r):
        if r[3]: return 'A'
        if story.match(r[1]) or (r[1] == '-' and len(r[2]) > 400 and 'tutorial' not in r[2].lower()) : return 'C'
        return 'B'
    G = {g: [r for r in rows if grp(r) == g] for g in 'ABC'}; print({g: (len(r), W(r)) for g, r in G.items()})
    os.makedirs(root + '/work/src', exist_ok=True)
    for f in os.listdir(root + '/work/src'): os.remove(root + '/work/src/' + f)
    tot = sum(map(W, G.values())); n = 0
    for g in 'ABC':
        k = max(1, round(8 * W(G[g]) / tot)); lim = W(G[g]) / k; cur = []; c = 0; parts = [cur]
        for r in G[g]:
            if c >= lim * len(parts) and len(parts) < k: cur = []; parts.append(cur)
            cur.append(r); c += len(r[2])
        for p in parts:
            n += 1; open(root + f'/work/src/{n:02d}.txt', 'w', encoding='utf-8', newline='\n').write(''.join(f'{i}\t{k}\t{t}\n' for i, k, t, _ in p)); print(f'{n:02d}', g, len(p), W(p), p[0][1], '~', p[-1][1])
