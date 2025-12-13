$excel = New-Object -ComObject Excel.Application
$excel.Visible = $false
$excel.DisplayAlerts = $false
$wb = $excel.Workbooks.Open("$PWD\Anexo_boletim_fundos_investimento_novembro_valor_740056a6e0.xlsx", $null, $true)
$sh = $wb.Sheets.Item('Pág.11 - Rentabilidade por Tipo')
Write-Host "TIPO|MES|YTD"
for ($r=7; $r -le 55; $r++) {
  $t = $sh.Cells.Item($r,2).Text
  $m = $sh.Cells.Item($r,14).Text
  $y = $sh.Cells.Item($r,15).Text
  if ($t -and $t.Trim() -ne "") { Write-Host "$t|$m|$y" }
}
$wb.Close($false)
$excel.Quit()
