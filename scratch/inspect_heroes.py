import os
import bs4

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"
html_files = [f for f in os.listdir(workspace_dir) if f.endswith('.html')]

print("Inspecting hero sections in all HTML files...")

for html_file in html_files:
    file_path = os.path.join(workspace_dir, html_file)
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    soup = bs4.BeautifulSoup(content, 'html.parser')
    
    # Hero sections are usually the first <section> or have relative + h-[60vh] / h-[85vh]
    sections = soup.find_all('section')
    for i, sec in enumerate(sections[:2]):  # Usually first or second section
        classes = sec.get('class', [])
        classes_str = " ".join(classes) if isinstance(classes, list) else str(classes)
        if 'h-[' in classes_str or 'bg-cover' in classes_str or 'relative' in classes_str:
            print(f"[{html_file}] Section {i}: class='{classes_str}'")
            # Look for background container / overlay inside this section
            imgs = sec.find_all('img')
            overlays = []
            for d in sec.find_all('div'):
                dc = d.get('class', [])
                dc_str = " ".join(dc) if isinstance(dc, list) else str(dc)
                if 'bg-black' in dc_str or 'overlay' in dc_str or 'bg-gradient' in dc_str:
                    overlays.append(dc_str)
            print(f"  Images: {[img.get('src') for img in imgs]}")
            print(f"  Overlays: {overlays}")
