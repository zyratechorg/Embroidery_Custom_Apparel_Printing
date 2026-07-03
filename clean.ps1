$c = Get-Content 'dashboard.html' -Raw -Encoding UTF8
$c = $c -replace '[^\x00-\x7F]+', ''
$bads = @("dY'<", "dY`"^", "dY'3", "dY`,", "dYss", "dY _", "dY'_", "dY`"?", "dY`"  ", "dY", "sT,?", "o%,?", "dYs", "dYOY", "?O", "?`"")
foreach($b in $bads) {
    $c = $c.Replace($b, '')
}
Set-Content 'dashboard.html' -Value $c -Encoding UTF8
