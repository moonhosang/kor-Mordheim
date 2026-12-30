"""설치된 원본 게임 → backup/(영어 글, DLL, 화면 번들), build/src_*.ttf(글꼴). 게임 폴더는 읽기만 한다."""
import os, shutil, UnityPy
from build import GAME, R
os.makedirs(R + '/backup', exist_ok=True); os.makedirs(R + '/build', exist_ok=True)
for f in ('Managed/Assembly-CSharp.dll', 'StreamingAssets/asset_bundle/scene_prefabs.assetbundle'): shutil.copyfile(GAME + f, R + '/backup/' + os.path.basename(f))
for o in UnityPy.load(GAME + 'resources.assets').objects:
    if o.type.name == 'TextAsset':
        d = o.read()
        if d.m_Name.startswith('loc_'): open(R + f'/backup/{d.m_Name}.json', 'wb').write(d.m_Script.encode('utf-8', 'surrogateescape'))
    elif o.type.name == 'Font':
        d = o.read()
        if d.m_FontData: open(R + f'/build/src_{d.m_Name}.ttf', 'wb').write(bytes(d.m_FontData))
