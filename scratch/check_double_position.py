import os
import bs4

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"
html_files = [f for f in os.listdir(workspace_dir) if f.endswith('.html')]

for html_file in html_files:
    file_path = os.path.join(workspace_dir, html_file)
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    soup = bs4.BeautifulSoup(content, 'html.parser')
    
    found = False
    for el in soup.find_all(class_=True):
        classes = el.get('class', [])
        if 'absolute' in classes and 'relative' in classes:
            print(f"File {html_file}: Element <{el.name}> has classes {classes}")
            found = True
