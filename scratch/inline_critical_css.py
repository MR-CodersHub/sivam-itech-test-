import os
import bs4

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"
html_files = [f for f in os.listdir(workspace_dir) if f.endswith('.html')]

critical_css = """
:root {
    --brand-orange: #EB690A;
    --brand-dark: #1A1A1A;
    --whatsapp-green: #25D366;
}
html { background-color: #ffffff; }
body {
    font-family: 'Inter', sans-serif;
    scroll-behavior: smooth;
    background: transparent;
}
h1, h2, h3, .brand-font {
    font-family: 'Roboto Condensed', sans-serif;
    text-transform: uppercase;
    letter-spacing: -0.02em;
}
* { box-sizing: border-box; }
html, body {
    overflow-x: hidden !important;
    position: relative;
    max-width: 100vw;
    margin: 0; padding: 0; width: 100%;
}
.glass-nav {
    background: transparent;
    transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
    height: 140px; display: flex; align-items: center; border-bottom: 1px solid transparent;
}
.glass-nav.scrolled {
    height: 100px; background: rgba(255, 255, 255, 0.98);
    backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px);
    border-bottom: 1px solid rgba(0, 0, 0, 0.05);
}
.nav-container {
    max-width: 1400px; margin: 0 auto; padding: 0 2rem; width: 100%;
    display: flex; justify-content: space-between; align-items: center; position: relative;
}
.nav-pill-wrapper { display: flex; align-items: center; gap: 0.5rem; transition: all 0.5s ease; }
.glass-nav.scrolled .nav-pill-wrapper { background: transparent; box-shadow: none; }
.glass-nav img {
    display: block; flex-shrink: 0; height: 112px; width: auto; object-fit: contain;
    margin: 5px 0; transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
}
.glass-nav.scrolled img { height: 80px; }
::selection { background-color: var(--brand-orange); color: #1A1A1A; -webkit-text-fill-color: #1A1A1A; }
::-moz-selection { background-color: var(--brand-orange); color: #1A1A1A; }
.text-brand-orange { color: var(--brand-orange); }
.bg-brand-orange { background-color: var(--brand-orange); }
"""

print("Inlining critical CSS and deferring non-critical CSS in all HTML files...")

for html_file in html_files:
    file_path = os.path.join(workspace_dir, html_file)
    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()
        
    soup = bs4.BeautifulSoup(html_content, 'html.parser')
    head = soup.find('head')
    
    if not head:
        continue
        
    # Find style.min.css link
    css_link = head.find('link', href='assets/css/style.min.css')
    if css_link:
        # Create critical style tag
        critical_style = soup.new_tag('style')
        critical_style.string = critical_css
        
        # Create deferred link tag
        async_link = soup.new_tag('link')
        async_link['rel'] = 'stylesheet'
        async_link['href'] = 'assets/css/style.min.css'
        async_link['media'] = 'print'
        async_link['onload'] = "this.media='all'"
        
        # Create noscript tag
        noscript_tag = soup.new_tag('noscript')
        fallback_link = soup.new_tag('link')
        fallback_link['rel'] = 'stylesheet'
        fallback_link['href'] = 'assets/css/style.min.css'
        noscript_tag.append(fallback_link)
        
        # Replace original link
        css_link.replace_with(critical_style)
        head.append(async_link)
        head.append(noscript_tag)
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(str(soup))
        print(f"Inlined and deferred CSS in {html_file}")

print("\nDone! Finished CSS loading optimizations.")
