$file = "services.html"
$content = [System.IO.File]::ReadAllText($file)

$svg1 = @"
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 22V12M12 12c2.5 0 4-1.5 4-4s-1.5-4-4-4-4 1.5-4 4 1.5 4 4 4z"></path>
                <circle cx="12" cy="8" r="1"></circle>
              </svg>
"@

$svg2 = @"
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path>
              </svg>
"@

$svg3 = @"
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="12" r="10"></circle>
                <circle cx="12" cy="12" r="3"></circle>
              </svg>
"@

$svg4 = @"
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                stroke-linecap="round" stroke-linejoin="round">
                <polygon
                  points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2">
                </polygon>
              </svg>
"@

$content = $content.Replace($svg1.Replace("`r`n", "`n"), '              <img src="assets/images/thread_icon.png" alt="Thread Icon" style="width: 24px; height: 24px;">')
$content = $content.Replace($svg2.Replace("`r`n", "`n"), '              <img src="assets/images/ink_icon.png" alt="Ink Icon" style="width: 24px; height: 24px;">')
$content = $content.Replace($svg3.Replace("`r`n", "`n"), '              <img src="assets/images/placement_icon.png" alt="Placement Icon" style="width: 24px; height: 24px;">')
$content = $content.Replace($svg4.Replace("`r`n", "`n"), '              <img src="assets/images/finishes_icon.png" alt="Finishes Icon" style="width: 24px; height: 24px;">')

[System.IO.File]::WriteAllText($file, $content, [System.Text.Encoding]::UTF8)
