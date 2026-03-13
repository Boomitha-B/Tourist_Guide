
import os
from bs4 import BeautifulSoup

# Specific Image Mapping (verified from successful downloads)
district_images = {
    "Chennai": "marina_beach.jpg",
    "Kanchipuram": "Kailasanathar_Temple,_Kanchipuram.jpeg",
    "Vellore": "Vellore_Fort.jpg",
    "Tiruvannamalai": "Thiruvannamalai,_Arunachalesvara_Temple,_Annamalaiyar_Temple,_Panoramic_view,_India.jpg",
    "Tiruvallur": "Tiruvallur_Temple.jpg",
    "Ranipet": "Vellore_Fort.jpg", # Fallback verified
    "Tirupattur": "Yelagiri_Hill.jpg",
    "Chengalpattu": "Mamallapuram,_Shore_Temple,_India.jpg",
    "Tiruchirappalli": "Rockfort_,trichy.jpg",
    "Nagapattinam": "Velankanni_Church-2.jpg",
    "Mayiladuthurai": "Mayuranathaswami_Temple_Mayiladuthurai.jpg",
    "Tiruvarur": "Tiruvarur_Chariot.jpg",
    "Pudukkottai": "Sittannavasal_Cave.jpg",
    "Ariyalur": "GangaiKonda_Cholapuram(Front_View).JPG",
    "Perambalur": "Ranjankudi_Fort-Perambalur_district-Tamil_Nadu.jpg",
    "Cuddalore": "Chidambaram_Temple.jpg",
    "Viluppuram": "Gingee_fort,Tamil_nadu,India.jpg",
    "Kallakurichi": "Kalvarayan_hills.jpg",
    "Nilgiris": "ooty_lake.jpg",
    "Coimbatore": "Adiyogi_Shiva.jpg",
    "Salem": "Yercaud_Lake.jpg",
    "Erode": "Bhavani_Sagar_Dam.jpg",
    "Tiruppur": "Amaravathi_Dam_View.jpg",
    "Karur": "Pasupatheeswarar_Temple_Karur.jpg",
    "Namakkal": "Namakkal_Anjaneyar.jpg",
    "Dharmapuri": "Hogenakkal_Waterfalls_01.jpg",
    "Krishnagiri": "Krishnagiri_Dam_Park.jpg",
    "Madurai": "meenakshi_temple.jpg",
    "Kanyakumari": "vivekananda_rock.jpg",
    "Dindigul": "Dindigul_Fort.jpg",
    "Ramanathapuram": "Pamban_road_&_rail_bridge.JPG",
    "Tirunelveli": "Nellaiappar_Temple.jpg",
    "Thoothukudi": "Tiruchendur_murugan_temple.jpg",
    "Sivaganga": "Chettinad_palace_in_Karaikudi.jpg",
    "Virudhunagar": "Srivilliputhur_Andal_temple_(1).jpg",
    "Theni": "Vaigai_Dam.jpg",
    "Tenkasi": "Courtallam_Waterfalls.jpg" 
}

# 1. Update districts.html
print("Updating districts.html...")
with open("districts.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f.read(), "html.parser")

cards = soup.find_all("div", class_="district-card")
for card in cards:
    h3 = card.find("h3")
    if h3:
        name = h3.text.strip()
        img_tag = card.find("img")
        if img_tag and name in district_images:
            # Check if image actually exists to avoid broken images
            img_filename = district_images[name]
            if os.path.exists(os.path.join("images", img_filename)):
                img_tag["src"] = f"images/{img_filename}"
                print(f"Updated image for {name} -> {img_filename}")
            else:
                print(f"Warning: Image {img_filename} not found for {name}")

with open("districts.html", "w", encoding="utf-8") as f:
    f.write(str(soup.prettify(formatter="html")))

# 2. Fix "View on Map" in all district HTML files
print("\nUpdating District Pages (Map Buttons)...")
files = [f for f in os.listdir(".") if f.endswith(".html") and f not in ["index.html", "explore.html", "districts.html", "culture.html", "itinerary.html", "contact.html", "coming-soon.html"]]

for file in files:
    with open(file, "r", encoding="utf-8") as f:
        page_content = f.read()
    
    soup = BeautifulSoup(page_content, "html.parser")
    
    # Find the map button
    map_btn = soup.find("button", string="View City Map")
    if not map_btn:
        map_btn = soup.find("button", string="View on Map")
    
    if map_btn:
        # Create a new a tag
        district_name = file.replace(".html", "").replace("_", " ").title()
        map_url = f"https://www.google.com/maps/search/?api=1&query={district_name}+District+Tamil+Nadu"
        
        new_link = soup.new_tag("a", href=map_url, target="_blank", **{"class": "btn btn-primary"})
        new_link.string = "View on Map"
        new_link["style"] = "width: 100%; display: block; text-align: center; text-decoration: none;"
        
        map_btn.replace_with(new_link)
        
        with open(file, "w", encoding="utf-8") as f:
            f.write(str(soup.prettify(formatter="html")))
        print(f"Fixed map button in {file}")

print("Done.")
