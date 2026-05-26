import os
import bs4

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"
html_files = [f for f in os.listdir(workspace_dir) if f.endswith('.html')]

print("Fixing double positioning classes in HTML files...")

modified_files = []

for html_file in html_files:
    file_path = os.path.join(workspace_dir, html_file)
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    soup = bs4.BeautifulSoup(content, 'html.parser')
    modified = False
    
    for el in soup.find_all(class_=True):
        classes = el.get('class', [])
        if 'absolute' in classes and 'relative' in classes:
            # Remove 'relative' to preserve 'absolute'
            new_classes = [c for c in classes if c != 'relative']
            el['class'] = new_classes
            print(f"[{html_file}] Removed 'relative' from element <{el.name}>. New classes: {new_classes}")
            modified = True
            
    if modified:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(str(soup))
        modified_files.append(html_file)

print(f"\nDone! Fixed double position classes in {len(modified_files)} files: {modified_files}")
