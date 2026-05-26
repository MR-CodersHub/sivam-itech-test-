import os
import bs4

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"

preload_mapping = {
    "index.html": "uploads/hero-factory.avif",
    "about.html": "uploads/about-hero-team_opt.webp",
    "automated-press-shop.html": "uploads/automate.avif",
    "careers.html": "uploads/careers.avif",
    "contact.html": "uploads/contact.avif",
    "continuous-improvement.html": "uploads/tech-tool_converted.avif",
    "error-proofing.html": "uploads/tech-tool_converted.avif",
    "inquire.html": "uploads/contact.avif",
    "lean-manufacturing.html": "uploads/hero-factory.avif",
    "machine-assembly.html": "uploads/collection-1.avif",
    "tech-tool-room.html": "uploads/collection-2.avif",
    "tooling-npd.html": "uploads/tech-tool_converted.avif"
}

print("Adding high-priority preloads for hero and slideshow images...")

for html_file, hero_image in preload_mapping.items():
    file_path = os.path.join(workspace_dir, html_file)
    if not os.path.exists(file_path):
        print(f"Skipping {html_file} (not found)")
        continue
        
    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()
        
    soup = bs4.BeautifulSoup(html_content, 'html.parser')
    head = soup.find('head')
    
    if not head:
        print(f"Warning: <head> not found in {html_file}")
        continue
        
    # Check if preload already exists
    already_preloaded = False
    for link in head.find_all('link'):
        if link.get('rel') == ['preload'] or link.get('rel') == 'preload':
            if link.get('href') == hero_image:
                already_preloaded = True
                break
                
    if already_preloaded:
        print(f"Hero image preload already present in {html_file}")
        continue
        
    # Create preload tag
    preload_tag = soup.new_tag('link')
    preload_tag['rel'] = 'preload'
    preload_tag['href'] = hero_image
    preload_tag['as'] = 'image'
    preload_tag['fetchpriority'] = 'high'
    
    # Insert at the beginning of <head>
    head.insert(0, preload_tag)
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(str(soup))
    print(f"Added LCP preload for {hero_image} in {html_file}")

print("\nDone! Hero image preloading configured.")
