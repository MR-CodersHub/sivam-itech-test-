import os
import re

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"

def minify_css(css_content):
    # Remove block comments
    css = re.sub(r'/\*.*?\*/', '', css_content, flags=re.DOTALL)
    # Remove newlines and multiple spaces
    css = re.sub(r'\s+', ' ', css)
    # Remove spacing around syntax elements
    css = re.sub(r'\s*([\{\}:;,])\s*', r'\1', css)
    # Clean up trailing semicolons
    css = css.replace(';}', '}')
    return css.strip()

def minify_js(js_content):
    # Remove block comments
    js = re.sub(r'/\*.*?\*/', '', js_content, flags=re.DOTALL)
    
    # Remove single-line comments safely by checking line by line
    cleaned_lines = []
    for line in js.splitlines():
        # Match comments starting with // and not part of a URL (e.g., http://)
        # We look for // after whitespace or at start of line
        stripped_line = re.sub(r'^\s*//.*$', '', line) # Full line comments
        stripped_line = re.sub(r'\s+//(?![/]).*$', '', stripped_line) # Inline comments
        if stripped_line.strip():
            cleaned_lines.append(stripped_line)
            
    js = "\n".join(cleaned_lines)
    # Remove spacing around operators and punctuation where safe
    js = re.sub(r'\s*([=\{\}\[\]\(\),;:<>!\+\-\*\/])\s*', r'\1', js)
    # Remove extra blank lines
    js = re.sub(r'\n+', '\n', js)
    return js.strip()

# Minify CSS
css_path = os.path.join(workspace_dir, "assets", "css", "style.css")
min_css_path = os.path.join(workspace_dir, "assets", "css", "style.min.css")

if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as f:
        original_css = f.read()
    minified_css = minify_css(original_css)
    with open(min_css_path, "w", encoding="utf-8") as f:
        f.write(minified_css)
    print(f"Minified CSS style.css -> style.min.css")
    print(f"  Original size: {os.path.getsize(css_path) / 1024:.2f} KB | Minified size: {os.path.getsize(min_css_path) / 1024:.2f} KB")

# Minify JS
js_path = os.path.join(workspace_dir, "assets", "js", "main.js")
min_js_path = os.path.join(workspace_dir, "assets", "js", "main.min.js")

if os.path.exists(js_path):
    with open(js_path, "r", encoding="utf-8") as f:
        original_js = f.read()
    minified_js = minify_js(original_js)
    with open(min_js_path, "w", encoding="utf-8") as f:
        f.write(minified_js)
    print(f"Minified JS main.js -> main.min.js")
    print(f"  Original size: {os.path.getsize(js_path) / 1024:.2f} KB | Minified size: {os.path.getsize(min_js_path) / 1024:.2f} KB")

print("\nDone! Style and script minification finished.")
