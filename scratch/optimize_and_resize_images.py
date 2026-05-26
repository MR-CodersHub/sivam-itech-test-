import os
from PIL import Image

uploads_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech\uploads"
files = os.listdir(uploads_dir)

hero_banners = [
    'hero-factory.avif', 'sivam-bg-2_converted.avif', 'sivam-bg-3_converted.avif', 
    'sivam-bg-4_converted.avif', 'sivam-bg-5_converted.avif', 'global-reach_converted.avif', 
    'machine-assembly_converted.avif', 'about.avif', 'careers.avif', 'careers2.avif', 
    'careers-info.avif', 'contact.avif', 'teaching_converted.avif', 'tech-tool_converted.avif',
    'about-hero-team.jpg', 'about-hero-team_opt.webp'
]

partner_logos = [
    'bajaj_logo.png', 'bajaj_logo.webp', 'brakes_india_logo.png', 'brakes_india_logo.webp',
    'first_engineering_logo.png', 'first_engineering_logo.webp', 'honda-logo.png', 'honda-logo.webp',
    'hyundai_logo.png', 'hyundai_logo.webp', 'jcbl_marrel_logo.png', 'jcbl_marrel_logo.webp',
    'maruti_suzuki_logo.png', 'maruti_suzuki_logo.webp', 'rane_logo.png', 'rane_logo.webp',
    'royal_enfield_logo.png', 'royal_enfield_logo.webp', 'suzuki_logo.png', 'suzuki_logo.webp',
    'tata_motors_logo.png', 'tata_motors_logo.webp', 'tvs_logo.png', 'tvs_logo.webp',
    'ucal_logo.png', 'ucal_logo.webp', 'vespa_logo.png', 'vespa_logo.webp', 'tradelink-logo.png',
    'tradelink-logo.webp'
]

# Create output directories if needed
print("Beginning Advanced Image Optimization and Resizing...")

savings = 0
converted_count = 0

# Get scaling resampler
try:
    resample_method = Image.Resampling.LANCZOS
except AttributeError:
    resample_method = Image.LANCZOS

for file in files:
    if file == 'favicon.png':
        continue
        
    ext = os.path.splitext(file)[1].lower()
    if ext not in ['.png', '.jpg', '.jpeg', '.webp', '.avif']:
        continue
        
    src_path = os.path.join(uploads_dir, file)
    
    # We will generate WebP versions
    base_name = os.path.splitext(file)[0]
    # Remove any extra suffix
    if base_name.endswith('_converted') or base_name.endswith('_opt'):
        clean_base = base_name.replace('_converted', '').replace('_opt', '')
    else:
        clean_base = base_name
        
    dest_name = clean_base + ".webp"
    dest_path = os.path.join(uploads_dir, dest_name)
    
    # Check category
    is_hero = file in hero_banners
    is_logo = file in partner_logos
    
    # Set target max dimensions
    if is_hero:
        max_dim = 1920
        quality = 80
    elif is_logo:
        max_dim = 200
        quality = 85
    else:
        # Standard content/card image
        max_dim = 800
        quality = 80
        
    try:
        old_size = os.path.getsize(src_path)
        img = Image.open(src_path)
        w, h = img.size
        
        # Determine if resizing is needed
        if max(w, h) > max_dim:
            if w > h:
                new_w = max_dim
                new_h = int(h * (max_dim / w))
            else:
                new_h = max_dim
                new_w = int(w * (max_dim / h))
            img_resized = img.resize((new_w, new_h), resample=resample_method)
            img_resized.save(dest_path, 'WEBP', quality=quality)
            new_size = os.path.getsize(dest_path)
            print(f"Resized & Optimized Hero/Content: {file} ({w}x{h}) -> {dest_name} ({new_w}x{new_h})")
        else:
            img.save(dest_path, 'WEBP', quality=quality)
            new_size = os.path.getsize(dest_path)
            print(f"Optimized inline: {file} ({w}x{h}) -> {dest_name}")
            
        print(f"  Size: {old_size / 1024:.1f} KB -> {new_size / 1024:.1f} KB | Saved: {(old_size - new_size) / 1024:.1f} KB")
        savings += (old_size - new_size)
        converted_count += 1
        
        # If it's a standard content image (not logo and not hero), we ALSO generate multi-res copies (400w)
        # for srcset support!
        if not is_hero and not is_logo and max(w, h) > 400:
            dest_400_name = clean_base + "-400.webp"
            dest_400_path = os.path.join(uploads_dir, dest_400_name)
            
            if w > h:
                new_w_400 = 400
                new_h_400 = int(h * (400 / w))
            else:
                new_h_400 = 400
                new_w_400 = int(w * (400 / h))
            img_400 = img.resize((new_w_400, new_h_400), resample=resample_method)
            img_400.save(dest_400_path, 'WEBP', quality=quality)
            print(f"  Generated responsive 400w asset: {dest_400_name} ({new_w_400}x{new_h_400})")
            
            # We also generate the 800w version as filename-800.webp if it wasn't downscaled to 800w already,
            # or if it was, we save the optimized copy as filename-800.webp for clear referencing!
            dest_800_name = clean_base + "-800.webp"
            dest_800_path = os.path.join(uploads_dir, dest_800_name)
            
            # Simply duplicate/copy dest_path to dest_800_path to make html generation simpler
            if os.path.exists(dest_path):
                img_800 = Image.open(dest_path)
                img_800.save(dest_800_path, 'WEBP', quality=quality)
                print(f"  Generated responsive 800w asset: {dest_800_name}")
                
    except Exception as e:
        print(f"Error processing {file}: {e}")

print(f"\nOptimization Finished! Total files processed: {converted_count}")
print(f"Total space saved: {savings / 1024 / 1024:.2f} MB")
