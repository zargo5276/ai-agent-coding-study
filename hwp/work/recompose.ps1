param($src,$dst,$pdf)
$ErrorActionPreference='Stop'
$tokens = Get-Content -Encoding UTF8 'C:\Users\COMSW\Desktop\hwp\work\tokens.txt'
$hwp = New-Object -ComObject HWPFrame.HwpObject
try {
$hwp.XHwpWindows.Item(0).Visible = $false
$null=$hwp.Open($src,'HWP','forceopen:true')
$done=@{}; $n=0
foreach($tk in $tokens){
  $hwp.MovePos(2,0,0) | Out-Null
  for($i=0;$i -lt 15;$i++){
    $act=$hwp.CreateAction('RepeatFind'); $set=$act.CreateSet(); $act.GetDefault($set)
    $set.SetItem('FindString',$tk); $set.SetItem('Direction',0); $set.SetItem('IgnoreMessage',1); $set.SetItem('FindRegExp',0)
    if(-not $act.Execute($set)){break}
    $ps=$hwp.GetPosBySet(); $k="$($ps.Item('List')):$($ps.Item('Para'))"
    if($done.ContainsKey("$tk|$k")){break}; $done["$tk|$k"]=1
    $hwp.HAction.Run('Cancel')|Out-Null; $hwp.HAction.Run('MoveParaEnd')|Out-Null
    $a2=$hwp.CreateAction('InsertText'); $s2=$a2.CreateSet(); $a2.GetDefault($s2); $s2.SetItem('Text',' '); $null=$a2.Execute($s2)
    $hwp.HAction.Run('DeleteBack')|Out-Null; $n++
    $null=$hwp.SetPosBySet($ps)
  } }
"recomposed: $n pages=$($hwp.PageCount)"
$null=$hwp.SaveAs($dst,'HWP','')
if($pdf){ $null=$hwp.SaveAs($pdf,'PDF','') }
} finally { $hwp.Clear(1); $hwp.Quit() }
