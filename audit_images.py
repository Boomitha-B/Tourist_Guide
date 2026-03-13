
import os
from bs4 import BeautifulSoup
import urllib.parse

print("Auditing website for broken image links...")

# Get list of HTML files
html_files = [f for f in os.listdir(".") if f.endswith(".html")]
images_dir = "images"

missing_report = {}
total_broken = 0

for file in html_files:
    with open(file, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")
    
    broken_in_file = []
    
    for img in soup.find_all("img"):
        src = img.get("src")
        if not src:
            continue
            
        # Handle relative paths properly
        # Assuming simple structure where images are in 'images/' subdirectory relative to html
        
        # Decode URL encoding (e.g. %20 -> space)
        src_path = urllib.parse.unquote(src)
        
        # Check existence
        if not os.path.exists(src_path):
            broken_in_file.append(src)
            
    if broken_in_file:
        missing_report[file] = broken_in_file
        total_broken += len(broken_in_file)

# Report results
print(f"Audit Complete. Found {total_broken} broken image references in {len(missing_report)} files.")

if total_broken > 0:
    print("\nMissing Files Details:")
    for file, missing in missing_report.items():
        print(f"\n{file}:")
        for m in missing:
            print(f"  - {m}")
else:
    print("No broken images found!")
