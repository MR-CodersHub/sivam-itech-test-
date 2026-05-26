import os

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"

# 1. Update about.html
about_path = os.path.join(workspace_dir, "about.html")
if os.path.exists(about_path):
    with open(about_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Replace overlay with z-indexed version
    content = content.replace(
        '<div class="absolute inset-0 bg-black/40"></div>',
        '<div class="absolute inset-0 bg-black/50 z-10"></div>'
    )
    # Ensure text container has z-20 to sit above z-10 overlay
    content = content.replace(
        '<div class="relative z-10 max-w-7xl mx-auto px-6 w-full text-center">',
        '<div class="relative z-20 max-w-7xl mx-auto px-6 w-full text-center">'
    )
    
    with open(about_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated about.html readability.")

# 2. Update contact.html
contact_path = os.path.join(workspace_dir, "contact.html")
if os.path.exists(contact_path):
    with open(contact_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    # Remove section level opacity
    content = content.replace(
        '<section class="py-[60px] md:py-[80px] lg:py-[100px] relative h-[60vh] flex items-center overflow-hidden bg-black opacity-70">',
        '<section class="py-[60px] md:py-[80px] lg:py-[100px] relative h-[60vh] flex items-center overflow-hidden bg-black">'
    )
    # Inject z-indexed dark overlay
    content = content.replace(
        '<div class="w-full h-full bg-cover bg-center opacity-80"><img alt="Optimized Background Banners" class="absolute inset-0 w-full h-full object-cover select-none pointer-events-none z-0" decoding="async" loading="lazy" src="uploads/contact.webp"/>\n</div>',
        '<div class="w-full h-full bg-cover bg-center opacity-80"><img alt="Optimized Background Banners" class="absolute inset-0 w-full h-full object-cover select-none pointer-events-none z-0" decoding="async" loading="lazy" src="uploads/contact.webp"/><div class="absolute inset-0 bg-black/50 z-10"></div>\n</div>'
    )
    # Wrap text container in z-20
    content = content.replace(
        '<div class="relative z-10 max-w-7xl mx-auto px-6 w-full text-center">',
        '<div class="relative z-20 max-w-7xl mx-auto px-6 w-full text-center">'
    )
    
    with open(contact_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated contact.html readability.")

# 3. Update careers.html
careers_path = os.path.join(workspace_dir, "careers.html")
if os.path.exists(careers_path):
    with open(careers_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    # Remove section level opacity
    content = content.replace(
        '<section class="py-[60px] md:py-[80px] lg:py-[100px] relative h-[60vh] flex items-center overflow-hidden bg-black opacity-70">',
        '<section class="py-[60px] md:py-[80px] lg:py-[100px] relative h-[60vh] flex items-center overflow-hidden bg-black">'
    )
    # Inject dark overlay inside slideshow container
    target_bg_2 = '<div class="absolute inset-0 bg-cover bg-center opacity-80 transition-opacity duration-1000 ease-in-out" id="bg-2">\n</div>'
    replacement_bg_2 = '<div class="absolute inset-0 bg-cover bg-center opacity-80 transition-opacity duration-1000 ease-in-out" id="bg-2">\n</div>\n<div class="absolute inset-0 bg-black/50 z-10"></div>'
    content = content.replace(target_bg_2, replacement_bg_2)
    
    # Wrap text container in z-20
    content = content.replace(
        '<div class="relative z-10 max-w-7xl mx-auto px-6 w-full text-center">',
        '<div class="relative z-20 max-w-7xl mx-auto px-6 w-full text-center">'
    )
    
    with open(careers_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated careers.html readability.")

print("\nReadability optimization complete.")
