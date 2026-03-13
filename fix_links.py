
from bs4 import BeautifulSoup
import os

# Read the file
with open("districts.html", "r", encoding="utf-8") as f:
    content = f.read()

soup = BeautifulSoup(content, "html.parser")

# Find all district cards
cards = soup.find_all("div", class_="district-card")

for card in cards:
    # Find the district name
    h3 = card.find("h3")
    if h3:
        name = h3.text.strip()
        # Generate filename
        filename = name.lower().replace(" ", "_") + ".html"
        
        # Exceptions if any (e.g. Tiruchirappalli might be diff if I named it Trichy, but I used full name in generation script)
        # My generation script used "Kanchipuram", "Vellore", "Tiruchirappalli", etc. 
        # So "Tiruchirappalli" -> "tiruchirappalli.html" (Correct)
        
        # Update the link
        link = card.find("a", class_="btn-text")
        if link:
            link["href"] = filename
            print(f"Fixed link for {name} -> {filename}")

# Persist changes
with open("districts.html", "w", encoding="utf-8") as f:
    f.write(str(soup.prettify(formatter="html"))) # formatting might change slightly but that's fine

print("All links fixed.")
