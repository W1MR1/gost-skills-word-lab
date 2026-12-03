#requires -Version 7.0
param([string]$Python = "python")
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot
$script = Join-Path $root 'artifact-template-madi-word-styles/scripts/styles.py'
$tempDir = Join-Path ([IO.Path]::GetTempPath()) ("gost-word-test-" + [guid]::NewGuid().ToString("N"))
$null = New-Item -ItemType Directory -Path $tempDir
$inputDoc = Join-Path $tempDir 'initial.docx'
& $Python $script new $inputDoc --toc
if ($LASTEXITCODE -ne 0) { throw "Не удалось создать DOCX." }
$word = New-Object -ComObject Word.Application
try {
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $word.AutomationSecurity = 3
    $doc = $word.Documents.Open($inputDoc)
    if ($doc.TablesOfContents.Count -ne 1) { throw "Word не обнаружил поле TOC." }
    $roles = [ordered]@{
        "Первый раздел"="Раздел"; "Подраздел"="Раздел 1.2"; "Пункт"="Раздел 1.3.1";
        "Температура"="Таблица номер"; "Схема измерений"="Рисунок номер"; "Второй раздел"="Раздел"
    }
    $doc.Paragraphs.Last.Range.Text = ($roles.Keys -join [char]13)
    foreach ($p in $doc.Paragraphs) {
        $s = $p.Range.Text.Trim()
        if ($roles.Contains($s)) { $p.Range.Style = $doc.Styles.Item($roles[$s]) }
    }
    function Check-Labels($file) {
        $expected = @{
            "Первый раздел"="1."; "Подраздел"="1.1."; "Пункт"="1.1.1.";
            "Второй раздел"="2."; "Температура"="Таблица 1 –"; "Схема измерений"="Рисунок 1 –"
        }
        foreach ($p in $file.Paragraphs) {
            $s = $p.Range.Text.Trim()
            if ($expected.ContainsKey($s)) {
                $label = (($p.Range.ListFormat.ListString -replace '\s+',' ').Trim())
                if ($label -ne $expected[$s]) { throw "Номер $s = '$label'." }
                $expected.Remove($s)
            }
        }
        if ($expected.Count) { throw "Пропали абзацы примера." }
    }
    Check-Labels $doc
    $doc.TablesOfContents.Item(1).Update()
    $doc.Repaginate()
    $toc = $doc.TablesOfContents.Item(1)
    if ($toc.Range.Hyperlinks.Count -ne 4) { throw "Ожидались четыре ссылки оглавления." }
    foreach ($p in $doc.Paragraphs) {
        if ($p.Range.Text.Trim() -eq "Второй раздел") {
            $rng = $p.Range.Duplicate
            $rng.MoveEnd(1,-1) | Out-Null
            $rng.Text = "Изменённый раздел"
            break
        }
    }
    $toc.Update()
    if ($toc.Range.Text -notmatch 'Изменённый раздел' -or $toc.Range.Text -match 'Второй раздел') {
        throw "Оглавление не обновило название."
    }
    $dest = Join-Path $tempDir 'checked.docx'
    $doc.SaveAs2($dest,16)
    $doc.Close(0)
    $doc = $word.Documents.Open($dest,$false,$true)
    if ($doc.TablesOfContents.Item(1).Range.Hyperlinks.Count -ne 4) { throw "После открытия изменились ссылки." }
    $doc.Close(0)
    Write-Output "Word $($word.Version): оглавление обновилось, четыре ссылки, метки разделов и подписей совпали."
} finally {
    if ($null -ne $doc) { try { $doc.Close(0) } catch {} }
    $word.Quit(0)
    # This directory and its two known files were created solely by this test.
    foreach ($name in 'initial.docx','checked.docx') {
        $item = Join-Path $tempDir $name
        if (Test-Path -LiteralPath $item) { Remove-Item -LiteralPath $item -ErrorAction SilentlyContinue }
    }
    if ((Get-ChildItem -LiteralPath $tempDir -Force | Measure-Object).Count -eq 0) { Remove-Item -LiteralPath $tempDir }
}
