import os
import bs4

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"
html_files = [f for f in os.listdir(workspace_dir) if f.endswith('.html')]

print("Updating HTML img tags with lazy loading and async decoding...")

for html_file in html_files:
    file_path = os.path.join(workspace_dir, html_file)
    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()
        
    soup = bs4.BeautifulSoup(html_content, 'html.parser')
    imgs = soup.find_all('img')
    
    updated = False
    
    for img in imgs:
        src = img.get('src', '')
        
        # Check parents to see if inside footer or nav
        is_footer = False
        parent = img.parent
        while parent:
            classes = parent.get('class', [])
            classes_str = " ".join(classes) if isinstance(classes, list) else str(classes)
            if parent.name == 'footer' or parent.get('id') == 'footer' or 'footer' in classes_str.lower():
                is_footer = True
                break
            parent = parent.parent
            
        is_nav = False
        parent = img.parent
        while parent:
            classes = parent.get('class', [])
            classes_str = " ".join(classes) if isinstance(classes, list) else str(classes)
            if parent.name == 'nav' or parent.get('id') == 'nav' or 'nav' in classes_str.lower():
                is_nav = True
                break
            parent = parent.parent
            
        # Add decoding="async"
        if img.get('decoding') != 'async':
            img['decoding'] = 'async'
            updated = True
            
        # Configuration of loading attribute
        # Header navigation logo -> Eager
        if is_nav and 'logo_opt' in src:
            if img.get('loading') != 'eager':
                img['loading'] = 'eager'
                updated = True
        else:
            # All other images -> Lazy
            if img.get('loading') != 'lazy':
                img['loading'] = 'lazy'
                updated = True
                
        # Clean up high fetchpriority from footer logos
        if is_footer and img.get('fetchpriority') == 'high':
            del img['fetchpriority']
            updated = True
            
    if updated:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(str(soup))
        print(f"Updated images in {html_file}")

print("\nDone! Finished lazy loading & async decoding optimization.")
