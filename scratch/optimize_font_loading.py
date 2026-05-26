import os

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"

# Step 1: Remove @import from style.css
css_path = os.path.join(workspace_dir, "assets", "css", "style.css")
with open(css_path, "r", encoding="utf-8") as f:
    css_content = f.read()

import_line = "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=Playfair+Display:wght@400;700&family=Roboto+Condensed:wght@700&display=swap');"
if import_line in css_content:
    css_content = css_content.replace(import_line, "")
    css_content = css_content.lstrip()
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css_content)
    print("Removed @import from style.css")
else:
    import_line_double = '@import url("https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=Playfair+Display:wght@400;700&family=Roboto+Condensed:wght@700&display=swap");'
    if import_line_double in css_content:
        css_content = css_content.replace(import_line_double, "")
        css_content = css_content.lstrip()
        with open(css_path, "w", encoding="utf-8") as f:
            f.write(css_content)
        print("Removed @import from style.css")
    else:
        print("Warning: @import not found in style.css, might be already removed or customized.")

# Step 2: Update all HTML files
html_files = [f for f in os.listdir(workspace_dir) if f.endswith('.html')]
font_link_tag = '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=Playfair+Display:wght@400;700&family=Roboto+Condensed:wght@700&display=swap" rel="stylesheet">'
preconnect_target = '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'

updated_files = 0

for html_file in html_files:
    file_path = os.path.join(workspace_dir, html_file)
    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()
        
    if font_link_tag in html_content:
        print(f"Font link already present in {html_file}")
        continue
        
    if preconnect_target in html_content:
        html_content = html_content.replace(preconnect_target, preconnect_target + "\n    " + font_link_tag)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"Added font link to {html_file}")
        updated_files += 1
    else:
        if "</head>" in html_content:
            html_content = html_content.replace("</head>", "    " + font_link_tag + "\n</head>")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(html_content)
            print(f"Added font link (before </head>) to {html_file}")
            updated_files += 1
        else:
            print(f"Warning: head/preconnect tags not found in {html_file}")

print(f"\nDone! Added font links to {updated_files} HTML files.")
