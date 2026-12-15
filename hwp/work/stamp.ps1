param($src,$dst,$pdf)
$ErrorActionPreference='Stop'
$cfg = Get-Content -Encoding UTF8 'C:\Users\COMSW\Desktop\hwp\work\stamps.json' -Raw | ConvertFrom-Json; $st=$cfg.items
$SZ=13.0  # mm
$hu=[int]($SZ*7200/25.4)
$hwp = New-Object -ComObject HWPFrame.HwpObject
try {
$hwp.XHwpWindows.Item(0).Visible = $false
$null=$hwp.Open($src,'HWP','forceopen:true')
$hwp.MovePos(2,0,0) | Out-Null
$i=0
foreach($s in $st){
  $act=$hwp.CreateAction('RepeatFind'); $set=$act.CreateSet(); $act.GetDefault($set)
  $set.SetItem('FindString',$cfg.find); $set.SetItem('Direction',0); $set.SetItem('IgnoreMessage',1)
  if(-not $act.Execute($set)){ throw "find failed at $i" }
  $hwp.HAction.Run('Cancel')|Out-Null
  $img=$s.img; if(-not (Test-Path -LiteralPath $img)){throw "no img $img"}
  $ctrl=$hwp.InsertPicture($img,$true,1,$false,$false,0,$SZ,$SZ)
  $p=$ctrl.Properties
  $p.SetItem('TreatAsChar',0); $p.SetItem('TextWrap',3); $p.SetItem('AllowOverlap',1); $p.SetItem('FlowWithText',0)
  $p.SetItem('VertRelTo',0); $p.SetItem('HorzRelTo',0)
  $p.SetItem('VertOffset',[int](($s.cy-4)*100 - $hu/2)); $p.SetItem('HorzOffset',[int]($s.cx*100 - $hu/2))
  $ctrl.Properties=$p
  $hwp.HAction.Run('Cancel')|Out-Null
  # continue searching after this occurrence
  $i++ }
"stamped $i pages=$($hwp.PageCount)"
$null=$hwp.SaveAs($dst,'HWP','')
if($pdf){ $null=$hwp.SaveAs($pdf,'PDF','') }
} finally { $hwp.Clear(1); $hwp.Quit() }
