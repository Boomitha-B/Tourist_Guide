
import os
from bs4 import BeautifulSoup
import random

print("Fixing repetitive images in district pages...")

files = [f for f in os.listdir(".") if f.endswith(".html") and f not in ["index.html", "explore.html", "districts.html", "culture.html", "itinerary.html", "contact.html", "coming-soon.html"]]

for filename in files:
    with open(filename, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")
    
    # 1. Collect available unique images on the page
    available_images = []
    
    # Hero image (extract from inline style)
    hero = soup.find("section", class_="page-hero")
    if hero and "style" in hero.attrs:
        style = hero["style"]
        if "url('" in style:
            img_url = style.split("url('")[1].split("')")[0]
            available_images.append(img_url)
            
    # Gallery images
    gallery = soup.find("div", class_="image-gallery")
    if gallery:
        for img in gallery.find_all("img"):
            if img.get("src"):
                available_images.append(img["src"])
    
    # Remove duplicates and ensure we have something
    available_images = list(set(available_images))
    
    if not available_images:
        print(f"Skipping {filename}: No images found to rotate.")
        continue
        
    # 2. Update Nearby Cards
    nearby_grid = soup.find("div", class_="nearby-grid")
    if nearby_grid:
        cards = nearby_grid.find_all("div", class_="nearby-card")
        for i, card in enumerate(cards):
            img = card.find("img")
            if img:
                # Cycle through available images
                new_src = available_images[i % len(available_images)]
                img["src"] = new_src
                # print(f"  - Card {i+1}: Set to {new_src}")

    # 3. Verify Map Button (Double Check)
    map_btn = soup.find("a", string="View on Map") # We changed it to <a> tag in previous step
    if not map_btn:
             # Fallback if previous script missed it or it was <button>
            old_btn = soup.find("button", string="View on Map") or soup.find("button", string="View City Map")
            if old_btn:
                district_name = filename.replace(".html", "").replace("_", " ").title()
                map_url = f"https://www.google.com/maps/search/?api=1&query={district_name}+District+Tamil+Nadu"
                new_link = soup.new_tag("a", href=map_url, target="_blank", **{"class": "btn btn-primary"})
                new_link.string = "View on Map"
                new_link["style"] = "width: 100%; display: block; text-align: center; text-decoration: none;"
                old_btn.replace_with(new_link)
                print(f"  - Fixed map button fallback in {filename}")

    with open(filename, "w", encoding="utf-8") as f:
        f.write(str(soup.prettify(formatter="html")))
    
    # print(f"Fixed {filename}")

print("All pages processed.")
