import os

file_path = 'services.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix login button
content = content.replace('<li><a href="login.html" class="btn btn-login">Login</a></li>\n        </ul>\n      </nav>\n      <div class="navbar-controls">', '</ul>\n      </nav>\n      <div class="navbar-controls">\n        <a href="login.html" class="btn btn-login">Login</a>')

# Replace SVG for Thread Selections
svg_thread = '''<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 22V12M12 12c2.5 0 4-1.5 4-4s-1.5-4-4-4-4 1.5-4 4 1.5 4 4 4z"></path>
                <circle cx="12" cy="8" r="1"></circle>
              </svg>'''
img_thread = '<img src="assets/images/icon_thread.png" alt="Thread Icon" style="width: 24px; height: 24px; object-fit: contain;">'
content = content.replace(svg_thread, img_thread)

# Replace SVG for Ink Materials
svg_ink = '''<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path>
              </svg>'''
img_ink = '<img src="assets/images/icon_ink.png" alt="Ink Icon" style="width: 24px; height: 24px; object-fit: contain;">'
content = content.replace(svg_ink, img_ink)

# Replace SVG for Placement Options
svg_placement = '''<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="12" r="10"></circle>
                <circle cx="12" cy="12" r="3"></circle>
              </svg>'''
img_placement = '<img src="assets/images/icon_placement.png" alt="Placement Icon" style="width: 24px; height: 24px; object-fit: contain;">'
content = content.replace(svg_placement, img_placement)

# Replace SVG for Special Finishes
svg_finishes = '''<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
                stroke-linecap="round" stroke-linejoin="round">
                <polygon
                  points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2">
                </polygon>
              </svg>'''
img_finishes = '<img src="assets/images/icon_finishes.png" alt="Finishes Icon" style="width: 24px; height: 24px; object-fit: contain;">'
content = content.replace(svg_finishes, img_finishes)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Replacement complete.")
