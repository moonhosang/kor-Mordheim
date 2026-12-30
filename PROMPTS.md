# 이 패치를 만든 방법

Claude Code(Claude Opus 5.6)로 만들었습니다.

## A. 번역문으로 다시 만들기
1. Python 3.12에서 `pip install -r requirements.txt`
2. `NotoSerifKR-VF.ttf`, `NotoSansKR-VF.ttf`가 `C:\Windows\Fonts`에 있어야 합니다.
3. `tools/build.py`와 `tools/pack.py`의 `GAME`을 원본 게임의 `mordheim_Data` 경로로 고칩니다.
4. 차례로 실행합니다. `<출력>`은 게임 폴더가 아닌 빈 폴더입니다.
   ```
   python -X utf8 tools/extract.py
   python -X utf8 tools/split.py
   python -X utf8 tools/mkfont.py sans
   python -X utf8 tools/mkfont.py serif
   python -X utf8 tools/build.py <출력>
   python -X utf8 tools/pack.py <출력>
   ```
   제목 글꼴은 번역문에 쓰인 글자를 보고 만듭니다. 번역문을 고쳤다면 `build.py`, `mkfont.py serif`, `build.py` 순서로 한 번 더 돌립니다.
5. `compile.bat`으로 exe를 만듭니다.

## B. 처음부터 번역하기
1. `tools/split.py`가 게임 글에서 이름과 규칙 문장을 가려내고 나머지를 8개 묶음으로 나눕니다. 숫자만 다른 효과 설명은 한 문장으로 묶습니다.
2. 먼저 병종, 아이템, 기술, 주문, 부상, 지명을 뽑아 이름표와 `GLOSSARY.md`를 만듭니다. 어둡고 냉혹한 워해머 세계의 말투에 맞추고 전투단마다 화자의 말투를 정합니다.
3. 묶음마다 작업자 하나씩, 8개를 동시에 번역합니다. 지시 내용은 [`work/AGENT.md`](work/AGENT.md)입니다. `tools/qa.py`가 누락 0이 될 때까지 고칩니다.
4. `tools/merge.py`가 묶음끼리 갈린 표기를 통일하고 다시 검사해 `work/ko.tsv`를 만듭니다.

## 기술 메모
- 글은 `resources.assets`의 TextAsset `loc_en`에 있습니다. 열쇠는 소문자 이름의 FNV-1a 해시입니다.
- 294MB 파일을 다시 쓰지 않습니다. 새 글과 글꼴을 파일 끝에 붙이고 목차의 위치와 크기만 고칩니다.
- Unity의 대체 글꼴 목록을 바꿔도 게임은 Windows 글꼴(굴림체)을 썼습니다. 그래서 게임 글꼴 안에 한글을 직접 더했습니다.
- 은신처와 전투 화면은 `scene_prefabs.assetbundle`에 든 글꼴 사본을 따로 씁니다. 압축 블록은 그대로 두고 목차 블록과 맨 끝만 새로 씁니다.
- 굵기는 영문 획에 맞춰 제목은 Noto Serif KR 500, 본문은 Noto Sans KR 430입니다.
- 게임의 제목 글꼴은 상용입니다. `payload.bin`에는 그 글자가 들어가지 않도록 하고, 설치할 때 사용자의 원본 파일에서 복사합니다. `tools/pack.py`가 글꼴 조각이 섞였는지 검사합니다.
