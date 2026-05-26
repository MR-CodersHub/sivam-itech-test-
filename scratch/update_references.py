import os

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"
converted_mapping = {
    "bajaj_logo.png": "bajaj_logo.webp",
    "brakes_india_logo.png": "brakes_india_logo.webp",
    "coil_feeder_v3.png": "coil_feeder_v3.webp",
    "dual_soft_stamping_press.png": "dual_soft_stamping_press.webp",
    "first_engineering_logo.png": "first_engineering_logo.webp",
    "honda-logo.png": "honda-logo.webp",
    "hyundai_logo.png": "hyundai_logo.webp",
    "jcbl_marrel_logo.png": "jcbl_marrel_logo.webp",
    "maruti_suzuki_logo.png": "maruti_suzuki_logo.webp",
    "rane_logo.png": "rane_logo.webp",
    "royal_enfield_logo.png": "royal_enfield_logo.webp",
    "stamping_press_v3.png": "stamping_press_v3.webp",
    "suzuki_logo.png": "suzuki_logo.webp",
    "tata_motors_logo.png": "tata_motors_logo.webp",
    "tradelink-logo.png": "tradelink-logo.webp",
    "tvs_logo.png": "tvs_logo.webp",
    "ucal_logo.png": "ucal_logo.webp",
    "vespa_logo.png": "vespa_logo.webp"
}

files = os.listdir(workspace_dir)
html_files = [f for f in files if f.endswith('.html')]

print("Scanning and updating image references in HTML files...")

updated_count = 0

for html_file in html_files:
    file_path = os.path.join(workspace_dir, html_file)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    replaced_details = []
    
    for old_img, new_img in converted_mapping.items():
        # Match both standard and quoted formats
        target = f"uploads/{old_img}"
        if target in content:
            content = content.replace(target, f"uploads/{new_img}")
            replaced_details.append(f"{old_img} -> {new_img}")
            
    if replaced_details:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        updated_count += 1
        print(f"Updated {html_file}:")
        for detail in replaced_details:
            print(f"  {detail}")

print(f"\nDone! Updated {updated_count} HTML files.")
