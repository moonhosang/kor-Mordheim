# 시험용 복사본: 큰 파일은 하드링크, 고칠 파일과 기록 파일은 진짜 복사
$g='D:\SteamLibrary\steamapps\common\mordheim'; $t='D:\MordTest'
$own='resources.assets','Assembly-CSharp.dll','output_log.txt','combat.log','en.txt','steam_appid.txt'
Get-ChildItem $g -Recurse -File | Where-Object { $_.Extension -ne '.pdb' -and $_.FullName -notlike '*OST*' } | ForEach-Object {
  $d=$t+$_.FullName.Substring($g.Length); $p=Split-Path $d; if(!(Test-Path -LiteralPath $p)){New-Item -ItemType Directory -Force $p|Out-Null}
  if($own -contains $_.Name){ if($_.Name -ne 'resources.assets'){Copy-Item -LiteralPath $_.FullName $d} } elseif(!(Test-Path -LiteralPath $d)){ New-Item -ItemType HardLink -Path $d -Target $_.FullName | Out-Null } }
