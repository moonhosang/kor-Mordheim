"""loc_*.json: 한 줄에 `"해시" : "글",` 하나. 느슨한 JSON(역슬래시, 실제 줄바꿈 등)이라 직접 읽고, 값 자리만 바꿔 쓴다."""
import re
LINE = re.compile(r'^(\s*"(\d+)"\s*:\s*")(.*?)("\s*,?\s*\}?\s*)$', re.S)
def split(text):
    """[(앞, 해시, 값, 뒤)] 와 머리"""
    p = [m.start() for m in re.finditer(r'(?m)^\s*"\d+"\s*:\s*"', text)]; head = text[:p[0]]; out = []
    for a, b in zip(p, p[1:] + [len(text)]):
        m = LINE.match(text[a:b]); assert m, text[a:a + 200]; out.append((m[1], m[2], m[3], m[4]))
    assert head + ''.join(a + c + d for a, _, c, d in out) == text; return head, out
def fnv(s):
    h = 0x811c9dc5
    for c in s: h = ((h ^ ord(c)) * 0x01000193) & 0xffffffff
    return h
