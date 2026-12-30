"""한글 글꼴 만들기: Open Sans(게임에 든 것, Apache 2.0) + Noto Sans KR 430 → build/ARIAL.ttf, 제목용 Goudy Trajan + Noto Serif KR 500 → build/Trajan.ttf"""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.ttLib.scaleUpem import scale_upem
from fontTools import subset
from fontTools.ttLib.tables._g_l_y_f import Glyph
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W = 'C:/Windows/Fonts/'
HAN = set(range(0xAC00, 0xD7A4)) | set(range(0x3131, 0x318F))
PUN = {ord(c) for c in '·…‘’“”—–′″※→←↑↓○●◎◇◆□■△▲▽▼★☆℃×÷±「」『』〈〉《》【】〔〕'}
KS = {c for c in HAN if len(chr(c).encode('cp949')) == 2 and chr(c).encode('cp949')[0] >= 0xA1 and chr(c).encode('cp949')[1] >= 0xA1}  # 완성형 2350자
if os.path.exists(R + '/build/loc_ko.json'): KS |= HAN & {ord(c) for c in open(R + '/build/loc_ko.json', encoding='utf-8').read()}
def noto(name, w, cps):
    o = subset.Options(); o.layout_features = []; o.hinting = False; o.notdef_outline = True; o.drop_tables += ['GSUB', 'GPOS', 'GDEF', 'BASE', 'VORG', 'vhea', 'vmtx', 'DSIG']
    s = subset.Subsetter(o); s.populate(unicodes=cps); f = TTFont(W + name); s.subset(f); return instantiateVariableFont(f, {'wght': w})
def sans():
    b = TTFont(R + '/build/src_ARIAL.ttf'); f = noto('NotoSansKR-VF.ttf', 430, HAN | PUN); scale_upem(f, b['head'].unitsPerEm)
    cm = f.getBestCmap(); have = b.getBestCmap(); order = b.getGlyphOrder()[:]; G = {}
    for cp, g in sorted(cm.items()):
        if cp in have: continue
        n = 'k%04X' % cp; gl = f['glyf'][g]
        if gl.isComposite(): 
            from fontTools.pens.ttGlyphPen import TTGlyphPen
            from fontTools.pens.recordingPen import DecomposingRecordingPen
            p = TTGlyphPen(None); d = DecomposingRecordingPen(f.getGlyphSet()); f.getGlyphSet()[g].draw(d); d.replay(p); gl = p.glyph()
        b['glyf'].glyphs[n] = gl; b['hmtx'].metrics[n] = f['hmtx'].metrics[g]; order.append(n); G[cp] = n
    b.setGlyphOrder(order); b['glyf'].glyphOrder = order
    for t in b['cmap'].tables:
        if t.isUnicode() and t.format in (4, 12): t.cmap.update(G)
    for t in ('GSUB', 'GPOS', 'GDEF', 'DSIG', 'kern', 'LTSH', 'hdmx', 'VDMX'): 
        if t in b: del b[t]
    b['post'].formatType = 3.0; b['maxp'].numGlyphs = len(order); b.save(R + '/build/ARIAL.ttf'); print('sans', len(G))
def serif():
    """제목 글꼴은 상용(Goudy Trajan, CFF)이라 원래 글리프 바이트를 그대로 두고 한글만 덧붙인다. 배포본에는 덧붙인 부분만 들어간다."""
    from fontTools.pens.t2CharStringPen import T2CharStringPen
    b = TTFont(R + '/build/src_TrajanPro-Regular.ttf'); f = noto('NotoSerifKR-VF.ttf', 500, KS | PUN); have = b.getBestCmap(); gs = f.getGlyphSet()
    top = b['CFF '].cff.topDictIndex[0]; cs = top.CharStrings; order = b.getGlyphOrder()[:]; G = {}
    for cp, g in sorted(f.getBestCmap().items()):
        if cp in have: continue
        n = 'k%04X' % cp; w = f['hmtx'][g][0]; pen = T2CharStringPen(w, None); gs[g].draw(pen); c = pen.getCharString(private=top.Private, globalSubrs=top.GlobalSubrs)
        if c.program and w != top.Private.nominalWidthX: pass
        cs.charStringsIndex.append(c); cs.charStrings[n] = len(cs.charStringsIndex) - 1; b['hmtx'].metrics[n] = f['hmtx'][g]; order.append(n); G[cp] = n
    top.charset = order; b.setGlyphOrder(order)
    for t in b['cmap'].tables:
        if t.isUnicode(): t.cmap.update(G)
    for t in ('GSUB', 'GPOS', 'GDEF', 'FFTM'):
        if t in b: del b[t]
    b['maxp'].numGlyphs = len(order); b.save(R + '/build/Trajan.ttf'); print('serif', len(G))
{'sans': sans, 'serif': serif}[sys.argv[1]]()
