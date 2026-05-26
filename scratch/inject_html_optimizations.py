import os
import re
import bs4

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"
html_files = [f for f in os.listdir(workspace_dir) if f.endswith('.html')]

# Assets that support multi-resolution srcset
srcset_assets = {
    "collection-1": "uploads/collection-1",
    "collection-2": "uploads/collection-2",
    "collection-3": "uploads/collection-3",
    "collection-4": "uploads/collection-4",
    "Mr-K-Vijaya-Kumar": "uploads/Mr-K-Vijaya-Kumar.png",
    "Mr-K-Ravi-Kumar": "uploads/Mr-K-Ravi-Kumar.png",
    "stamping_press_v3": "uploads/stamping_press_v3",
    "dual_soft_stamping_press": "uploads/dual_soft_stamping_press",
    "coil_feeder_v3": "uploads/coil_feeder_v3",
    "yra-rod": "uploads/yra-rod",
    "yra-rod-v2": "uploads/yra-rod-v2",
    "ertiga-brake-pad": "uploads/ertiga-brake-pad",
    "shift-brake-pad": "uploads/shift-brake-pad",
    "bolero-brake-pad": "uploads/bolero-brake-pad",
    "telco-brake-pad": "uploads/telco-brake-pad"
}

# Clean file path conversions
def clean_path(path):
    # e.g., uploads/tech-tool_converted.avif -> uploads/tech-tool.webp
    # e.g., uploads/about-hero-team_opt.webp -> uploads/about-hero-team.webp
    if not path:
        return path
        
    p = path.replace('_converted', '').replace('_opt', '').replace('.png.avif', '.webp')
    ext = os.path.splitext(p)[1].lower()
    if ext in ['.png', '.jpg', '.jpeg', '.avif', '.webp']:
        p = os.path.splitext(p)[0] + '.webp'
    return p

print("Processing HTML pages to inject responsive image markup...")

for html_file in html_files:
    file_path = os.path.join(workspace_dir, html_file)
    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()
        
    soup = bs4.BeautifulSoup(html_content, 'html.parser')
    
    # 1. Update <link rel="preload"> to point to WebP versions
    preloads = soup.find_all('link', rel='preload')
    for link in preloads:
        href = link.get('href', '')
        if href.startswith('uploads/') or href.startswith('assets/'):
            link['href'] = clean_path(href)
            
    # 2. Update normal <img> tags to WebP, add srcset and sizes where applicable
    imgs = soup.find_all('img')
    for img in imgs:
        src = img.get('src', '')
        if not src:
            continue
            
        cleaned_src = clean_path(src)
        img['src'] = cleaned_src
        
        # Check if this image qualifies for srcset
        # We search matching key from srcset_assets in the cleaned src
        matching_key = None
        for key in srcset_assets.keys():
            if key in cleaned_src:
                matching_key = key
                break
                
        if matching_key:
            # Inject srcset and sizes
            img['srcset'] = f"uploads/{matching_key}-400.webp 400w, uploads/{matching_key}-800.webp 800w"
            img['sizes'] = "(max-width: 640px) 100vw, 400px"
            
    # 3. Replace static Tailwind CSS bg-[url('...')] divs with absolute <img> elements
    divs = soup.find_all('div')
    for div in divs:
        classes = div.get('class', [])
        classes_str = " ".join(classes) if isinstance(classes, list) else str(classes)
        
        # Find bg-[url('...')] pattern
        match = re.search(r"bg-\[url\('([^']+)'\)\]", classes_str)
        if match:
            bg_url = match.group(1)
            cleaned_bg = clean_path(bg_url)
            
            # Remove the bg-[url(...)] class from this div
            new_classes = [c for c in classes if not c.startswith('bg-[url')]
            
            # Ensure container has relative positioning
            if 'relative' not in new_classes:
                new_classes.append('relative')
            div['class'] = new_classes
            
            # Create absolutely positioned high performance image element
            img_tag = soup.new_tag('img')
            img_tag['src'] = cleaned_bg
            img_tag['class'] = 'absolute inset-0 w-full h-full object-cover select-none pointer-events-none z-0'
            img_tag['alt'] = 'Optimized Background Banners'
            img_tag['decoding'] = 'async'
            
            # Banners are generally above the fold or LCP, let's keep loading eager, others lazy
            is_above_fold = 'hero' in html_file or 'home' in classes_str.lower() or 'hero' in classes_str.lower()
            if is_above_fold:
                img_tag['loading'] = 'eager'
                img_tag['fetchpriority'] = 'high'
            else:
                img_tag['loading'] = 'lazy'
                
            # Insert the image element at the very beginning of the div
            div.insert(0, img_tag)
            
        # 4. Handle inline background styles (like in index.html slideshow)
        style = div.get('style', '')
        if 'background-image' in style:
            # Replace avif/jpg/png with WebP
            style_webp = re.sub(r"url\('([^']+)'\)", lambda m: f"url('{clean_path(m.group(1))}')", style)
            div['style'] = style_webp
            
    # Save the updated BeautifulSoup structure
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(str(soup))
    print(f"Updated HTML references & injected optimizations in {html_file}")

print("\nDone! Finished HTML optimizations injection.")
