############################################################
# Travel Recommendation Mini Expert System 2.0
# CSC 330: Intro to AI/ML
# Chloe Washington
############################################################


import csv    # We're storing the users answers in a CSV file for future analysis
import tkinter as tk
from tkinter import messagebox


def show_intro():
    """
    Display welcome message.
    Explain what the system does.
    Inform user they will answer 10 questions.
    """
    print("==========================================================")
    print("Welcome to our Travel Recommendation System!")
    print("==========================================================")
    print("This system will recommend a travel destination based on your preferences.")
    print("You will answer 10 questions.")
    print("At the end, we will give you a recommendation based on your preferences! \n")
def get_valid_input(prompt, options):
    """
    Display numbered options.
    Validate user input using a loop.
    Return selected value.
    """
    while True:
        print(prompt)

        # Displaying the optiones (numbered)
        for number, value in options.items():
            print(f"{number}. {value}")
        
        choice = input("Please enter the number of your choice: ")

        # Checking if the input is valid
        if choice in options:
            return options[choice]
        else:
            print("Invalid input, please enter the correct input. \n")

def collect_user_preferences():
    """
    Ask all 10 questions.
    Store responses in a dictionary.
    Return user_preferences.
    """

    user_preferences = {}

    # 1. Budget range
    budget_options = {
        "1": "low",
        "2": "medium",
        "3": "high"
    }
    user_preferences["budget"] = get_valid_input("\n 1) What is your budget range?", budget_options)

    
    # 2. Continent
    continent_options = {
        "1": "North America",
        "2": "South America",
        "3": "Europe",
        "4": "Asia",
        "5": "Africa",
    }
    user_preferences["continent"] = get_valid_input("\n 2) Which continent do you prefer?", continent_options)

    
    # 3. Language Comfort
    language_options = {
        "1": "English-speaking",
        "2": "Open to other languages"
    }
    user_preferences["language"] = get_valid_input("\n 3) Are you comfortable with non-English speaking countries?", language_options)

    
    # 4. Reason for travel
    reason_options = {
        "1": "Relaxing",
        "2": "Adventure",
        "3": "Culture/History"
    }
    user_preferences["reason"] = get_valid_input("\n 4) What is your main reason for traveling?", reason_options)

   
    # 5. Preferred Season
    season_options = {
        "1": "Summer",
        "2": "Fall",
        "3": "Winter",
        "4": "Spring"
    }
    user_preferences["season"] = get_valid_input("\n 5) What season do you want to travel in?", season_options)

    
    # 6. Temperature Preference
    temperature_options = {
        "1": "Hot",
        "2": "Warm/Mild",
        "3": "Cold"
    }
    user_preferences["temperature"] = get_valid_input("\n 6) What temperature do you prefer?", temperature_options)

    
    # 7. Preferred Landscape
    landscape_options = {
        "1": "Beach",
        "2": "Mountain",
        "3": "City",
        "4": "Rural"
    }
    user_preferences["landscape"] = get_valid_input("\n 7) What type of landscape do you prefer?", landscape_options)

    
    # 8. Modesty Preference
    modesty_options = {
        "1": "Open culture",
        "2": "More modest, strict culture"
    }
    user_preferences["modesty"] = get_valid_input("\n 8) Do you prefer open cultures or more modest, strict cultures?", modesty_options)
    

    # 9. Population Preference
    population_options = {
        "1": "Low population/isolated",
        "2": "High population/busy"
    }
    user_preferences["population"] = get_valid_input("\n 9) Do you prefer low population or busy cities?", population_options)

    
    # 10. Group Size (Collected but NOT used in the scoring)
    group_options = {
        "1": "Solo",
        "2": "Couple",
        "3": "Family/Friends"
    }
    user_preferences["group_size"] = get_valid_input("\n 10) Who are you traveling with?", group_options)


    return user_preferences


def save_user_data(user_preferences):
    """
    Append user data to a CSV file.
    Save for future analysis.
    """
    
    file_name = "user_data.csv"

    # Checking to see if the file exists and it writes the header only once
    try:
        with open(file_name, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(user_preferences.keys())
    except FileExistsError:
        pass


    # Appending the users' data
    with open(file_name, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(user_preferences.values())
    
    # Letting the user know that their data has been saved
    print("\nYour data has been saved for future analysis.")



# ==========================================================
# SECTION 2 - KNOWLEDGE BASE (DESTINATIONS)
#
# ============================================================
"""
Name: load_destinations()
Parameter: None
Function:Creates a list of dictionaries, where each dictionary contains information about a travel destination, including its name, budget, continent, language, reason for travel, preferred season, temperature preference, landscape type, modesty preference, population preference, events, and places to visit.
"""
def load_destinations():

    destinations = [
        {
            "name": "Paris",
            "budget": "high",
            "continent": "Europe",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Spring",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Bastille Day", "date": "July 14"},
                {"name": "Paris Air Show", "date": "June"},
                {"name": "Paris Fashion Week", "date": "March/October"}
            ],
            "places": [
                "Eiffel Tower",
                "Louvre Museum",
                "Notre-Dame Cathedral",
                "Arc de Triomphe",
                "Sacré-Cœur Basilica"
            ]
        },
        {
            "name": "Tokyo",
            "budget": "high",
            "continent": "Asia",
            "language": "Open to other languages",
            "reason": "Adventure",
            "season": "Fall",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "More modest, strict culture",
            "population": "High population/busy",
            "events": [
                {"name": "Cherry Blossom Festival", "date": "March/April"},
                {"name": "Tokyo International Film Festival", "date": "October"},
                {"name": "New Year's Shrine Visits", "date": "January 1-3"}
            ],
            "places": [
                "Tokyo Tower",
                "Meiji Shrine",
                "Shibuya Crossing",
                "Senso-ji Temple",
                "Akihabara District"
            ]
        },
        {
            "name": "New York",
            "budget": "medium",
            "continent": "North America",
            "language": "English-speaking",
            "reason": "Adventure",
            "season": "Summer",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "New Year's Eve Ball Drop", "date": "December 31"},
                {"name": "Thanksgiving Day Parade", "date": "November"},
                {"name": "Macy's 4th of July Fireworks", "date": "July 4"}
            ],
            "places": [
                "Statue of Liberty",
                "Central Park",
                "Times Square",
                "Empire State Building",
                "Brooklyn Bridge"
            ]
        },
        {
            "name": "Cape Town",
            "budget": "medium",
            "continent": "Africa",
            "language": "English-speaking",
            "reason": "Relaxing",
            "season": "Winter",
            "temperature": "Warm/Mild",
            "landscape": "Beach",
            "modesty": "Open culture",
            "population": "Low population/isolated",
            "events": [
                {"name": "Cape Town Festival", "date": "December"},
                {"name": "Franschhoek Festival", "date": "October"},
                {"name": "Hermanus Whale Festival", "date": "September/October"}
            ],
            "places": [
                "Table Mountain",
                "Robben Island",
                "Cape Point",
                "Camps Bay Beach",
                "V&A Waterfront"
            ]
        },
        {
            "name": "Bali",
            "budget": "low",
            "continent": "Asia",
            "language": "Open to other languages",
            "reason": "Relaxing",
            "season": "Summer",
            "temperature": "Hot",
            "landscape": "Beach",
            "modesty": "Open culture",
            "population": "Low population/isolated",
            "events": [
                {"name": "Nyepi (Balinese New Year)", "date": "March"},
                {"name": "Oda Odalan Festival", "date": "Throughout Year"},
                {"name": "Bali Arts Festival", "date": "June/July"}
            ],
            "places": [
                "Ubud Rice Terraces",
                "Tanah Lot Temple",
                "Sacred Monkey Forest",
                "Kuta Beach",
                "Mount Batur"
            ]
        },
        {
            "name": "Reykjavik",
            "budget": "medium",
            "continent": "Europe",
            "language": "Open to other languages",
            "reason": "Adventure",
            "season": "Winter",
            "temperature": "Cold",
            "landscape": "Rural",
            "modesty": "Open culture",
            "population": "Low population/isolated",
            "events": [
                {"name": "Winter Lights Festival", "date": "February"},
                {"name": "Summer Solstice Festival", "date": "June"},
                {"name": "Iceland Airwaves Music Festival", "date": "November"}
            ],
            "places": [
                "Golden Circle Route",
                "Blue Lagoon",
                "Geysir Hot Springs",
                "Gullfoss Waterfall",
                "Northern Lights"
            ]
        },
        {
            "name": "Rio de Janeiro",
            "budget": "low",
            "continent": "South America",
            "language": "Open to other languages",
            "reason": "Relaxing",
            "season": "Summer",
            "temperature": "Hot",
            "landscape": "Beach",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Carnival", "date": "February/March"},
                {"name": "New Year's Eve at Copacabana", "date": "December 31"},
                {"name": "Reveillon", "date": "December 31"}
            ],
            "places": [
                "Christ the Redeemer",
                "Copacabana Beach",
                "Sugarloaf Mountain",
                "Ipanema Beach",
                "Corcovado Hike"
            ]
        },
        {
            "name": "Cairo",
            "budget": "low",
            "continent": "Africa",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Fall",
            "temperature": "Hot",
            "landscape": "City",
            "modesty": "More modest, strict culture",
            "population": "High population/busy",
            "events": [
                {"name": "Ancient Egypt Film Festival", "date": "February"},
                {"name": "Cairo International Book Fair", "date": "January/February"},
                {"name": "Ramadan", "date": "Varies (Islamic Calendar)"}
            ],
            "places": [
                "Great Pyramids of Giza",
                "Egyptian Museum",
                "Sphinx",
                "Khan el-Khalili Bazaar",
                "Al-Azhar Mosque"
            ]
        },
        {
            "name": "Vancouver",
            "budget": "medium",
            "continent": "North America",
            "language": "English-speaking",
            "reason": "Relaxing",
            "season": "Spring",
            "temperature": "Warm/Mild",
            "landscape": "Mountain",
            "modesty": "Open culture",
            "population": "Low population/isolated",
            "events": [
                {"name": "Vancouver Cherry Blossom Festival", "date": "April/May"},
                {"name": "Vancouver International Jazz Festival", "date": "June"},
                {"name": "Whistler Pride & Festival", "date": "January/February"}
            ],
            "places": [
                "Stanley Park",
                "Whistler-Blackcomb",
                "Grouse Mountain",
                "Capilano Suspension Bridge",
                "Vancouver Aquarium"
            ]
        },
        {
            "name": "Buenos Aires",
            "budget": "high",
            "continent": "South America",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Spring",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Buenos Aires International Film Festival", "date": "April"},
                {"name": "BuenosAires Tango Festival", "date": "August"},
                {"name": "La Rural Cattle Show", "date": "July"}
            ],
            "places": [
                "Casa Rosada",
                "Teatro Colón",
                "La Boca District",
                "Recoleta Cemetery",
                "Puerto Madero Waterfront"
            ]
        },
        {
            "name": "London",
            "budget": "high",
            "continent": "Europe",
            "language": "English-speaking",
            "reason": "Culture/History",
            "season": "Fall",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Wimbledon Tennis Championships", "date": "June/July"},
                {"name": "Trooping the Colour", "date": "June"},
                {"name": "London Marathon", "date": "April"}
            ],
            "places": [
                "Big Ben & Houses of Parliament",
                "Tower of London",
                "British Museum",
                "Tower Bridge",
                "Buckingham Palace"
            ]
        },
        {
            "name": "Los Angeles",
            "budget": "high",
            "continent": "North America",
            "language": "English-speaking",
            "reason": "Adventure",
            "season": "Summer",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Academy Awards (Oscars)", "date": "February/March"},
                {"name": "Coachella Music Festival", "date": "April"},
                {"name": "LA Beer Week", "date": "September"}
            ],
            "places": [
                "Hollywood Sign",
                "Griffith Observatory",
                "Getty Center",
                "Santa Monica Pier",
                "Venice Beach Boardwalk"
            ]
        },
        {
            "name": "Toronto",
            "budget": "medium",
            "continent": "North America",
            "language": "English-speaking",
            "reason": "Culture/History",
            "season": "Fall",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Toronto International Film Festival", "date": "September"},
                {"name": "Canadian National Exhibition", "date": "August/September"},
                {"name": "Toronto Jazz Festival", "date": "June"}
            ],
            "places": [
                "CN Tower",
                "Niagara Falls",
                "Royal Ontario Museum",
                "St. Lawrence Market",
                "Casa Loma"
            ]
        },
        {
            "name": "Mexico City",
            "budget": "low",
            "continent": "North America",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Spring",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Día de Muertos (Day of the Dead)", "date": "November 1-2"},
                {"name": "Mexico City Ballet Festival", "date": "May/June"},
                {"name": "Cervantino Festival", "date": "September/October"}
            ],
            "places": [
                "Templo Mayor",
                "National Museum of Anthropology",
                "Frida Kahlo Museum",
                "Zócalo Square",
                "Palacio de Bellas Artes"
            ]
        },
        {
            "name": "Lima",
            "budget": "low",
            "continent": "South America",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Winter",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Inti Raymi (Festival of the Sun)", "date": "June 24"},
                {"name": "Lima Fringe Festival", "date": "September"},
                {"name": "Mistura Food Festival", "date": "September"}
            ],
            "places": [
                "Machu Picchu (day trip)",
                "Plaza Mayor",
                "Peruvian National Museum",
                "Miraflores District",
                "Barranco District"
            ]
        },
        {
            "name": "Santiago",
            "budget": "medium",
            "continent": "South America",
            "language": "Open to other languages",
            "reason": "Adventure",
            "season": "Summer",
            "temperature": "Warm/Mild",
            "landscape": "Mountain",
            "modesty": "Open culture",
            "population": "Low population/isolated",
            "events": [
                {"name": "Santiago Wine Festival", "date": "March"},
                {"name": "Festival Internacional de Teatro de Santiago", "date": "August"},
                {"name": "Huaso Festival", "date": "September"}
            ],
            "places": [
                "Andes Mountains",
                "San Cristobal Hill",
                "La Moneda Palace",
                "Chilean National Museum",
                "Lastarria Cultural District"
            ]
        },
        {
            "name": "Berlin",
            "budget": "medium",
            "continent": "Europe",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Summer",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Berlin International Film Festival", "date": "February"},
                {"name": "Oktoberfest", "date": "September/October"},
                {"name": "Berlin Marathon", "date": "September"}
            ],
            "places": [
                "Brandenburg Gate",
                "Berlin Wall Memorial",
                "Pergamon Museum",
                "Reichstag Building",
                "Museum Island"
            ]
        },
        {
            "name": "Rome",
            "budget": "high",
            "continent": "Europe",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Spring",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Rome Marathon", "date": "March"},
                {"name": "Festa de Noantri", "date": "July"},
                {"name": "Rome Film Festival", "date": "October/November"}
            ],
            "places": [
                "Colosseum",
                "Vatican City",
                "Roman Forum",
                "Pantheon",
                "Trevi Fountain"
            ]
        },
        {
            "name": "Amsterdam",
            "budget": "high",
            "continent": "Europe",
            "language": "Open to other languages",
            "reason": "Relaxing",
            "season": "Spring",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "King's Day", "date": "April 27"},
                {"name": "Amsterdam Dance Event", "date": "October"},
                {"name": "Amsterdam Light Festival", "date": "December"}
            ],
            "places": [
                "Canal Ring District",
                "Anne Frank House",
                "Van Gogh Museum",
                "Dam Square",
                "Vondelpark"
            ]
        },
        {
            "name": "Barcelona",
            "budget": "medium",
            "continent": "Europe",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Summer",
            "temperature": "Warm/Mild",
            "landscape": "Beach",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Festa de la Mercè", "date": "September"},
                {"name": "Garnataca Music Festival", "date": "August"},
                {"name": "Sónar Festival", "date": "June"}
            ],
            "places": [
                "Sagrada Familia",
                "Park Güell",
                "Gothic Quarter",
                "Casa Batlló",
                "Barcelona Beach"
            ]
        },
        {
            "name": "Moscow",
            "budget": "medium",
            "continent": "Europe",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Winter",
            "temperature": "Cold",
            "landscape": "City",
            "modesty": "More modest, strict culture",
            "population": "High population/busy",
            "events": [
                {"name": "Moscow International Film Festival", "date": "April"},
                {"name": "White Nights Festival", "date": "June/July"},
                {"name": "New Year Celebrations", "date": "December/January"}
            ],
            "places": [
                "Red Square",
                "Saint Basil's Cathedral",
                "Kremlin Palace",
                "Bolshoi Theatre",
                "Lenin's Mausoleum"
            ]
        },
        {
            "name": "Istanbul",
            "budget": "medium",
            "continent": "Europe",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Fall",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "More modest, strict culture",
            "population": "High population/busy",
            "events": [
                {"name": "Istanbul Jazz Festival", "date": "July"},
                {"name": "Istanbul Biennial", "date": "September"},
                {"name": "Ramadan", "date": "Varies (Islamic Calendar)"}
            ],
            "places": [
                "Blue Mosque",
                "Hagia Sophia",
                "Topkapi Palace",
                "Grand Bazaar",
                "Bosphorus Strait"
            ]
        },
        {
            "name": "Dubai",
            "budget": "high",
            "continent": "Asia",
            "language": "Open to other languages",
            "reason": "Adventure",
            "season": "Winter",
            "temperature": "Hot",
            "landscape": "City",
            "modesty": "More modest, strict culture",
            "population": "High population/busy",
            "events": [
                {"name": "Dubai Shopping Festival", "date": "December/January"},
                {"name": "Dubai World Cup", "date": "March"},
                {"name": "Dubai Food Festival", "date": "February/March"}
            ],
            "places": [
                "Burj Khalifa",
                "Palm Jumeirah",
                "Dubai Mall",
                "Dubai Beach",
                "Dubai Desert Safari"
            ]
        },
        {
            "name": "Bangkok",
            "budget": "low",
            "continent": "Asia",
            "language": "Open to other languages",
            "reason": "Relaxing",
            "season": "Winter",
            "temperature": "Hot",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Loy Kratong Festival", "date": "November"},
                {"name": "Bangkok International Book Fair", "date": "August"},
                {"name": "Songkran Thai New Year", "date": "April 13-15"}
            ],
            "places": [
                "Grand Palace",
                "Wat Phra Kaew Temple",
                "Wat Arun Temple",
                "Floating Markets",
                "Chao Phraya River"
            ]
        },
        {
            "name": "Mumbai",
            "budget": "low",
            "continent": "Asia",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Winter",
            "temperature": "Hot",
            "landscape": "City",
            "modesty": "More modest, strict culture",
            "population": "High population/busy",
            "events": [
                {"name": "Holi Festival", "date": "March"},
                {"name": "Mumbai Festival", "date": "February"},
                {"name": "Diwali", "date": "October/November"}
            ],
            "places": [
                "Gateway of India",
                "Taj Mahal (day trip)",
                "Haji Ali Mosque",
                "Marine Drive",
                "Chhatrapati Shivaji Terminus"
            ]
        },
        {
            "name": "Seoul",
            "budget": "medium",
            "continent": "Asia",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Fall",
            "temperature": "Cold",
            "landscape": "City",
            "modesty": "More modest, strict culture",
            "population": "High population/busy",
            "events": [
                {"name": "Seoul Lantern Festival", "date": "November"},
                {"name": "Seoul International Music Festival", "date": "October"},
                {"name": "Lunar New Year", "date": "January/February"}
            ],
            "places": [
                "Gyeongbokgung Palace",
                "N Seoul Tower",
                "Myeongdong District",
                "Bukchon Hanok Village",
                "Demilitarized Zone (DMZ)"
            ]
        },
        {
            "name": "Singapore",
            "budget": "high",
            "continent": "Asia",
            "language": "English-speaking",
            "reason": "Adventure",
            "season": "Summer",
            "temperature": "Hot",
            "landscape": "City",
            "modesty": "More modest, strict culture",
            "population": "High population/busy",
            "events": [
                {"name": "Singapore Food Festival", "date": "July"},
                {"name": "Singapore National Day", "date": "August 9"},
                {"name": "ArtWeek Singapore", "date": "January"}
            ],
            "places": [
                "Gardens by the Bay",
                "Marina Bay Sands",
                "Sentosa Island",
                "Singapore Zoo",
                "Chinatown"
            ]
        },
        {
            "name": "Nairobi",
            "budget": "low",
            "continent": "Africa",
            "language": "English-speaking",
            "reason": "Adventure",
            "season": "Summer",
            "temperature": "Warm/Mild",
            "landscape": "Rural",
            "modesty": "Open culture",
            "population": "Low population/isolated",
            "events": [
                {"name": "Nairobi International Film Festival", "date": "September"},
                {"name": "Kenya Film Commission Festival", "date": "June"},
                {"name": "Great Migration Safari Season", "date": "July/August"}
            ],
            "places": [
                "Nairobi National Park",
                "Great Rift Valley",
                "Karen Blixen Museum",
                "Giraffe Centre",
                "Maasai Mara (day trip)"
            ]
        },
        {
            "name": "Marrakech",
            "budget": "low",
            "continent": "Africa",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Fall",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "More modest, strict culture",
            "population": "High population/busy",
            "events": [
                {"name": "Marrakech International Film Festival", "date": "November/December"},
                {"name": "Marrakech Popular Arts Festival", "date": "June"},
                {"name": "Ramadan", "date": "Varies (Islamic Calendar)"}
            ],
            "places": [
                "Jemaa el-Fnaa Square",
                "Koutoubia Mosque",
                "Majorelle Garden",
                "Medina Medrese",
                "Atlas Mountains (day trip)"
            ]
        },
        {
            "name": "Johannesburg",
            "budget": "medium",
            "continent": "Africa",
            "language": "English-speaking",
            "reason": "Adventure",
            "season": "Summer",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Johannesburg International Comedy Festival", "date": "May"},
                {"name": "Joburg Theater Festival", "date": "October"},
                {"name": "South Africa Fashion Week", "date": "February"}
            ],
            "places": [
                "Apartheid Museum",
                "Soweto Township",
                "Kruger National Park (day trip)",
                "Sandton City",
                "Maropeng Visitor Centre"
            ]
        },
        {
            "name": "Lagos",
            "budget": "low",
            "continent": "Africa",
            "language": "English-speaking",
            "reason": "Culture/History",
            "season": "Winter",
            "temperature": "Hot",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Lagos International Trade Fair", "date": "November"},
                {"name": "Abeokuta Literary and Heritage Festival", "date": "October"},
                {"name": "Eko Music Festival", "date": "December"}
            ],
            "places": [
                "Lekki Conservation Centre",
                "Lekki Market",
                "Nike Art Gallery",
                "Third Mainland Bridge",
                "Bar Beach"
            ]
        },
        {
            "name": "Accra",
            "budget": "low",
            "continent": "Africa",
            "language": "English-speaking",
            "reason": "Relaxing",
            "season": "Summer",
            "temperature": "Hot",
            "landscape": "Beach",
            "modesty": "Open culture",
            "population": "Low population/isolated",
            "events": [
                {"name": "Aboakyer Festival", "date": "May"},
                {"name": "Accra Marathon", "date": "March"},
                {"name": "Panafest", "date": "August/September"}
            ],
            "places": [
                "Cape Coast Castle",
                "Accra Mall",
                "Labadi Beach",
                "Makola Market",
                "Osu Castle"
            ]
        },
        {
            "name": "Miami",
            "budget": "high",
            "continent": "North America",
            "language": "English-speaking",
            "reason": "Relaxing",
            "season": "Winter",
            "temperature": "Warm/Mild",
            "landscape": "Beach",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Miami International Film Festival", "date": "March"},
                {"name": "Viernes Culturales (Cultural Fridays)", "date": "Second Friday Monthly"},
                {"name": "Winter Music Conference", "date": "March"}
            ],
            "places": [
                "South Beach",
                "Art Deco Historic District",
                "Vizcaya Museum & Gardens",
                "Wynwood Walls",
                "Little Havana"
            ]
        },
        {
            "name": "Chicago",
            "budget": "medium",
            "continent": "North America",
            "language": "English-speaking",
            "reason": "Culture/History",
            "season": "Summer",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Chicago Jazz Festival", "date": "September"},
                {"name": "Taste of Chicago", "date": "July"},
                {"name": "Chicago International Film Festival", "date": "October"}
            ],
            "places": [
                "Willis Tower",
                "Art Institute of Chicago",
                "Millennium Park",
                "Navy Pier",
                "Chicago River Architecture Tour"
            ]
        },
        {
            "name": "Sao Paulo",
            "budget": "medium",
            "continent": "South America",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Summer",
            "temperature": "Warm/Mild",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Sao Paulo International Film Festival", "date": "October"},
                {"name": "Virada Cultural", "date": "May"},
                {"name": "Festa da Primavera (Spring Festival)", "date": "September"}
            ],
            "places": [
                "MASP Art Museum",
                "Ibirapuera Park",
                "Livraria Cultura",
                "Pinacoteca Museum",
                "Bom Retiro Fashion District"
            ]
        },
        {
            "name": "Bogota",
            "budget": "low",
            "continent": "South America",
            "language": "Open to other languages",
            "reason": "Adventure",
            "season": "Spring",
            "temperature": "Warm/Mild",
            "landscape": "Mountain",
            "modesty": "Open culture",
            "population": "Low population/isolated",
            "events": [
                {"name": "Iberoamerican Theater Festival", "date": "March/April"},
                {"name": "Book Fair (Feria del Libro)", "date": "April/May"},
                {"name": "Colombia Fashion Week", "date": "July/August"}
            ],
            "places": [
                "Gold Museum",
                "Monserrate Sanctuary",
                "La Candelaria Historic Centre",
                "Colombian National Museum",
                "Zipaquira Salt Cathedral (day trip)"
            ]
        },
        {
            "name": "Prague",
            "budget": "medium",
            "continent": "Europe",
            "language": "Open to other languages",
            "reason": "Culture/History",
            "season": "Fall",
            "temperature": "Cold",
            "landscape": "City",
            "modesty": "Open culture",
            "population": "High population/busy",
            "events": [
                {"name": "Prague Film Festival", "date": "June"},
                {"name": "Prague Fringe Festival", "date": "May/June"},
                {"name": "New Year Celebrations", "date": "December/January"}
            ],
            "places": [
                "Prague Castle",
                "Charles Bridge",
                "Old Town Square",
                "Astronomical Clock",
                "Jewish Quarter"
            ]
        }
    ]

    return destinations



# ==========================================================
# SECTION 3 - INFERENCE ENGINE / SCORING LOGIC
# ==========================================================
"""
Name: calculate_score
Parameters: user_preferences (dict), destination (dict)
Fuction: Compare user preferences with destination attributes.
"""
def calculate_score(user_preferences, destination):
    """
    Compare user preferences with destination attributes.
    Add weighted points when attributes match.
    Return total score.
    """

    score = 0

    # List of attributes to compare (excluding group_size as it's not used in scoring)
    attributes = ["budget", "continent", "language", "reason", "season", "temperature", "landscape", "modesty", "population"]

    for attr in attributes:
        if user_preferences.get(attr) == destination.get(attr):
            score += 1

    return score

"""
Name: rank_destinations
Parameters: user_preferences (dict), destinations (list of dicts)
Function: Loop through all destinations, calculate score for each, store scores, identify highest score,
"""
def rank_destinations(user_preferences, destinations):
    """
    Loop through all destinations.
    Calculate score for each.
    Store scores.
    Identify highest score.
    Optionally determine top 3.
    Return best destination and score.
    """
    scores = [(calculate_score(user_preferences, dest), dest) for dest in destinations]
    scores.sort(reverse=True, key=lambda x: x[0])
    top_5 = scores[:5]
    return top_5

"""
Name: explain_recommendation
Parameters: top_5 (list of tuples with score and destination dict)
Function: Display final recommendation. Explain why it was selected. Optionally show match percentage."""
def explain_recommendation(top_5):
    """
    Display final recommendation.
    Explain why it was selected.
    Optionally show match percentage.
    """
    print("\nTop 5 Recommended Destinations:\n")
    for i, (score, dest) in enumerate(top_5, 1):
        name = dest["name"]
        percentage = (score / 9) * 100  # 9 attributes
        print(f"{i}. {name} - Match: {score}/9 ({percentage:.1f}%)")
        if "places" in dest and dest["places"]:
            print("   Popular Places:")
            for place in dest["places"]:
                print(f"   - {place}")
        if "events" in dest and dest["events"]:
            print("   Big Events:")
            for event in dest["events"]:
                print(f"   - {event['name']} ({event['date']})")
        print()

# ==========================================================
# GUI INTERFACE
# ==========================================================

class TravelGUI:
    """
    Name: TravelGUI
    Parameters: root (tkinter root window)
    Function: Initialize GUI, create welcome page, create quiz page, handle user input, display results.
    """
    def __init__(self, root):
        self.root = root
        self.root.title("Travel Recommendation System")
        self.root.geometry("600x800")
        self.root.resizable(True, True)

        self.user_preferences = {}
        self.vars = {}

        # Create frames
        self.welcome_frame = tk.Frame(root)
        self.quiz_frame = tk.Frame(root)

        # Setup welcome page
        self.setup_welcome()

        # Setup quiz page
        self.setup_quiz()

        # Show welcome first
        self.welcome_frame.pack(fill="both", expand=True)

    """
    Name: setup_welcome
    Parameters: None
    Function: Create welcome page with title, description, and start button."""
    def setup_welcome(self):
        # Title
        title_label = tk.Label(self.welcome_frame, text="Travel Recommendation System", 
                              font=("Arial", 24, "bold"), fg="blue")
        title_label.pack(pady=30)

        # Description
        desc_text = ("Welcome to our Travel Recommendation System!\n\n"
                    "This expert system will recommend the perfect travel destination "
                    "based on your personal preferences.\n\n"
                    "You'll answer 10 simple questions about your travel preferences, "
                    "and we'll match you with the best destination from our database of 35 cities.\n\n"
                    "Click 'Start Quiz' to begin!")
        desc_label = tk.Label(self.welcome_frame, text=desc_text, wraplength=550, 
                             justify="center", font=("Arial", 12))
        desc_label.pack(pady=20)

        # Start button
        start_button = tk.Button(self.welcome_frame, text="Start Quiz", 
                                command=self.show_quiz, font=("Arial", 16, "bold"), 
                                bg="green", fg="white", padx=20, pady=10)
        start_button.pack(pady=30)

    """
    Name: setup_quiz
    Parameters: None
    Function: Create quiz page with scrollable canvas, questions, submit button, and result label
    """
    def setup_quiz(self):
        # Create scrollable canvas for quiz
        self.canvas = tk.Canvas(self.quiz_frame)
        self.scrollbar = tk.Scrollbar(self.quiz_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        # Quiz intro
        quiz_intro = tk.Label(self.scrollable_frame, 
                             text="Please answer all 10 questions below:", 
                             font=("Arial", 14, "bold"))
        quiz_intro.pack(pady=10)

        # Create questions
        self.create_questions()

        # Submit button
        self.submit_button = tk.Button(self.scrollable_frame, text="Get Recommendation", 
                                      command=self.get_recommendation, font=("Arial", 14))
        self.submit_button.pack(pady=20)

        # Result label
        self.result_label = tk.Label(self.scrollable_frame, text="", wraplength=550, 
                                    justify="left", font=("Arial", 12))
        self.result_label.pack(pady=10)

    """
    Name: show_quiz
    Parameters: None
    Function: Hide welcome frame and show quiz frame"""
    def show_quiz(self):
        self.welcome_frame.pack_forget()
        self.quiz_frame.pack(fill="both", expand=True)

    """
    Name: create_questions
    Parameters: None
    Function: Create quiz questions with radio buttons for each preference category"""
    def create_questions(self):
        questions = [
            ("budget", "What is your budget range?", ["low", "medium", "high"]),
            ("continent", "Which continent do you prefer?", ["North America", "South America", "Europe", "Asia", "Africa"]),
            ("language", "Are you comfortable with non-English speaking countries?", ["English-speaking", "Open to other languages"]),
            ("reason", "What is your main reason for traveling?", ["Relaxing", "Adventure", "Culture/History"]),
            ("season", "What season do you want to travel in?", ["Summer", "Fall", "Winter", "Spring"]),
            ("temperature", "What temperature do you prefer?", ["Hot", "Warm/Mild", "Cold"]),
            ("landscape", "What type of landscape do you prefer?", ["Beach", "Mountain", "City", "Rural"]),
            ("modesty", "Do you prefer open cultures or more modest, strict cultures?", ["Open culture", "More modest, strict culture"]),
            ("population", "Do you prefer low population or busy cities?", ["Low population/isolated", "High population/busy"]),
            ("group_size", "Who are you traveling with?", ["Solo", "Couple", "Family/Friends"])
        ]

        for attr, question, options in questions:
            frame = tk.Frame(self.scrollable_frame)
            frame.pack(pady=5, anchor="w")

            label = tk.Label(frame, text=question, font=("Arial", 10))
            label.pack(anchor="w")

            self.vars[attr] = tk.StringVar()
            for option in options:
                rb = tk.Radiobutton(frame, text=option, variable=self.vars[attr], value=option, font=("Arial", 9))
                rb.pack(anchor="w")

    """
    Name: get_recommendation
    Parameters: None
    Function: Collect user preferences, load destinations, get recommendation, display result, save data
    """
    def get_recommendation(self):
        try:
            # Collect preferences
            for attr in self.vars:
                value = self.vars[attr].get()
                if not value:
                    messagebox.showerror("Error", "Please answer all questions.")
                    return
                self.user_preferences[attr] = value

            # Load destinations
            destinations = load_destinations()

            # Get recommendation
            top_5 = rank_destinations(self.user_preferences, destinations)

            # Display result
            result_text = "Top 5 Recommended Destinations:\n\n"
            for i, (score, dest) in enumerate(top_5, 1):
                name = dest["name"]
                percentage = (score / 9) * 100
                result_text += f"{i}. {name} - Match: {score}/9 ({percentage:.1f}%)\n"
                if "places" in dest and dest["places"]:
                    result_text += "   Popular Places:\n"
                    for place in dest["places"]:
                        result_text += f"   - {place}\n"
                if "events" in dest and dest["events"]:
                    result_text += "   Big Events:\n"
                    for event in dest["events"]:
                        result_text += f"   - {event['name']} ({event['date']})\n"
                result_text += "\n"
            self.result_label.config(text=result_text)

            # Save data
            save_user_data(self.user_preferences)

            messagebox.showinfo("Data Saved", "Your preferences have been saved for future analysis.")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

"""
Name: main_gui
Parameters: None
Function: Initialize tkinter root window, create TravelGUI instance, start main loop"""
def main_gui():
    root = tk.Tk()
    app = TravelGUI(root)
    root.mainloop()

# ==========================================================
# MAIN PROGRAM FLOW
# ==========================================================
"""
Name: main
Parameters: None
Function: Show intro, collect preferences, load destinations, rank destinations, explain recommendation, save data """
def main():

    # 1. Show system introduction
    show_intro()

    # 2. Collect user preferences
    user_preferences = collect_user_preferences()

    # 3. Load knowledge base
    destinations = load_destinations()

    # 4. Run scoring system
    top_5 = rank_destinations(
        user_preferences,
        destinations
    )

    # 5. Display recommendation
    explain_recommendation(top_5)

    # 6. Save user data to CSV
    save_user_data(user_preferences)


if __name__ == "__main__":
    main_gui()
