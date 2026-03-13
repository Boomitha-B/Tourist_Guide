
import os
from bs4 import BeautifulSoup
import urllib.parse

print("Fixing broken image links...")

# Verified existing images (from your list_dir output)
# We map keywords in the broken filename/alt text to these valid backups
FALLBACKS = {
    "temple": "temple_thanjavur_new.jpg",
    "gopuram": "temple_thanjavur_new.jpg",
    "church": "Velankanni_Church-2.jpg",
    "fort": "Vellore_Fort.jpg",
    "hill": "hill_station.jpg",
    "falls": "Courtallam_Waterfalls.jpg",
    "water": "Courtallam_Waterfalls.jpg",
    "dam": "Bhavani_Sagar_Dam.jpg",
    "lake": "ooty_lake.jpg",
    "beach": "marina_beach.jpg",
    "default": "hero_banner.jpg"
}

html_files = [f for f in os.listdir(".") if f.endswith(".html")]

fixed_count = 0

for file in html_files:
    changed = False
    with open(file, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")
    
    for img in soup.find_all("img"):
        src = img.get("src")
        if not src:
            continue
            
        src_path = urllib.parse.unquote(src)
        
        # If file missing
        if not os.path.exists(src_path):
            # Determine fallback
            filename_lower = src_path.lower()
            alt_lower = img.get("alt", "").lower()
            
            new_src = "images/" + FALLBACKS["default"]
            
            # Smart matching
            for key, val in FALLBACKS.items():
                if key in filename_lower or key in alt_lower:
                    new_src = "images/" + val
                    break
            
            print(f"[{file}] Replacing missing {src} -> {new_src}")
            img["src"] = new_src
            changed = True
            fixed_count += 1
            
    if changed:
        with open(file, "w", encoding="utf-8") as f:
            f.write(str(soup.prettify(formatter="html")))

print(f"Fixed {fixed_count} broken images.")
