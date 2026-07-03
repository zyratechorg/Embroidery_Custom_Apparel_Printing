import os

target_dir = r'd:\June Websites\Embroidery & Custom Apparel Printing'

for filename in os.listdir(target_dir):
    if filename.endswith('.html') and filename not in ['index.html', 'dashboard.html', 'dashboard_original.html']:
        filepath = os.path.join(target_dir, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        changed = False
        old_li = '          <li><a href=\"login.html\" class=\"btn btn-login\">Login</a></li>\n'
        if old_li in content:
            content = content.replace(old_li, '')
            changed = True
            
        old_hamburger = '        <button class=\"hamburger\" aria-label=\"Toggle Menu\" aria-expanded=\"false\">'
        new_hamburger = '        <a href=\"login.html\" class=\"btn btn-login\">Login</a>\n        <button class=\"hamburger\" aria-label=\"Toggle Menu\" aria-expanded=\"false\">'
        if new_hamburger not in content and old_hamburger in content:
            content = content.replace(old_hamburger, new_hamburger)
            changed = True
            
        if changed:
            print(f'Updating {filename}')
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
