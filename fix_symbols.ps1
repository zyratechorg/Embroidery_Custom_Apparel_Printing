$files = @("about.html", "services.html", "services-details.html", "pricing.html", "home-2.html")
foreach ($file in $files) {
    $path = Join-Path "d:\June Websites\Embroidery & Custom Apparel Printing" $file
    $content = [System.IO.File]::ReadAllText($path, [System.Text.Encoding]::UTF8)
    if ($content -match "âœ”") {
        $content = $content.Replace("âœ”", "✔")
        [System.IO.File]::WriteAllText($path, $content, (New-Object System.Text.UTF8Encoding($False)))
        Write-Host "Updated $path"
    }
}
