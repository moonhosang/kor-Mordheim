"""묶음 결과(work/raw) → 표기 통일, 화면 확인 뒤 고친 것 반영 → work/ko.tsv"""
import sys,re,json,os; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R+'/tools'); import qa
U={int(i):t for i,t in json.load(open(R+'/work/units.json',encoding='utf-8')).items()}; T,_=qa.load()
S=[('자발적 패주','자진 패주'),('흑마법사','흑마술사'),('시장 광장','장터 광장'),('마법놈','마법사놈'),('검은 앞발단','검은 앞발'),('어둠의 신들','암흑신들'),('어둠의 신','암흑신'),('죽여-베다','죽여-죽인다'),('죽여-베어','죽여-죽여'),('행동 바퀴','행동 원판'),('행동 원형 메뉴','행동 원판'),('총사기','사기 총량'),('봉분석','무덤돌'),
 ('<o>압박:','<o>제압:'),('<o>정확:','<o>정확함:'),('<o>흉포:','<o>흉포함:'),('<o>잔혹:','<o>잔혹함:'),('급료를 못','유지비를 못')]
F={575:lambda s:s.replace('주술사','흑마술사'),4564:'필요: {1} {0}',356:'필요: {1} {0}',1359:'고용 검객⏎(보기만)',2122:'{0}문양',2123:'{0}문양 :',2127:'{0}룬',2128:'{0}룬 :',2132:'<v>걸작</> {1}{0}',2134:'<b>상급</> {1}{0}'}
exec(open(R+'/work/fix.py',encoding='utf-8').read()) if os.path.exists(R+'/work/fix.py') else None
n=0
for i in T:
    s=T[i]
    for a,b in S: s=s.replace(a,b)
    if i in F: s=F[i](s) if callable(F[i]) else F[i]
    if 'ratkin' in U[i]: s=s.replace('쥐새끼','쥐족')
    s=re.sub(r' +(</>)(?=(?:은|는|이|가|을|를|의|에|로|으로|와|과|도|만|까지|점씩|에서|에게|이나|나|이며|입니다)(?:[ ,.)⏎<]|$))',r'\1',s)          # 색 글자와 조사 사이 빈칸
    s=re.sub(r'(?<=⟨\d⟩)%%','%',s) if '%%' in U[i] else s
    n+=s!=T[i]; T[i]=s
bad=[(i,[x for x in qa.check(U[i],T[i]) if '토큰' in x or '태그' in x or '글자' in x and '쓸' in x]) for i in T]; bad=[b for b in bad if b[1]]
print('고친 줄',n,'오류',bad[:10],'누락',len(set(U)-set(T)))
open(R+'/work/ko.tsv','w',encoding='utf-8',newline='\n').write(''.join(f'{i}\t{T[i]}\n' for i in sorted(T)))
