# 번역 지침과 용어집 — Mordheim: City of the Damned

## 1. 이 게임
워해머 판타지 세계, 혜성이 떨어져 폐허가 된 도시 모드하임에서 전투단이 위어드스톤을 두고 싸우는 어두운 전술 RPG다. 유머보다 음산함, 종교적 광기, 냉혹함이 앞선다. 밝은 RPG 말투나 요즘 유행어는 쓰지 않는다.

## 2. 문체
- **UI·버튼·이름**: 짧은 명사형. (장착, 나가기, 전투단 선택)
- **효과 설명**: 명사형으로 끊는다. "근접 피해 ⟨1⟩% 증가", "공포에 면역", "대상이 기절하지 않음". 문장이 길면 "~한다"체. 마침표는 원문을 따른다.
- **안내창·튜토리얼·질문**: "~합니다", "~하시겠습니까?"
- **서술(세계관, 병종 설명)**: "~다"체, 무게 있는 문어체.
- **캠페인 편지·연설** (따옴표로 열림): 화자마다 고정
  - 인간 용병단: 귀족 가문의 대리인이 대장에게. 격식 있는 "~하오/~시오" 하오체.
  - 지그마 자매회: 대모·예언자가 자매들에게. 엄숙한 "~하라, ~이니라"가 섞인 "~다/~라"체. '자매들이여'.
  - 빙의체 교단: 그림자 군주를 섬기는 마기스터·메르가. 음침하고 도취된 "~하라, ~리라"체.
  - 스케이븐(필치 샤프테일): 말을 겹쳐 쓰는 버릇(many-many, kill-slay)을 "많이-많이", "죽여-죽여", "빨리-빨리"처럼 하이픈으로 살린다. 간사하고 조급한 반말. man-thing=인간놈, she-thing=계집놈, dead-thing=죽은놈, hunter-thing=사냥꾼놈, monster-thing=괴물놈, yes-yes=그래-그래. 문장은 짧고 알아들을 수 있게.
  - 언데드: 폰 카르슈타인 백작을 섬기는 귀족 뱀파이어·강령술사. 거만하고 우아한 "~네, ~게"의 하게체.
  - 마녀사냥꾼: 광신적이고 단호한 "~다, ~하라"체. 이단, 정화, 화형.
- 원문의 “ ” ‘ ’ 따옴표는 같은 자리에 같은 종류로 둔다. 곧은 큰따옴표(")와 역슬래시(\)는 절대 쓰지 않는다. (파일이 깨진다)

## 3. 표기 규칙
- `⟨1⟩ ⟨2⟩`는 숫자 자리다. 번호를 그대로, 빠짐없이 쓴다. 순서는 바꿔도 된다. `{0}` 같은 자리도 같다.
- `<o>…</>` 등 색 태그는 개수와 짝을 지킨다. 단어 순서에 맞춰 옮겨도 된다. `⏎`는 줄바꿈이며 개수를 지킨다. `[action]` 같은 대괄호 이름은 그대로 둔다.
- `{0}` 뒤에는 조사를 바로 붙이지 않게 문장을 짠다. ("{0} 고용: 금화 {1}닢") 꼭 필요하면 "을(를)", "이(가)", "은(는)".
- OP, SP, XP, AI, HUD, DLC는 그대로. 단독 이름일 때만 Offence Points=공격 점수(OP), Strategy Points=전략 점수(SP). "gold"·"gc"·"Gold Crowns"=금화 ("⟨1⟩ gc" → "금화 ⟨1⟩닢", "{0}gc" → "금화 {0}").
- m, meters → "⟨1⟩m". turn(s) → "⟨1⟩턴". Turn=턴 (Your Turn=아군 턴, Enemy Turn=적 턴), Round=라운드, Phase=단계.
- 영어 이름을 괄호로 덧붙이지 않는다. 독일어식 고유명사는 독일어 발음으로 적는다.

## 4. 규칙 용어
이름표 `work/names.json`(영문 소문자 → 한국어)이 우선한다. 병종, 아이템, 기술, 효과, 부상, 전투단 이름은 모두 거기 있으니 문장 안에서도 같은 말을 쓴다.

| 원문 | 번역 | 원문 | 번역 |
|---|---|---|---|
| warband | 전투단 | warrior / unit | 전사 |
| Impressive (warrior) | 거한 (거한 전사) | Henchman / Hero / Leader | 부하 / 영웅 / 지도자 |
| Hired Sword | 고용 검객 | Dramatis Personae | 주요 인물 |
| Out of Action | 전투 불능 | Knocked down / Stunned | 쓰러짐 / 기절 |
| All Alone | 고립 | Fear / Terror / Stupidity | 공포 / 경악 / 우둔 |
| ~ test, check | ~ 판정 | Rout / Rout test | 패주 / 패주 판정 |
| Morale | 사기 | Initiative / Initiative Ladder | 주도력 / 행동 순서표 |
| Engage(d) / Disengage / Flee | 교전 (중) / 교전 이탈 / 도주 | Charge / Ambush / Overwatch | 돌격 / 매복 / 경계 사격 |
| Dodge / Parry | 회피 / 쳐내기 | Counter-attack | 반격 |
| Stance | 자세 | Aim / Shoot / Reload | 조준 / 사격 / 재장전 |
| Climb / Leap / Jump down | 오르기 / 건너뛰기 / 뛰어내리기 | Critical hit | 치명타 |
| Hit chance (melee/range) | 명중률 (근접/원거리) | Armour Absorption | 방어구 흡수율 |
| Wounds | 생명력 | Damage | 피해 |
| Resistance / Immune to | 저항 / ~에 면역 | Bypass(es) | 관통, 무시 |
| Buff / Debuff | 강화 효과 / 약화 효과 | Stackable / Not Stackable | 중첩 가능 / 중첩 불가 |
| Mastery / Master(y) (등급) | 숙련 | Skill / Spell / Prayer | 기술 / 주문 / 기도 |
| Active / Passive | 능동 / 지속 | Mutation | 돌연변이 |
| Casting (Spellcasting) chance | 시전 확률 (주문 시전 확률) | Arcane / Divine | 비전 / 신성 |
| Tzeentch's Curse | 젠취의 저주 | Divine Wrath | 신의 분노 |
| Target / Self / ally / enemy | 대상 / 자신 / 아군 / 적 | radius / arc / cone | 반경 / 부채꼴 / 원뿔 |
| Effect Type: Skill / Magic / Mechanic / Injury | 효과 종류: 기술 / 마법 / 규칙 / 부상 | Effect: / Target: / Mastery: | 효과: / 대상: / 숙련: |
| Enchantment / Rune / Mark | 마법부여 / 룬 / 문양 | Formula / Master Formula | 제조법 / 상급 제조법 |
| Quality: Normal / Fine / Masterwork | 일반 / 상급 / 걸작 | 1-Handed / 2-Handed | 한손 / 양손 |
| Wyrdstone / warpstone | 위어드스톤 / 워프스톤 | Fragment / Shard / Cluster | 조각 / 파편 / 덩어리 |
| Idol | 우상 | Wagon / cart | 수레 |
| Hideout | 은신처 | Upkeep / Treatment | 유지비 / 치료 (치료비) |
| Faction / Reputation | 세력 / 평판 | Shipment / Request | 납품 / 요구 |
| Rank / Warband Rank / Veteran Rank | 등급 / 전투단 등급 / 노련 등급 | Veteran Skill | 노련 기술 |
| Rating (Warband, Warrior) | 평가치 | Roster / Reserve | 명단 / 예비대 |
| Market / Market Rotation / Sale | 시장 / 상품 교체 / 할인 판매 | Stash, Chest | 보관함 / 상자 |
| Scout | 정찰병 (보내기=정찰) | Deployment | 배치 |
| Skirmish / Exhibition / Contest | 교전 / 친선전 / 경쟁전 | Campaign / Story mission | 캠페인 / 이야기 임무 |
| Mission: Easy … | 임무 | Objective / Battleground | 목표 / 전장 |
| Victory: Decisive / Crushing / Tactical | 결정적 / 압도적 / 전술적 승리 | Defeat | 패배 |
| Loot / Search / Spoils of War | 전리품 / 뒤지기 / 전리품 | Beacon | 표식 |
| Overview / Strategy View | 전술 지도 | Lobby / Host | 로비 / 방장 |
| Trap / Lockpicking | 함정 / 자물쇠 따기 | Injury (permanent) | 부상 (영구 부상) |
| Perk | 특성 | Skill Discount | 기술 할인 |
| Item Gift / Enchantment Pack | 아이템 선물 / 마법부여 꾸러미 | Agent (Loyal, Trusted, Preferred) | 대리인 (충직한, 신임받는, 선호하는) |

능력치: Strength 힘, Toughness 강인함, Agility 민첩, Leadership 통솔력, Intelligence 지능, Alertness 경계심, Weapon Skill 무기술, Ballistic Skill 사격술, Accuracy 정확도, Movement 이동력. 묶음 이름: Physical 육체, Mental 정신, Martial(Combat) 무예(전투).
약어 표시(S, T, Ag, Ld, I, Al, WS, BS, Ac, Ini, Mv, Mo, W)는 힘, 강, 민, 통, 지, 경, 무, 사, 정, 주, 이, 기, 생.

## 5. 세계관 고유명사
City of the Damned 저주받은 자들의 도시 · the Empire 제국 · Sigmar 지그마 (Mighty Sigmar 전능하신 지그마) · Sigmarite 지그마 신자/지그마의 · Grand Theogonist (Gazulgrund) 대신관 (가줄그룬트) · Arch-Lector 대주교 · Shadowlord 그림자 군주 · the Pit 구덩이 · Realm of Chaos 카오스의 영역 · Khorne 코른 · Nurgle 너글 (Grandfather of Plagues 역병의 할아버지) · Tzeentch 젠취 (Lord of Change 변화의 군주) · Slaanesh 슬라네쉬 · Horned Rat / Horned One 뿔 달린 쥐 / 뿔 달린 분 · Clan Eshin 에신 씨족 · Clan Skryre(Skyre) 스카이어 씨족 · Clan Moulder 몰더 씨족 · Skavenblight 스케이븐블라이트 · Under-Empire 지하 제국 · Skavendom 스케이븐 세상 · Clanrat 클랜랫 · Warlock-Engineer 워프락 기술자 · Fylch (Sharptail) 필치 (샤프테일) · Murderlord Snikkit 살육군주 스니킷 · Nightlord 밤군주 · Guttermaster Vyll 시궁창대장 빌 · Killblade Thrat 킬블레이드 스랫 · Slavebreaker Hakkit 노예조련사 하킷 · Deathmaster 데스마스터 · Merga (Ottweiler) 메르가 (오트바일러) · Heinrich Elser 하인리히 엘저 · Anyier 아니에르 (High Augur 대예언자) · Magda 마그다 · Bertha Bestraufrung 베르타 베슈트라우프룽 · Sigmar's Seeress 지그마의 여예언자 · Vlad von Carstein 블라드 폰 카르슈타인 (Count Vlad 블라드 백작) · Mannfred 만프레트 · Neferata 네페라타 · Nagash 나가쉬 · Vanhel 반헬 · Nehekhara(n) 네헤카라(의) · Liche-priest 리치 사제 · dhar 다르 · Winds of Magic 마법의 바람 · Aethyr 에테르 · Sylvania 실바니아 · Drakenhof 드라켄호프 · Count Steinhardt 슈타인하르트 백작 · Count Gotthardt 고트하르트 백작 · Baron von Leitdorfer 폰 라이트도르퍼 남작 · Baroness Katherina 카테리나 남작부인 · Duke Schneidereit 슈나이더라이트 공작 · Reiker's Reavers 라이커의 약탈단 · Markgraf 변경백 · Luthor Wolfenbaum 루토르 볼펜바움 · Wilhelm Krieger 빌헬름 크리거 · Lothar von Diehl 로타르 폰 딜 · Kleinz 클라인츠 · Streicher 슈트라이허 · Palatine Drego 팔라틴 드레고 · Hoeller 회러 · Tcharfing 차르핑 · Brotherhood of Shadows 그림자 형제단 · Swords of Abolition 폐절의 검 · Hammer of Sigmar 지그마의 망치 · Order of the Silver Hammer 은망치 기사단 · Raven Guard 까마귀 근위대 · Prince Siegfried 지크프리트 대공 · Emperor Sigdan 황제 지그단 · Gorbad Ironclaw 고르바드 아이언클로 · Altdorf 알트도르프 · Bechafen 베카펜 · Marienburg 마리엔부르크 · Middenheim 미덴하임 · Reikland(er) 라이클란트(인) · Reik 라이크강 · River Stir 슈티르강 · Stirland 슈티를란트 · Ostermark 오스터마르크 · Wurtbad 부르트바트 · Wolfenburg 볼펜부르크 · Kurgan 쿠르간 · Norscan 노스카인 · Bretonnian 브레토니아인 · Kislev 키슬레프 · Ulric 울릭 · Morr 모르 (Garden of Morr 모르의 정원=묘지) · Verena 베레나 · Myrmidia 미르미디아 · Morrslieb 모어슬리프 · Twin-Tailed Comet 쌍꼬리 혜성 · Sisters of Sigmar's Mercy 지그마의 자비 자매회 · Vanheldenschlosse 반헬덴슐로세 · Cathedral 대성당 · Town Crier 포고꾼 · Deus Sigmar 데우스 지그마 · Amphitheatre 원형극장 · Poor Quarter 빈민 지구 · Black Pit 검은 구덩이
