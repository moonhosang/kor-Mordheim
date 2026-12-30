"""번역 검사: python tools/qa.py [묶음번호]"""
import sys, re, json, glob, collections, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n='*'):
    T = {}; bad = []
    for f in sorted(glob.glob(f'{R}/work/raw/{n}_*.tsv')):
        for i, l in enumerate(open(f, encoding='utf-8-sig').read().split('\n'), 1):
            if not l.strip(): continue
            p = l.rstrip('\r').split('\t')
            if len(p) != 2 or not p[0].isdigit(): bad.append((os.path.basename(f), i, l[:80])); continue
            T[int(p[0])] = p[1]
    return T, bad
TOK = re.compile(r'⟨\d+⟩|\{\d+[^}]*\}|</?[^<>]*>|\[[\w+\-]+\]|⏎')
def check(e, k):
    r = []; a, b = collections.Counter(TOK.findall(e)), collections.Counter(TOK.findall(k))
    if a != b: r.append(f'토큰 빠짐{list((a-b).elements())} 더함{list((b-a).elements())}')
    if '"' in k or '\\' in k: r.append('쓸 수 없는 글자 " \\')
    d = 0
    for t in re.findall(r'</?[^<>]*>', k):
        d += -1 if t.startswith('</') else 1
        if d < 0: r.append('태그 순서'); break
    if not re.search('[가-힣]', k) and re.search('[a-z]{3}', re.sub(TOK, '', e)): r.append('한글 없음')
    if re.search('[぀-ヿ一-鿿]', k): r.append('한자·가나')
    w = re.findall(r'[A-Za-z]{4,}', re.sub(TOK, '', k))
    if w and re.search('[가-힣]', k): r.append('영어 남음 ' + ' '.join(w[:4]))
    if re.search(r'(\{\d\}|⟨\d+⟩)(은|는|이|가|을|를|와|과)(?![가-힣(])', re.sub(r'</>', '', k)): r.append('자리 뒤 조사')
    n = lambda s: len(re.sub(TOK, '', s))
    if n(e) > 60 and n(k) < n(e) * .25: r.append('너무 짧음')
    if 3 < n(e) <= 24 and n(k) > n(e) * 1.1 + 2: r.append('칸보다 길 수 있음')
    return r
if __name__ == '__main__':
    err = miss = 0
    for n in (['%02d' % int(sys.argv[1])] if len(sys.argv) > 1 else ['%02d' % i for i in range(1, 9)]):
        T, bad = load(n)
        for b in bad: print('형식', b); err += 1
        for l in open(f'{R}/work/src/{n}.txt', encoding='utf-8'):
            i, k, e = l.rstrip('\n').split('\t'); i = int(i)
            if i not in T: miss += 1; continue
            for x in check(e, T[i]): print(i, k, x, '|', e[:60], '|', T[i][:60]); err += 1
    print('누락', miss, '확인할 줄', err)
