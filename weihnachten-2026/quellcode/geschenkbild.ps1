param([string]$Destination)
Add-Type -AssemblyName System.Drawing
$b = [Drawing.Bitmap]::new(600,600)
$g = [Drawing.Graphics]::FromImage($b)
$g.SmoothingMode = 'AntiAlias'
$g.TextRenderingHint = 'AntiAliasGridFit'
function Brush($hex) { [Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($hex)) }
function Font($name,$size,$style='Regular') { [Drawing.Font]::new($name,$size,[Drawing.FontStyle]$style,[Drawing.GraphicsUnit]::Pixel) }
$ink=Brush '#172e36'
$gold=Brush '#af822e'
$g.Clear([Drawing.ColorTranslator]::FromHtml('#f8f6ef'))
$g.TranslateTransform(82,91)
$g.ScaleTransform(6.8,6.8)
$icon=[Drawing.Pen]::new($gold,1.15)
$icon.LineJoin='Round'
$box=[Drawing.Drawing2D.GraphicsPath]::new()
function Rounded($x,$y,$w,$h,$r) { $s=[Drawing.Drawing2D.GraphicsPath]::new(); $d=2*$r; $s.AddArc($x,$y,$d,$d,180,90); $s.AddArc(($x+$w-$d),$y,$d,$d,270,90); $s.AddArc(($x+$w-$d),($y+$h-$d),$d,$d,0,90); $s.AddArc($x,($y+$h-$d),$d,$d,90,90); $s.CloseFigure(); $g.DrawPath($icon,$s); $s.Dispose() }
Rounded 10 25 44 31 3
$g.FillRectangle((Brush '#f8f6ef'),7,19,50,10)
Rounded 7 19 50 10 2
$g.DrawLine($icon,32,19,32,56)
$g.DrawBezier($icon,32,19,8,20,13,0,24,8)
$g.DrawBezier($icon,24,8,29,11,32,19,32,19)
$g.DrawBezier($icon,32,19,56,20,51,0,40,8)
$g.DrawBezier($icon,40,8,35,11,32,19,32,19)
$b.Save($Destination,[Drawing.Imaging.ImageFormat]::Jpeg)
$g.Dispose()
$b.Dispose()
