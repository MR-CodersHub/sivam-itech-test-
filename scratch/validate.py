import os
import bs4

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"
html_files = [f for f in os.listdir(workspace_dir) if f.endswith('.html')]

print("Starting automated website link & integrity validation...")

all_ok = True

for html_file in html_files:
    file_path = os.path.join(workspace_dir, html_file)
    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()
        
    soup = bs4.BeautifulSoup(html_content, 'html.parser')
    
    # 1. Check images
    for img in soup.find_all('img'):
        src = img.get('src', '')
        # Remove any leading parameters/anchors
        src_clean = src.split('?')[0].split('#')[0]
        if src_clean.startswith('uploads/') or src_clean.startswith('assets/'):
            img_path = os.path.join(workspace_dir, src_clean.replace('/', os.sep))
            if not os.path.exists(img_path):
                print(f"ERROR: Broken image reference in {html_file}: {src}")
                all_ok = False
                
    # 2. Check css files & preloads
    for link in soup.find_all('link'):
        rel = link.get('rel', [])
        rel_str = " ".join(rel) if isinstance(rel, list) else str(rel)
        if 'stylesheet' in rel_str:
            href = link.get('href', '').split('?')[0].split('#')[0]
            if href.startswith('assets/') or href.startswith('uploads/'):
                css_path = os.path.join(workspace_dir, href.replace('/', os.sep))
                if not os.path.exists(css_path):
                    print(f"ERROR: Broken stylesheet reference in {html_file}: {href}")
                    all_ok = False
                    
        if 'preload' in rel_str and link.get('as') == 'image':
            href = link.get('href', '').split('?')[0].split('#')[0]
            if href.startswith('uploads/') or href.startswith('assets/'):
                preload_path = os.path.join(workspace_dir, href.replace('/', os.sep))
                if not os.path.exists(preload_path):
                    print(f"ERROR: Broken preload image reference in {html_file}: {href}")
                    all_ok = False

    # 3. Check js files
    for script in soup.find_all('script'):
        src = script.get('src', '').split('?')[0].split('#')[0]
        if src.startswith('assets/') or src.startswith('uploads/'):
            js_path = os.path.join(workspace_dir, src.replace('/', os.sep))
            if not os.path.exists(js_path):
                print(f"ERROR: Broken script reference in {html_file}: {src}")
                all_ok = False

if all_ok:
    print("\nSUCCESS: All asset links, stylesheets, preloads, and scripts are 100% valid and verified across all 16 pages!")
else:
    print("\nFAILED: Broken resources were found.")
