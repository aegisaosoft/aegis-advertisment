# Windows OCR over a list of images: one TSV line per text line -> path, text, "x,y,w,h" of every word.
#   powershell -File ocr_find.ps1 list.txt out.tsv
param([string]$list, [string]$out)
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$null = [Windows.Graphics.Imaging.BitmapDecoder, Windows.Graphics, ContentType = WindowsRuntime]
$null = [Windows.Globalization.Language, Windows.Globalization, ContentType = WindowsRuntime]
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Wait-Op($op, $type) { $t = $asTask.MakeGenericMethod($type).Invoke($null, @($op)); $t.Wait(); $t.Result }
$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage((New-Object Windows.Globalization.Language 'en-US'))
$w = New-Object System.IO.StreamWriter($out, $false, (New-Object System.Text.UTF8Encoding $false))
foreach ($p in [System.IO.File]::ReadAllLines($list)) {
  try {
    $f = Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync($p.Replace('/', '\'))) ([Windows.Storage.StorageFile])
    $s = Wait-Op ($f.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
    $d = Wait-Op ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($s)) ([Windows.Graphics.Imaging.BitmapDecoder])
    $b = Wait-Op ($d.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
    $r = Wait-Op ($engine.RecognizeAsync($b)) ([Windows.Media.Ocr.OcrResult])
    foreach ($l in $r.Lines) { $w.WriteLine($p + "`t" + $l.Text + "`t" + (($l.Words | ForEach-Object { $q = $_.BoundingRect; '{0},{1},{2},{3}' -f [int]$q.X, [int]$q.Y, [int]$q.Width, [int]$q.Height }) -join ' ')) }
    $s.Dispose()
  } catch { $w.WriteLine($p + "`tOCR-FAILED " + $_.Exception.Message + "`t") }
}
$w.Close()
