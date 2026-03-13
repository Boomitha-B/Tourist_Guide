
import os

# Base Template (derived from chennai.html)
TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{name} - {title} | TN Explorer</title>
    <link rel="stylesheet" href="css/style.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <style>
        .place-content-grid {{
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 4rem;
        }}
        .logistics-card {{
            background-color: var(--color-white);
            padding: 2rem;
            border-radius: var(--border-radius);
            box-shadow: var(--shadow-soft);
            position: sticky;
            top: 120px;
        }}
        .info-row {{
            display: flex;
            align-items: center;
            gap: 1rem;
            margin-bottom: 1.5rem;
            padding-bottom: 1rem;
            border-bottom: 1px solid #edf2f7;
        }}
        .info-row i {{
            color: var(--color-primary);
            font-size: 1.2rem;
            width: 25px;
        }}
        .image-gallery {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 1rem;
            margin: 3rem 0;
        }}
        .image-gallery img {{
            border-radius: var(--border-radius);
            height: 250px;
            width: 100%;
            object-fit: cover;
        }}
        .nearby-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1.5rem;
            margin-top: 2rem;
        }}
        .nearby-card img {{
            height: 150px;
            width: 100%;
            object-fit: cover;
            border-radius: var(--border-radius);
        }}
    </style>
</head>
<body>
    <header>
        <div class="container">
            <nav>
                <div class="logo"><i class="fas fa-dharmachakra"></i> TN EXPLORER</div>
                <ul class="nav-links">
                    <li><a href="index.html">Home</a></li>
                    <li><a href="explore.html">Explore</a></li>
                    <li><a href="districts.html">Districts</a></li>
                    <li><a href="culture.html">Culture</a></li>
                    <li><a href="itinerary.html">Logistics</a></li>
                </ul>
            </nav>
        </div>
    </header>

    <main>
        <section class="page-hero"
            style="background-image: linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5)), url('images/{image_hero}');">
            <div class="container">
                <span class="badge" style="background: white;">{region} Region</span>
                <h1>{name}</h1>
                <p>{tagline}</p>
            </div>
        </section>

        <section class="section">
            <div class="container">
                <div class="place-content-grid">
                    <div class="place-description">
                        <h2>Overview</h2>
                        <p>{description}</p>
                        
                        <div class="image-gallery">
                            <img src="images/{image_1}" alt="{name} Highlight 1">
                            <img src="images/{image_2}" alt="{name} Highlight 2">
                        </div>

                        <h2>Unique Highlights</h2>
                        <p>{highlights_text}</p>

                        <div class="nearby-section">
                            <h3>Major Spots</h3>
                            <div class="nearby-grid">
                                {nearby_cards}
                            </div>
                        </div>
                    </div>

                    <div class="place-sidebar">
                        <div class="logistics-card">
                            <h3>District Info</h3>
                            <div class="info-row">
                                <i class="fas fa-map-marker-alt"></i>
                                <div>
                                    <h5>Region</h5>
                                    <p>{region}</p>
                                </div>
                            </div>
                            <div class="info-row">
                                <i class="fas fa-temperature-high"></i>
                                <div>
                                    <h5>Climate</h5>
                                    <p>Tropical / Moderate</p>
                                </div>
                            </div>
                            <div class="info-row">
                                <i class="fas fa-calendar-alt"></i>
                                <div>
                                    <h5>Best Season</h5>
                                    <p>October - March</p>
                                </div>
                            </div>
                            <button class="btn btn-primary" style="width: 100%;">View on Map</button>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>

    <footer>
        <div class="container">
            <div class="footer-bottom">
                <p>&copy; 2026 Tamil Nadu Tourism Explorer. All rights reserved.</p>
            </div>
        </div>
    </footer>
</body>
</html>"""

# Data Map
districts = [
    # North
    {
        "name": "Kanchipuram", "region": "Northern", "title": "City of Thousand Temples",
        "tagline": "The Golden City of Temples and Silk.",
        "description": "Kanchipuram is one of the seven Moksha-puris (sacred cities) of India. Famous for its magnificent Dravidian temples and the exquisite Kanchipuram silk sarees, woven by skilled artisans for generations.",
        "highlights_text": "Home to the Kailasanathar Temple, Ekambareswarar Temple, and Varadharaja Perumal Temple. The town is a living museum of Pallava art.",
        "wiki_image_hero": "Kailasanathar_Temple.jpg",
        "wiki_image_1": "Kailasanathar_Temple,_Kanchipuram.jpeg",
        "wiki_image_2": "Ekambareswarar_Temple.jpg",
        "spots": ["Kailasanathar Temple", "Silk Weaving Centers", "Ekambareswarar Temple"]
    },
    {
        "name": "Vellore", "region": "Northern", "title": "The Fort City",
        "tagline": "A historic blend of dynasties and medical excellence.",
        "description": "Vellore is historically significant for the Vellore Fort, which houses a temple, a mosque, and a church. It is also famous for the Christian Medical College and the Golden Temple at Sripuram.",
        "highlights_text": "The 16th-century Vellore Fort is one of the best examples of military architecture in South India. The Sripuram Golden Temple is covered in real gold foil.",
        "wiki_image_hero": "Vellore_Fort.jpg",
        "wiki_image_1": "Vellore_Fort_-_Moat.jpg", 
        "wiki_image_2": "Vellore_Golden_Temple.jpg", # Need to check if this exists or generic
        "spots": ["Vellore Fort", "Golden Temple", "Jalakandeswarar Temple"]
    },
    {
        "name": "Tiruvannamalai", "region": "Northern", "title": "Spiritual Hub",
        "tagline": "Where God appears as a column of fire.",
        "description": "Home to the Annamalaiyar Temple, one of the Pancha Bhoota Stalas represents Fire (Agni). The town lies at the foot of the sacred Arunachala Hill.",
        "highlights_text": "The Karthigai Deepam festival attracts millions. The Gingee Fort, often called the 'Troy of the East', is nearby.",
        "wiki_image_hero": "Thiruvannamalai,_Arunachalesvara_Temple,_Annamalaiyar_Temple,_Panoramic_view,_India.jpg",
        "wiki_image_1": "Annamalaiyar_Temple_(14).jpg",
        "wiki_image_2": "Arunachala_Hill.jpg",
        "spots": ["Annamalaiyar Temple", "Ramana Ashram", "Virupaksha Cave"]
    },
    {
        "name": "Tiruvallur", "region": "Northern", "title": "Land of Veeraraghava",
        "tagline": "A mix of ancient divinity and industrial growth.",
        "description": "Tiruvallur is known for the Veeraraghava Swamy Temple, one of the 108 Divya Desams. It also hosts the annual Pulicat Flamingo Festival.",
        "highlights_text": "The Veeraraghava Swamy Temple is dedicated to Lord Vishnu. Pulicat Lake is the second largest brackish water lagoon in India.",
        "wiki_image_hero": "Tiruvallur_Temple.jpg",
        "wiki_image_1": "Veeraraghava.jpg",
        "wiki_image_2": "Pulicat_Lake_Bird_Sanctuary.jpg",
        "spots": ["Veeraraghava Temple", "Pulicat Lake", "Poondi Reservoir"]
    },
    {
        "name": "Ranipet", "region": "Northern", "title": "Industrial Hub",
        "tagline": "The leather capital with a touch of history.",
        "description": "Ranipet is a modern industrial hub, particularly known for leather exports. It was built by the Nawab of Carnatic in honor of his wife.",
        "highlights_text": "While industrial, it is close to the Ratnagiri Murugan Temple and the historic Vellore region.",
        "wiki_image_hero": "Ratnagiri_Murugan_Temple.jpg", # Generic fallback likely needed
        "wiki_image_1": "Ratnagiri_Temple_Vellore.jpg",
        "wiki_image_2": "Leather_Industry_India.jpg", # Generic
        "spots": ["Ratnagiri Temple", "Mahendravadi", "Arcot Delhi Gate"]
    },
    {
        "name": "Tirupattur", "region": "Northern", "title": "Sandalwood City",
        "tagline": "Gateway to the Yelagiri Hills.",
        "description": "Tirupattur is known for its rich sandalwood reserves and the scenic Yelagiri Hills, a popular weekend getaway.",
        "highlights_text": "Yelagiri offers paragliding and trekking. The Jalagamparai Waterfalls are a scenic delight.",
        "wiki_image_hero": "Yelagiri_Hill.jpg",
        "wiki_image_1": "View_from_Yelagiri_Hills.jpg",
        "wiki_image_2": "Jalagamparai_Falls.jpg",
        "spots": ["Yelagiri Hills", "Jalagamparai Falls", "Vainu Bappu Observatory"]
    },
    {
        "name": "Chengalpattu", "region": "Northern", "title": "Gateway to Heritage",
        "tagline": "Home to the UNESCO-listed Mahabalipuram.",
        "description": "Chengalpattu district houses Mahabalipuram, known for its 7th-century rock-cut monuments. It is also a vital automobile hub.",
        "highlights_text": "Mahabalipuram's Shore Temple, Arjuna's Penance, and Five Rathas are world-famous heritage sites.",
        "wiki_image_hero": "Shore_Temple_@_MAHABALIPURAM.jpg",
        "wiki_image_1": "Mamallapuram,_Shore_Temple,_India.jpg",
        "wiki_image_2": "Arjuna's_Penance_Mahabalipuram.jpg",
        "spots": ["Shore Temple", "Five Rathas", "Vedanthangal Bird Sanctuary"]
    },
    # Central
    {
        "name": "Tiruchirappalli", "region": "Central", "title": "Rockfort City",
        "tagline": "A bustle of history atop a rock.",
        "description": "Trichy is famous for the Rockfort Temple perched atop a massive rock formation. It is also home to Srirangam, the largest functioning Hindu temple in the world.",
        "highlights_text": "The Rockfort offers panoramic views. Srirangam is a massive temple complex on an island in the Kaveri river.",
        "wiki_image_hero": "Rock_Fort_in_Trichy.png",
        "wiki_image_1": "Rockfort_,trichy.jpg",
        "wiki_image_2": "Srirangam_Temple_Gopuram.jpg",
        "spots": ["Rockfort Temple", "Srirangam", "Jambukeswarar Temple"]
    },
    {
        "name": "Nagapattinam", "region": "Central", "title": "Coastal Pilgrim",
        "tagline": "Harmony of faiths by the sea.",
        "description": "Nagapattinam is a coastal district famous for the Velankanni Church (Lourdes of the East) and the Nagore Dargah.",
        "highlights_text": "Velankanni attracts millions of pilgrims. The district was an important port of the Chola empire.",
        "wiki_image_hero": "Velankanni_Church-2.jpg",
        "wiki_image_1": "Basilica_of_Velankanni.jpg",
        "wiki_image_2": "Nagore_Dargah.jpg",
        "spots": ["Velankanni Church", "Nagore Dargah", "Poompuhar Beach"]
    },
    {
        "name": "Mayiladuthurai", "region": "Central", "title": "Peacock Town",
        "tagline": "Where Goddess Parvati worshipped as a peacock.",
        "description": "Carved out of Nagapattinam, this district is rich in temples, including the Mayuranathaswami Temple.",
        "highlights_text": "The Mayura Natyanjali festival is famous here. It is a major hub on the banks of the Kaveri.",
        "wiki_image_hero": "Mayuranathaswami_Temple_Gopuram.jpg", 
        "wiki_image_1": "Mayuranathaswami_Temple_Mayiladuthurai.jpg",
        "wiki_image_2": "Kaveri_River.jpg",
        "spots": ["Mayuranathaswami Temple", "Vaitheeswaran Koil", "Poompuhar"]
    },
    {
        "name": "Tiruvarur", "region": "Central", "title": "Chariot City",
        "tagline": "Home to the largest temple chariot in Asia.",
        "description": "Tiruvarur is famous for the Thyagaraja Temple and its massive chariot (Aazhi Ther). It is also the birthplace of the Trinity of Carnatic Music.",
        "highlights_text": "The Thyagaraja Temple is one of the largest in India. The annual chariot festival is a spectacle.",
        "wiki_image_hero": "Thyagaraja_Temple_Tiruvarur.jpg",
        "wiki_image_1": "Tiruvarur_Chariot.jpg",
        "wiki_image_2": "Kamalalayam_Tank.jpg",
        "spots": ["Thyagaraja Temple", "Muthupet Mangroves", "Koothanur Saraswathi Temple"]
    },
    {
        "name": "Pudukkottai", "region": "Central", "title": "Archaeological Treasure",
        "tagline": "A living museum of history.",
        "description": "Pudukkottai is known for the Sittannavasal Caves (Jain frescoes) and the Thirumayam Fort. It was a princely state.",
        "highlights_text": "Sittannavasal contains some of the oldest frescoes in South India. The district is dotted with cave temples.",
        "wiki_image_hero": "Sittannavasal_Cave.jpg",
        "wiki_image_1": "Thirumayam_Fort.jpg",
        "wiki_image_2": "Avudaiyarkoil.jpg",
        "spots": ["Sittannavasal Caves", "Thirumayam Fort", "Viralimalai"]
    },
    {
        "name": "Ariyalur", "region": "Central", "title": "Land of Fossils",
        "tagline": "Home to the Chola masterpiece Gangaikonda Cholapuram.",
        "description": "Ariyalur is famous for the UNESCO World Heritage site Gangaikonda Cholapuram and its rich limestone/fossil deposits.",
        "highlights_text": "Gangaikonda Cholapuram was the capital of the Cholas for 250 years. The temple rivals the Big Temple in Thanjavur.",
        "wiki_image_hero": "GangaiKonda_Cholapuram(Front_View).JPG",
        "wiki_image_1": "Gangaikonda_cholapuram.png",
        "wiki_image_2": "Ariyalur_Fossils.jpg",
        "spots": ["Gangaikonda Cholapuram", "Karaivetti Bird Sanctuary", "Thirumalapadi"]
    },
    {
        "name": "Perambalur", "region": "Central", "title": "Land of Golden Rock",
        "tagline": "Agricultural heartland with historic forts.",
        "description": "Perambalur is an agricultural district known for the Ranjankudi Fort and shallots cultivation.",
        "highlights_text": "Ranjankudi Fort is a 17th-century fortress. The Pachamalai Hills offer trekking opportunities.",
        "wiki_image_hero": "Ranjankudi_Fort-Perambalur_district-Tamil_Nadu.jpg",
        "wiki_image_1": "Ranjankudi_Fort_inside.JPG",
        "wiki_image_2": "Pachamalai_Hills.jpg",
        "spots": ["Ranjankudi Fort", "Siruvachur Mathura Kaliamman", "Pachamalai"]
    },
    {
        "name": "Cuddalore", "region": "Central", "title": "Port & Pilgrimage",
        "tagline": "From Silver Beach to Nataraja's Dance.",
        "description": "Cuddalore is famous for the Chidambaram Nataraja Temple and the Pitchavaram Mangrove Forest.",
        "highlights_text": "Chidambaram is the center of the universe for Shaivites. Pitchavaram is the second largest mangrove forest in the world.",
        "wiki_image_hero": "Chidambaram_Temple.jpg",
        "wiki_image_1": "Chidambaram_Nataraja_temple_tank.JPG",
        "wiki_image_2": "Pichavaram_Mangrove_Forest_Tamil_Nadu_India.jpg",
        "spots": ["Chidambaram Temple", "Silver Beach", "Pitchavaram Mangroves"]
    },
    {
        "name": "Viluppuram", "region": "Central", "title": "Land of Gingee",
        "tagline": "Home to the impregnable Gingee Fort.",
        "description": "Viluppuram hosts the majestic Gingee Fort, which the British called the 'Troy of the East'.",
        "highlights_text": "Gingee Fort spans three hills and is a marvel of military engineering. The district also has ancient Jain sites.",
        "wiki_image_hero": "Gingee_fort,Tamil_nadu,India.jpg",
        "wiki_image_1": "Gingee_Raja_Fort_Hill.jpg",
        "wiki_image_2": "Melmalayanur_Temple.jpg",
        "spots": ["Gingee Fort", "Melmalayanur", "Thirukovilur"]
    },
    {
        "name": "Kallakurichi", "region": "Central", "title": "Hills & Forests",
        "tagline": "Gateway to the Kalvarayan Hills.",
        "description": "Carved from Viluppuram, Kallakurichi is known for the Kalvarayan Hills and ancient temples.",
        "highlights_text": "The Kalvarayan Hills are part of the Eastern Ghats, offering waterfalls and trekking.",
        "wiki_image_hero": "Kalvarayan_hills.jpg",
        "wiki_image_1": "Kalrayan_Hills.jpg",
        "wiki_image_2": "Megam_Falls.jpg",
        "spots": ["Kalvarayan Hills", "Megam Falls", "Thirukkoilur"]
    },
    {
        "name": "Coimbatore", "region": "Western", "title": "Manchester of South India",
        "tagline": "Textiles, Engineering, and the Adiyogi Shiva.",
        "description": "Coimbatore is a major industrial hub and the gateway to Ooty. It is famous for the massive Adiyogi Shiva statue.",
        "highlights_text": "Adi Yogi Shiva stands 112 feet tall. The Marudamalai Temple is a popular hilltop shrine.",
        "wiki_image_hero": "Adiyogi_Shiva_Coimbatore.jpg", 
        "wiki_image_1": "Adiyogi_Shiva.jpg",
        "wiki_image_2": "Marudamalai.jpg",
        "spots": ["Adiyogi Shiva", "Marudamalai Temple", "Monkey Falls"]
    },
    {
        "name": "Salem", "region": "Western", "title": "Mango City",
        "tagline": "Steel, Sago, and the Yercaud Hills.",
        "description": "Salem is known for its steel plant and delicious mangoes. It sits at the foot of the Yercaud hills.",
        "highlights_text": "Yercaud is a charming hill station with a lake and forests. Mettur Dam is one of the largest in India.",
        "wiki_image_hero": "Yercaud_Lake.jpg",
        "wiki_image_1": "Yercaud_Lake_Boat_House.jpg",
        "wiki_image_2": "Mettur_Dam.jpg",
        "spots": ["Yercaud", "Mettur Dam", "Kottai Mariamman Temple"]
    },
    {
        "name": "Erode", "region": "Western", "title": "Turmeric City",
        "tagline": "Textiles and the confluence of rivers.",
        "description": "Erode is a major textile and turmeric producer. It lies on the banks of the Kaveri and Bhavani rivers.",
        "highlights_text": "Bhavani Sagar Dam is a major earthen dam. Kodumudi Magudeswarar Temple is a famous pilgrimage site.",
        "wiki_image_hero": "Bhavani_Sagar_Dam.jpg",
        "wiki_image_1": "Bhavani_Kooduthurai.jpg",
        "wiki_image_2": "Kodumudi_Temple.jpg",
        "spots": ["Bhavani Sagar Dam", "Kodumudi Temple", "Chennimalai"]
    },
    {
        "name": "Tiruppur", "region": "Western", "title": "Knitwear Capital",
        "tagline": "The textile powerhouse of India.",
        "description": "Tiruppur exports knitwear globally. It is also home to the Amaravathi Dam and Crocodile Park.",
        "highlights_text": "The Amaravathi Dam is a scenic spot with a significant crocodile population. Thirumurthy Hills offers nature walks.",
        "wiki_image_hero": "Amaravathi_Dam_Udumalpet.jpg",
        "wiki_image_1": "Amaravathi_Dam_View.jpg",
        "wiki_image_2": "Thirumurthy_Dam.jpg",
        "spots": ["Amaravathi Dam", "Thirumurthy Falls", "Avinashi Temple"]
    },
    {
        "name": "Karur", "region": "Western", "title": "Home Textile Hub",
        "tagline": "Ancient trade center on the Kaveri banks.",
        "description": "Karur is one of the oldest towns in Tamil Nadu, known for its home textiles and the Pasupatheeswarar Temple.",
        "highlights_text": "The Pasupatheeswarar Temple is a significant Shiva temple. Mayanur Barrage is a popular picnic spot.",
        "wiki_image_hero": "Pasupatheeswarar_Temple_Karur.jpg",
        "wiki_image_1": "Mayanur_Barrage.jpg",
        "wiki_image_2": "Amaravathi_River.jpg",
        "spots": ["Pasupatheeswarar Temple", "Mayanur Barrage", "Nerur"]
    },
    {
        "name": "Namakkal", "region": "Western", "title": "Egg City",
        "tagline": "Forts, Temples, and Poultry.",
        "description": "Namakkal is famous for its Anjaneyar Temple with a massive idol and the Namakkal Fort atop a single rock.",
        "highlights_text": "The Anjaneyar statue is 18 feet tall carved from a single stone. The Kolli Hills nearby are known for the Agaya Gangai falls.",
        "wiki_image_hero": "Namakkal_Anjaneyar.jpg",
        "wiki_image_1": "Namakkal_Fort.jpg",
        "wiki_image_2": "Kolli_Hills_Agaya_Gangai.jpg",
        "spots": ["Namakkal Anjaneyar", "Namakkal Fort", "Kolli Hills"]
    },
    {
        "name": "Dharmapuri", "region": "Western", "title": "Land of Hogenakkal",
        "tagline": "The Niagara of India.",
        "description": "Dharmapuri is famous for the Hogenakkal Falls, where the Kaveri river drops through rocky canyons.",
        "highlights_text": "Hogenakkal offers coracle rides and medicinal baths. The district is also a major mango producer.",
        "wiki_image_hero": "Hogenakkal_Falls,Tamil_Nadu.jpg",
        "wiki_image_1": "Hogenakkal_Waterfalls_01.jpg",
        "wiki_image_2": "Hogenakkal_Coracle.jpg",
        "spots": ["Hogenakkal Falls", "Theerthamalai", "Adhiyamankottai"]
    },
    {
        "name": "Krishnagiri", "region": "Western", "title": "Mango Capital",
        "tagline": "Dams, Hills, and Mango Groves.",
        "description": "Krishnagiri connects Tamil Nadu with Bangalore. It is famous for the Krishnagiri Dam and vast mango orchards.",
        "highlights_text": "The KRP Dam is a major tourist spot with parks. Rayakottai is a historic hill fort.",
        "wiki_image_hero": "Krishnagiri_Dam_View.jpg", # Placeholder name
        "wiki_image_1": "Krishnagiri_Dam_Park.jpg",
        "wiki_image_2": "Rayakottai_Fort.jpg",
        "spots": ["Krishnagiri Dam", "Rayakottai Fort", "Thally"]
    },
    {
        "name": "Dindigul", "region": "Southern", "title": "City of Locks",
        "tagline": "Gateway to Kodaikanal.",
        "description": "Dindigul is famous for its locks, biryani, and the rock fort. It is the district capital for Kodaikanal.",
        "highlights_text": "Kodaikanal, the Princess of Hill Stations, is in this district. The Dindigul Rock Fort is a historic marvel.",
        "wiki_image_hero": "Kodaikanal_Lake,_Tamil_Nadu,_India.jpg",
        "wiki_image_1": "Dindigul_Fort.jpg",
        "wiki_image_2": "Pillar_Rocks_Kodaikanal.jpg",
        "spots": ["Kodaikanal", "Dindigul Fort", "Sirumalai"]
    },
    {
        "name": "Ramanathapuram", "region": "Southern", "title": "Holy Island",
        "tagline": "Pilgrimage to Rameswaram.",
        "description": "Ramanathapuram houses Rameswaram, one of the Char Dham pilgrimage sites. It is connected by the Pamban Bridge.",
        "highlights_text": "Ramanathaswamy Temple has the longest corridor in the world. Dhanushkodi is the 'Ghost Town' at the tip of India.",
        "wiki_image_hero": "Pamban_road_&_rail_bridge.JPG",
        "wiki_image_1": "Ramanathaswamy_Temple_Corridor.jpg",
        "wiki_image_2": "Dhanushkodi_beach_1.jpg",
        "spots": ["Rameswaram", "Dhanushkodi", "Pamban Bridge"]
    },
    {
        "name": "Tirunelveli", "region": "Southern", "title": "Halwa City",
        "tagline": "Thamirabarani river and Nellaiappar Temple.",
        "description": "Tirunelveli is an ancient city known for the Nellaiappar Temple and its unique wheat halwa.",
        "highlights_text": "The Nellaiappar Temple is a massive complex devoted to Lord Shiva. The district is irrigated by the Thamirabarani.",
        "wiki_image_hero": "Nellaiappar_Temple.jpg",
        "wiki_image_1": "Nellaiappar_Temple_Gopuram.jpg",
        "wiki_image_2": "Manimuthar_Falls.jpg",
        "spots": ["Nellaiappar Temple", "Manimuthar", "Papanasam"]
    },
    {
        "name": "Thoothukudi", "region": "Southern", "title": "Pearl City",
        "tagline": "Salt, Pearls, and the Sea.",
        "description": "Thoothukudi is a major port and salt producer. It is home to the Thiruchendur Murugan Temple on the seashore.",
        "highlights_text": "Thiruchendur is one of the Arupadaiveedu (six abodes) of Murugan. The district has a long coastline.",
        "wiki_image_hero": "Tiruchendur_murugan_temple.jpg",
        "wiki_image_1": "Thiruchendur_Sea_View.jpg",
        "wiki_image_2": "Pearl_City_Beach.jpg",
        "spots": ["Thiruchendur Temple", "Hare Island", "Our Lady of Snows Basilica"]
    },
    {
        "name": "Sivaganga", "region": "Southern", "title": "Chettinad Heritage",
        "tagline": "Mansions, Cuisine, and History.",
        "description": "Sivaganga is the heart of the Chettinad region, famous for its palatial mansions and spicy cuisine.",
        "highlights_text": "Karaikudi offers a glimpse into the opulent Chettiar lifestyle. The Pillayarpatti Vinayagar Temple is ancient/rock-cut.",
        "wiki_image_hero": "Chettinad_palace_in_Karaikudi.jpg",
        "wiki_image_1": "Chettinad_Mansion_Interior.jpg",
        "wiki_image_2": "Pillayarpatti_Temple.jpg",
        "spots": ["Chettinad Palace", "Pillayarpatti", "Vettangudi Bird Sanctuary"]
    },
    {
        "name": "Virudhunagar", "region": "Southern", "title": "Land of Andal",
        "tagline": "Temple towers and industrious people.",
        "description": "Virudhunagar is known for the Srivilliputhur Andal Temple, whose gopuram is the emblem of the Tamil Nadu government.",
        "highlights_text": "Srivilliputhur is the birthplace of Andal. The district is also a hub for printing and fireworks.",
        "wiki_image_hero": "Srivilliputhur_Andal_temple_(1).jpg",
        "wiki_image_1": "Srivilliputhur_Gopuram.jpg",
        "wiki_image_2": "Ayyanar_Falls.jpg",
        "spots": ["Srivilliputhur", "Ayyanar Falls", "Sathur"]
    },
    {
        "name": "Theni", "region": "Southern", "title": "Nature's Gift",
        "tagline": "Cardamom, tea, and waterfalls.",
        "description": "Theni is a scenic district nestled in the Western Ghats. It supplies the state with cardamom, grapes, and cotton.",
        "highlights_text": "Vaigai Dam is a major reservoir. Meghamalai (High Wavy Mountains) is a beautiful hill station.",
        "wiki_image_hero": "Vaigai_Dam.jpg",
        "wiki_image_1": "Meghamalai.jpg",
        "wiki_image_2": "Suruli_Falls.jpg",
        "spots": ["Vaigai Dam", "Meghamalai", "Suruli Falls"]
    },
    {
        "name": "Tenkasi", "region": "Southern", "title": "Spa of South",
        "tagline": "Waterfalls and healing breezes.",
        "description": "Tenkasi is famous for the Courtallam waterfalls, known for their medicinal properties. It is recently carved out of Tirunelveli.",
        "highlights_text": "Courtallam has nine waterfalls. The Kasi Viswanathar Temple gives the town its name.",
        "wiki_image_hero": "Courtallam_Waterfalls.jpg",
        "wiki_image_1": "Courtallam_Main_Falls.JPG",
        "wiki_image_2": "Tenkasi_Temple_Gopuram.jpg",
        "spots": ["Courtallam", "Kasi Viswanathar Temple", "Gundar Dam"]
    }
]

# Generate Pages
for d in districts:
    html = TEMPLATE.format(
        name=d["name"],
        region=d["region"],
        title=d["title"],
        tagline=d["tagline"],
        description=d["description"],
        highlights_text=d["highlights_text"],
        image_hero=d["wiki_image_hero"],
        image_1=d["wiki_image_1"],
        image_2=d["wiki_image_2"],
        nearby_cards="".join([f'<div class="nearby-card"><img src="images/{d["wiki_image_hero"]}" alt="{s}"><h4>{s}</h4></div>' for s in d["spots"]])
    )
    
    filename = d["name"].lower().replace(" ", "_") + ".html"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Generated {filename}")

# Generate PowerShell script for images
ps_script = '$baseUrl = "https://commons.wikimedia.org/wiki/Special:FilePath"\n'
ps_script += '$destDir = "c:\\Users\\pooja\\Downloads\\BINI Intern\\static websites\\Tourism guide - website 9\\images"\n'
ps_script += 'New-Item -ItemType Directory -Force -Path $destDir | Out-Null\n\n'
ps_script += 'function dl($url, $name) { try { Invoke-WebRequest -Uri "$baseUrl/$url" -OutFile (Join-Path $destDir $name) -UserAgent "Mozilla/5.0" -UseBasicParsing; Write-Host "Got $name" } catch { Write-Host "Failed $name" } }\n\n'

used_images = set()

for d in districts:
    for img_key in ["wiki_image_hero", "wiki_image_1", "wiki_image_2"]:
        img_name = d[img_key]
        if img_name not in used_images:
            # We assume the name in dict IS the wiki filename
            # We map it to itself locally
            ps_script += f'dl "{img_name}" "{img_name}"\n'
            used_images.add(img_name)

with open("download_district_images.ps1", "w", encoding="utf-8") as f:
    f.write(ps_script)

print("Generated download_district_images.ps1")
