import streamlit as st
import random

# ==============================
# PAGE SETTINGS
# ==============================
st.set_page_config(
    page_title="MCQs Test App",
    page_icon="🎓",
    layout="centered"
)

# ==============================
# QUESTIONS
# ==============================
questions = {

    # ==============================
    # PYTHON - 30 MCQs
    # ==============================
    "Python": [
        {"question": "Python mein variable kaise banate hain?", "options": ["var x = 10", "x = 10", "let x = 10", "variable x = 10"], "answer": "x = 10"},
        {"question": "Python file ka extension kya hota hai?", "options": [".java", ".html", ".py", ".css"], "answer": ".py"},
        {"question": "Python mein output ke liye kya use hota hai?", "options": ["print()", "output()", "display()", "write()"], "answer": "print()"},
        {"question": "Python mein list kis brackets mein hoti hai?", "options": ["()", "{}", "[]", "<>"], "answer": "[]"},
        {"question": "Python mein condition check karne ke liye kya use hota hai?", "options": ["if", "check", "condition", "when"], "answer": "if"},
        {"question": "Python mein loop ke liye kya use kiya ja sakta hai?", "options": ["for", "repeat", "looping", "again"], "answer": "for"},
        {"question": "Python ka creator kaun hai?", "options": ["Bill Gates", "Guido van Rossum", "Elon Musk", "Mark Zuckerberg"], "answer": "Guido van Rossum"},
        {"question": "Python mein function banane ke liye kya keyword use hota hai?", "options": ["function", "func", "def", "create"], "answer": "def"},
        {"question": "Python mein comment kis symbol se start hota hai?", "options": ["//", "#", "/*", "--"], "answer": "#"},
        {"question": "Python mein text store karne ke liye kya use hota hai?", "options": ["String", "Integer", "Boolean", "Float"], "answer": "String"},
        {"question": "Python mein integer kya hota hai?", "options": ["Decimal number", "Whole number", "Text", "True/False"], "answer": "Whole number"},
        {"question": "Python mein True aur False kis data type ke hain?", "options": ["String", "Integer", "Boolean", "Float"], "answer": "Boolean"},
        {"question": "Python mein dictionary kis brackets mein hoti hai?", "options": ["[]", "()", "{}", "<>"], "answer": "{}"},
        {"question": "Python mein tuple kis brackets mein hoti hai?", "options": ["()", "[]", "{}", "<>"], "answer": "()"},
        {"question": "Python mein length find karne ke liye kya use hota hai?", "options": ["size()", "length()", "len()", "count()"], "answer": "len()"},
        {"question": "Python mein user se input lene ke liye kya use hota hai?", "options": ["get()", "input()", "scan()", "read()"], "answer": "input()"},
        {"question": "Python mein addition ke liye kaunsa operator hai?", "options": ["+", "-", "*", "/"], "answer": "+"},
        {"question": "Python mein multiplication operator kaunsa hai?", "options": ["+", "-", "*", "/"], "answer": "*"},
        {"question": "Python mein division operator kaunsa hai?", "options": ["+", "-", "*", "/"], "answer": "/"},
        {"question": "Python mein equality check karne ke liye kya use hota hai?", "options": ["=", "==", "!=", ">="], "answer": "=="},
        {"question": "Python mein not equal operator kaunsa hai?", "options": ["==", "!=", "=", "<="], "answer": "!="},
        {"question": "Python mein loop ko rokne ke liye kya use hota hai?", "options": ["stop", "break", "exitloop", "end"], "answer": "break"},
        {"question": "Python mein loop ki current iteration skip karne ke liye kya use hota hai?", "options": ["skip", "continue", "pass", "next"], "answer": "continue"},
        {"question": "Python mein error handle karne ke liye kya use hota hai?", "options": ["try-except", "if-else", "for-loop", "switch"], "answer": "try-except"},
        {"question": "Python mein module import karne ke liye kya keyword hai?", "options": ["include", "import", "using", "require"], "answer": "import"},
        {"question": "Python mein random numbers ke liye kaunsa module use hota hai?", "options": ["random", "number", "maths", "numberlib"], "answer": "random"},
        {"question": "Python mein decimal numbers ko kya kehte hain?", "options": ["Integer", "Float", "String", "Boolean"], "answer": "Float"},
        {"question": "Python mein power calculate karne ke liye kaunsa operator use hota hai?", "options": ["^", "**", "//", "%%"], "answer": "**"},
        {"question": "Python mein floor division operator kaunsa hai?", "options": ["/", "//", "%", "**"], "answer": "//"},
        {"question": "Python mein remainder ke liye kaunsa operator hai?", "options": ["%", "/", "//", "**"], "answer": "%"}
    ],

    # ==============================
    # GENERAL KNOWLEDGE - 30 MCQs
    # ==============================
    "General Knowledge": [
        {"question": "Pakistan ka capital kya hai?", "options": ["Lahore", "Karachi", "Islamabad", "Peshawar"], "answer": "Islamabad"},
        {"question": "Pakistan kab bana?", "options": ["1945", "1947", "1950", "1956"], "answer": "1947"},
        {"question": "Duniya ka sabse bara ocean kaunsa hai?", "options": ["Atlantic", "Indian", "Pacific", "Arctic"], "answer": "Pacific"},
        {"question": "Sun ke sabse qareeb planet kaunsa hai?", "options": ["Earth", "Mars", "Mercury", "Venus"], "answer": "Mercury"},
        {"question": "Earth ka natural satellite kya hai?", "options": ["Sun", "Moon", "Mars", "Venus"], "answer": "Moon"},
        {"question": "Pakistan ki national language kya hai?", "options": ["Punjabi", "English", "Urdu", "Sindhi"], "answer": "Urdu"},
        {"question": "Water ka chemical formula kya hai?", "options": ["CO2", "H2O", "O2", "NaCl"], "answer": "H2O"},
        {"question": "Ek week mein kitne days hote hain?", "options": ["5", "6", "7", "8"], "answer": "7"},
        {"question": "Earth kis ke around orbit karti hai?", "options": ["Moon", "Sun", "Mars", "Jupiter"], "answer": "Sun"},
        {"question": "Red Planet kisay kaha jata hai?", "options": ["Venus", "Mars", "Jupiter", "Saturn"], "answer": "Mars"},
        {"question": "Pakistan ka national animal kya hai?", "options": ["Lion", "Markhor", "Tiger", "Leopard"], "answer": "Markhor"},
        {"question": "Pakistan ka national flower kya hai?", "options": ["Rose", "Jasmine", "Sunflower", "Tulip"], "answer": "Jasmine"},
        {"question": "Pakistan ka national bird kya hai?", "options": ["Chukar", "Eagle", "Peacock", "Sparrow"], "answer": "Chukar"},
        {"question": "Pakistan ka national sport traditionally kya mana jata hai?", "options": ["Cricket", "Hockey", "Football", "Tennis"], "answer": "Hockey"},
        {"question": "Duniya ka sabse bara continent kaunsa hai?", "options": ["Africa", "Europe", "Asia", "Australia"], "answer": "Asia"},
        {"question": "Duniya ka sabse chhota continent kaunsa hai?", "options": ["Europe", "Australia", "Africa", "Antarctica"], "answer": "Australia"},
        {"question": "Mount Everest kis mountain range mein hai?", "options": ["Alps", "Himalayas", "Andes", "Rockies"], "answer": "Himalayas"},
        {"question": "United Nations ka short form kya hai?", "options": ["UN", "UNO", "UNT", "UNS"], "answer": "UN"},
        {"question": "Japan ki currency kya hai?", "options": ["Yuan", "Won", "Yen", "Dollar"], "answer": "Yen"},
        {"question": "UK ki currency kya hai?", "options": ["Euro", "Pound Sterling", "Dollar", "Franc"], "answer": "Pound Sterling"},
        {"question": "Earth ko kis planet ke naam se bhi jana jata hai?", "options": ["Blue Planet", "Red Planet", "Green Planet", "White Planet"], "answer": "Blue Planet"},
        {"question": "Solar System mein kitne planets hain?", "options": ["7", "8", "9", "10"], "answer": "8"},
        {"question": "Sabse bara planet kaunsa hai?", "options": ["Earth", "Saturn", "Jupiter", "Neptune"], "answer": "Jupiter"},
        {"question": "Sabse chhota planet kaunsa hai?", "options": ["Mercury", "Mars", "Venus", "Earth"], "answer": "Mercury"},
        {"question": "Pakistan ka sabse bara shehar population ke lihaz se kaunsa hai?", "options": ["Lahore", "Karachi", "Islamabad", "Quetta"], "answer": "Karachi"},
        {"question": "Pakistan ki national dress kya hai?", "options": ["Shalwar Kameez", "Suit", "Kurta", "Jeans"], "answer": "Shalwar Kameez"},
        {"question": "Pakistan ka sabse uncha mountain kaunsa hai?", "options": ["Nanga Parbat", "K2", "Rakaposhi", "Broad Peak"], "answer": "K2"},
        {"question": "K2 kis mountain range mein hai?", "options": ["Himalayas", "Karakoram", "Andes", "Alps"], "answer": "Karakoram"},
        {"question": "Pakistan ki currency kya hai?", "options": ["Rupee", "Dollar", "Taka", "Riyal"], "answer": "Rupee"},
        {"question": "Pakistan ka Independence Day kab hota hai?", "options": ["23 March", "14 August", "25 December", "6 September"], "answer": "14 August"}
    ],

    # ==============================
    # PHYSICS - 30 MCQs
    # ==============================
    "Physics": [
        {"question": "Force ka SI unit kya hai?", "options": ["Joule", "Newton", "Watt", "Pascal"], "answer": "Newton"},
        {"question": "Speed ka formula kya hai?", "options": ["Distance / Time", "Time / Distance", "Mass × Acceleration", "Force / Area"], "answer": "Distance / Time"},
        {"question": "Light ki speed vacuum mein approximately kitni hoti hai?", "options": ["3 × 10⁸ m/s", "3 × 10⁶ m/s", "3 × 10⁴ m/s", "3 × 10² m/s"], "answer": "3 × 10⁸ m/s"},
        {"question": "Energy ka SI unit kya hai?", "options": ["Newton", "Joule", "Watt", "Volt"], "answer": "Joule"},
        {"question": "Electric current ka SI unit kya hai?", "options": ["Volt", "Ohm", "Ampere", "Watt"], "answer": "Ampere"},
        {"question": "Earth par gravity ki approximate value kya hai?", "options": ["9.8 m/s²", "5.5 m/s²", "15 m/s²", "20 m/s²"], "answer": "9.8 m/s²"},
        {"question": "Power ka SI unit kya hai?", "options": ["Joule", "Newton", "Watt", "Volt"], "answer": "Watt"},
        {"question": "Temperature measure karne ke liye kya use hota hai?", "options": ["Barometer", "Thermometer", "Ammeter", "Voltmeter"], "answer": "Thermometer"},
        {"question": "Sound kis medium mein travel nahi kar sakti?", "options": ["Air", "Water", "Steel", "Vacuum"], "answer": "Vacuum"},
        {"question": "Ohm's Law kya hai?", "options": ["V = IR", "P = VI", "F = ma", "E = mc²"], "answer": "V = IR"},
        {"question": "Mass ka SI unit kya hai?", "options": ["Gram", "Kilogram", "Newton", "Pound"], "answer": "Kilogram"},
        {"question": "Acceleration ka SI unit kya hai?", "options": ["m/s", "m/s²", "km/h", "N"], "answer": "m/s²"},
        {"question": "Pressure ka SI unit kya hai?", "options": ["Pascal", "Joule", "Newton", "Watt"], "answer": "Pascal"},
        {"question": "Frequency ka SI unit kya hai?", "options": ["Hertz", "Watt", "Volt", "Ohm"], "answer": "Hertz"},
        {"question": "Electric resistance ka unit kya hai?", "options": ["Volt", "Ampere", "Ohm", "Watt"], "answer": "Ohm"},
        {"question": "Potential difference ka unit kya hai?", "options": ["Volt", "Ampere", "Ohm", "Joule"], "answer": "Volt"},
        {"question": "Magnetic field ka common unit kya hai?", "options": ["Tesla", "Newton", "Watt", "Pascal"], "answer": "Tesla"},
        {"question": "Newton ka first law kis concept se related hai?", "options": ["Inertia", "Energy", "Heat", "Pressure"], "answer": "Inertia"},
        {"question": "Work ka formula kya hai?", "options": ["Force × Distance", "Mass × Speed", "Power × Time", "Pressure × Area"], "answer": "Force × Distance"},
        {"question": "Kinetic energy kis wajah se hoti hai?", "options": ["Position", "Motion", "Temperature", "Pressure"], "answer": "Motion"},
        {"question": "Potential energy kis se related hoti hai?", "options": ["Position", "Sound", "Current", "Speed only"], "answer": "Position"},
        {"question": "Convex lens light ko kya karta hai?", "options": ["Diverge", "Converge", "Stop", "Absorb"], "answer": "Converge"},
        {"question": "Plane mirror mein image kaisi hoti hai?", "options": ["Real", "Virtual", "Always inverted", "Always larger"], "answer": "Virtual"},
        {"question": "Heat transfer through direct contact ko kya kehte hain?", "options": ["Radiation", "Conduction", "Convection", "Reflection"], "answer": "Conduction"},
        {"question": "Heat transfer through liquids and gases mein movement ko kya kehte hain?", "options": ["Conduction", "Convection", "Radiation", "Refraction"], "answer": "Convection"},
        {"question": "Sun se Earth tak heat kis process se aati hai?", "options": ["Conduction", "Convection", "Radiation", "Friction"], "answer": "Radiation"},
        {"question": "Sound ki pitch kis cheez par depend karti hai?", "options": ["Frequency", "Mass", "Distance", "Pressure only"], "answer": "Frequency"},
        {"question": "Sound ki loudness kis cheez se related hai?", "options": ["Amplitude", "Frequency only", "Wavelength only", "Speed"], "answer": "Amplitude"},
        {"question": "Electric power ka formula kya hai?", "options": ["P = VI", "P = IR", "P = F/A", "P = m/v"], "answer": "P = VI"},
        {"question": "Friction kis motion ko oppose karta hai?", "options": ["Motion", "Mass", "Gravity", "Light"], "answer": "Motion"}
    ],

    # ==============================
    # COMPUTER - 30 MCQs
    # ==============================
    "Computer": [
        {"question": "CPU ka full form kya hai?", "options": ["Central Processing Unit", "Computer Processing Unit", "Central Program Unit", "Computer Program Utility"], "answer": "Central Processing Unit"},
        {"question": "Computer ka brain kisay kaha jata hai?", "options": ["Monitor", "CPU", "Keyboard", "Mouse"], "answer": "CPU"},
        {"question": "RAM ka full form kya hai?", "options": ["Random Access Memory", "Read Access Memory", "Rapid Access Machine", "Random Application Memory"], "answer": "Random Access Memory"},
        {"question": "Keyboard kis type ka device hai?", "options": ["Output", "Input", "Storage", "Processing"], "answer": "Input"},
        {"question": "Monitor kis type ka device hai?", "options": ["Input", "Output", "Storage", "Processing"], "answer": "Output"},
        {"question": "HTML ka full form kya hai?", "options": ["Hyper Text Markup Language", "High Text Machine Language", "Hyperlink Text Management Language", "Home Tool Markup Language"], "answer": "Hyper Text Markup Language"},
        {"question": "Internet par websites open karne ke liye kya use hota hai?", "options": ["Browser", "Calculator", "Paint", "Notepad"], "answer": "Browser"},
        {"question": "Computer mein data permanently store karne ke liye kya use hota hai?", "options": ["RAM", "Cache", "Hard Drive", "CPU"], "answer": "Hard Drive"},
        {"question": "Binary system mein kitne digits hote hain?", "options": ["2", "4", "8", "10"], "answer": "2"},
        {"question": "USB ka full form kya hai?", "options": ["Universal Serial Bus", "United System Bus", "Universal System Board", "User Serial Board"], "answer": "Universal Serial Bus"},
        {"question": "Windows kya hai?", "options": ["Operating System", "Browser", "Programming Language", "Antivirus"], "answer": "Operating System"},
        {"question": "Google Chrome kya hai?", "options": ["Browser", "Operating System", "CPU", "Database"], "answer": "Browser"},
        {"question": "Microsoft Word kis liye use hota hai?", "options": ["Word Processing", "Video Editing", "Gaming", "Web Hosting"], "answer": "Word Processing"},
        {"question": "Computer ki temporary memory kaunsi hai?", "options": ["ROM", "RAM", "Hard Disk", "DVD"], "answer": "RAM"},
        {"question": "ROM ka full form kya hai?", "options": ["Read Only Memory", "Random Only Memory", "Read Open Memory", "Run Only Machine"], "answer": "Read Only Memory"},
        {"question": "1 Byte mein kitne bits hote hain?", "options": ["4", "8", "16", "32"], "answer": "8"},
        {"question": "1 Kilobyte traditionally kitne bytes hota hai?", "options": ["100", "512", "1024", "2048"], "answer": "1024"},
        {"question": "Computer virus kya hota hai?", "options": ["Hardware", "Malicious software", "Monitor", "Keyboard"], "answer": "Malicious software"},
        {"question": "Firewall ka basic purpose kya hai?", "options": ["Security", "Printing", "Typing", "Gaming"], "answer": "Security"},
        {"question": "URL ka full form kya hai?", "options": ["Uniform Resource Locator", "Universal Record Link", "Uniform Read Language", "User Resource Link"], "answer": "Uniform Resource Locator"},
        {"question": "HTTP ka full form kya hai?", "options": ["HyperText Transfer Protocol", "High Transfer Text Program", "Hyper Tool Transfer Process", "Home Text Transfer Protocol"], "answer": "HyperText Transfer Protocol"},
        {"question": "Email ka full form kya hai?", "options": ["Electronic Mail", "Easy Mail", "Express Mail", "Electronic Message"], "answer": "Electronic Mail"},
        {"question": "PDF ka full form kya hai?", "options": ["Portable Document Format", "Personal Data File", "Public Document File", "Print Data Format"], "answer": "Portable Document Format"},
        {"question": "AI ka full form kya hai?", "options": ["Artificial Intelligence", "Automatic Internet", "Advanced Information", "Artificial Internet"], "answer": "Artificial Intelligence"},
        {"question": "LAN ka full form kya hai?", "options": ["Local Area Network", "Large Area Network", "Local Access Node", "Long Area Network"], "answer": "Local Area Network"},
        {"question": "WAN ka full form kya hai?", "options": ["Wide Area Network", "Web Area Network", "Wireless Access Network", "World Access Node"], "answer": "Wide Area Network"},
        {"question": "Mouse kis type ka device hai?", "options": ["Input", "Output", "Storage", "Processing"], "answer": "Input"},
        {"question": "Printer kis type ka device hai?", "options": ["Input", "Output", "Storage", "Processing"], "answer": "Output"},
        {"question": "Programming language ka example kya hai?", "options": ["Python", "Keyboard", "Monitor", "Printer"], "answer": "Python"},
        {"question": "Database mein data ko organize karne ke liye kya use hota hai?", "options": ["Tables", "Speakers", "Monitors", "Keyboards"], "answer": "Tables"}
    ],

    # ==============================
    # CHEMISTRY - 30 MCQs
    # ==============================
    "Chemistry": [
        {"question": "Water ka chemical formula kya hai?", "options": ["CO2", "H2O", "O2", "NaCl"], "answer": "H2O"},
        {"question": "Oxygen ka chemical symbol kya hai?", "options": ["Ox", "O", "Og", "On"], "answer": "O"},
        {"question": "Gold ka chemical symbol kya hai?", "options": ["Gd", "Go", "Au", "Ag"], "answer": "Au"},
        {"question": "Carbon dioxide ka formula kya hai?", "options": ["CO", "CO2", "C2O", "C2O2"], "answer": "CO2"},
        {"question": "Common salt ka chemical formula kya hai?", "options": ["NaCl", "HCl", "KCl", "CaCl2"], "answer": "NaCl"},
        {"question": "Hydrogen ka atomic number kya hai?", "options": ["1", "2", "6", "8"], "answer": "1"},
        {"question": "Acid ka taste aam tor par kaisa hota hai?", "options": ["Sweet", "Bitter", "Sour", "Salty"], "answer": "Sour"},
        {"question": "pH 7 kis cheez ko represent karta hai?", "options": ["Acidic", "Basic", "Neutral", "Very acidic"], "answer": "Neutral"},
        {"question": "Iron ka chemical symbol kya hai?", "options": ["Ir", "Fe", "I", "In"], "answer": "Fe"},
        {"question": "Silver ka chemical symbol kya hai?", "options": ["Si", "S", "Ag", "Sr"], "answer": "Ag"},
        {"question": "Carbon ka chemical symbol kya hai?", "options": ["Ca", "C", "Co", "Cr"], "answer": "C"},
        {"question": "Nitrogen ka chemical symbol kya hai?", "options": ["N", "Ni", "Na", "Ne"], "answer": "N"},
        {"question": "Helium ka chemical symbol kya hai?", "options": ["H", "He", "Hl", "Hm"], "answer": "He"},
        {"question": "Sodium ka chemical symbol kya hai?", "options": ["S", "So", "Na", "Sd"], "answer": "Na"},
        {"question": "Potassium ka chemical symbol kya hai?", "options": ["P", "Po", "K", "Pt"], "answer": "K"},
        {"question": "Calcium ka chemical symbol kya hai?", "options": ["C", "Ca", "Cl", "Cm"], "answer": "Ca"},
        {"question": "Oxygen gas ka molecular formula kya hai?", "options": ["O", "O2", "O3", "O4"], "answer": "O2"},
        {"question": "Ozone ka formula kya hai?", "options": ["O", "O2", "O3", "CO2"], "answer": "O3"},
        {"question": "Acid aur base ke reaction ko kya kehte hain?", "options": ["Neutralization", "Oxidation", "Reduction", "Combustion"], "answer": "Neutralization"},
        {"question": "Periodic table mein elements kis basis par arrange hote hain?", "options": ["Atomic number", "Color", "Size", "Density only"], "answer": "Atomic number"},
        {"question": "Matter ki teen common states kya hain?", "options": ["Solid, Liquid, Gas", "Metal, Wood, Gas", "Hot, Cold, Warm", "Acid, Base, Salt"], "answer": "Solid, Liquid, Gas"},
        {"question": "Solid ka shape kaisa hota hai?", "options": ["Fixed", "Always round", "No shape", "Only square"], "answer": "Fixed"},
        {"question": "Gas ka volume kaisa hota hai?", "options": ["Fixed", "Container ke mutabiq", "Zero", "Always 1 liter"], "answer": "Container ke mutabiq"},
        {"question": "Boiling point of water at sea level approximately kya hai?", "options": ["50°C", "75°C", "100°C", "150°C"], "answer": "100°C"},
        {"question": "Freezing point of water approximately kya hai?", "options": ["0°C", "10°C", "50°C", "100°C"], "answer": "0°C"},
        {"question": "CO2 ka common naam kya hai?", "options": ["Carbon monoxide", "Carbon dioxide", "Calcium oxide", "Cobalt oxide"], "answer": "Carbon dioxide"},
        {"question": "HCl kis type ka compound hai?", "options": ["Acid", "Base", "Salt", "Metal"], "answer": "Acid"},
        {"question": "NaOH kis type ka compound hai?", "options": ["Acid", "Base", "Salt", "Gas"], "answer": "Base"},
        {"question": "Chemistry mein atoms ke center ko kya kehte hain?", "options": ["Nucleus", "Electron", "Shell", "Bond"], "answer": "Nucleus"},
        {"question": "Electron ka charge kya hota hai?", "options": ["Positive", "Negative", "Neutral", "No charge"], "answer": "Negative"}
    ],

    # ==============================
    # BIOLOGY - 30 MCQs
    # ==============================
    "Biology": [
        {"question": "Human body ka basic unit kya hai?", "options": ["Tissue", "Organ", "Cell", "Bone"], "answer": "Cell"},
        {"question": "Human heart mein kitne chambers hote hain?", "options": ["2", "3", "4", "5"], "answer": "4"},
        {"question": "Plants photosynthesis mein kya use karte hain?", "options": ["Oxygen", "Carbon dioxide", "Nitrogen", "Hydrogen"], "answer": "Carbon dioxide"},
        {"question": "Human body mein blood pump kaun karta hai?", "options": ["Lungs", "Brain", "Heart", "Kidney"], "answer": "Heart"},
        {"question": "Human body ka sabse bara organ kaunsa hai?", "options": ["Heart", "Liver", "Skin", "Brain"], "answer": "Skin"},
        {"question": "Plants mein green color kis pigment ki wajah se hota hai?", "options": ["Hemoglobin", "Chlorophyll", "Melanin", "Keratin"], "answer": "Chlorophyll"},
        {"question": "Human lungs ka main function kya hai?", "options": ["Blood pump karna", "Gas exchange", "Food digest karna", "Hormones banana"], "answer": "Gas exchange"},
        {"question": "DNA ka full form kya hai?", "options": ["Deoxyribonucleic Acid", "Dinucleic Acid", "Deoxyribose Natural Acid", "Double Nucleic Acid"], "answer": "Deoxyribonucleic Acid"},
        {"question": "Blood mein oxygen carry karne wala protein kaunsa hai?", "options": ["Insulin", "Hemoglobin", "Keratin", "Collagen"], "answer": "Hemoglobin"},
        {"question": "Human body mein kidneys ka main function kya hai?", "options": ["Blood filter karna", "Food digest karna", "Oxygen banana", "Movement karna"], "answer": "Blood filter karna"},
        {"question": "Brain kis system ka main organ hai?", "options": ["Digestive", "Nervous", "Respiratory", "Skeletal"], "answer": "Nervous"},
        {"question": "Human body mein normal bones ki approximate number kya hai?", "options": ["106", "206", "306", "406"], "answer": "206"},
        {"question": "Blood ka liquid part kya kehlata hai?", "options": ["Plasma", "Platelet", "Hemoglobin", "Cellulose"], "answer": "Plasma"},
        {"question": "Red blood cells ka main function kya hai?", "options": ["Oxygen transport", "Digestion", "Movement", "Hormone production"], "answer": "Oxygen transport"},
        {"question": "White blood cells ka main role kya hai?", "options": ["Defense against infection", "Oxygen transport", "Digestion", "Bone formation"], "answer": "Defense against infection"},
        {"question": "Plants mein water transport kaun karta hai?", "options": ["Phloem", "Xylem", "Stomata", "Root hair only"], "answer": "Xylem"},
        {"question": "Plants mein food transport kaun karta hai?", "options": ["Xylem", "Phloem", "Root", "Flower"], "answer": "Phloem"},
        {"question": "Photosynthesis mostly kis organelle mein hoti hai?", "options": ["Nucleus", "Chloroplast", "Mitochondria", "Ribosome"], "answer": "Chloroplast"},
        {"question": "Cell ka control center kisay kaha jata hai?", "options": ["Nucleus", "Cell wall", "Cytoplasm", "Vacuole"], "answer": "Nucleus"},
        {"question": "Mitochondria ko commonly kya kaha jata hai?", "options": ["Powerhouse of cell", "Brain of cell", "Wall of cell", "Storage of cell"], "answer": "Powerhouse of cell"},
        {"question": "Human body mein digestion ki shuruaat kahan hoti hai?", "options": ["Stomach", "Mouth", "Small intestine", "Large intestine"], "answer": "Mouth"},
        {"question": "Insulin kis organ se produce hoti hai?", "options": ["Liver", "Pancreas", "Kidney", "Heart"], "answer": "Pancreas"},
        {"question": "Human body mein oxygen kis organ se enter hoti hai?", "options": ["Lungs", "Kidney", "Liver", "Stomach"], "answer": "Lungs"},
        {"question": "Vitamin D ka major natural source kya hai?", "options": ["Sunlight", "Salt", "Sugar", "Water"], "answer": "Sunlight"},
        {"question": "Plants food banane ke process ko kya kehte hain?", "options": ["Respiration", "Photosynthesis", "Digestion", "Transpiration"], "answer": "Photosynthesis"},
        {"question": "Plants se water vapor release hone ko kya kehte hain?", "options": ["Transpiration", "Respiration", "Digestion", "Photosynthesis"], "answer": "Transpiration"},
        {"question": "Human body ka main respiratory organ kaunsa hai?", "options": ["Heart", "Lungs", "Kidney", "Liver"], "answer": "Lungs"},
        {"question": "Human body ka main digestive organ kaunsa hai?", "options": ["Stomach", "Heart", "Lungs", "Brain"], "answer": "Stomach"},
        {"question": "Genetic information kis molecule mein hoti hai?", "options": ["DNA", "Water", "Glucose", "Oxygen"], "answer": "DNA"},
        {"question": "Human body mein blood ko filter karne wale organs kaun se hain?", "options": ["Kidneys", "Lungs", "Heart", "Eyes"], "answer": "Kidneys"}
    ],

    # ==============================
    # ISLAMIAT - 30 MCQs
    # ==============================
    "Islamiat": [
        {"question": "Islam ke kitne Arkan hain?", "options": ["3", "4", "5", "6"], "answer": "5"},
        {"question": "Muslims din mein kitni namazen parhte hain?", "options": ["3", "4", "5", "6"], "answer": "5"},
        {"question": "Ramadan mein kya farz hai?", "options": ["Hajj", "Roza", "Qurbani", "Nikah"], "answer": "Roza"},
        {"question": "Quran Majeed kis zaban mein nazil hua?", "options": ["Urdu", "Persian", "Arabic", "Hebrew"], "answer": "Arabic"},
        {"question": "Islam ke aakhri Nabi kaun hain?", "options": ["Hazrat Musa (A.S.)", "Hazrat Isa (A.S.)", "Hazrat Ibrahim (A.S.)", "Hazrat Muhammad (P.B.U.H.)"], "answer": "Hazrat Muhammad (P.B.U.H.)"},
        {"question": "Muslims kis taraf munh karke namaz parhte hain?", "options": ["Masjid-e-Nabawi", "Kaaba", "Mount Sinai", "Al-Aqsa"], "answer": "Kaaba"},
        {"question": "Hajj kis Islamic month mein ada kiya jata hai?", "options": ["Ramadan", "Muharram", "Dhul-Hijjah", "Shawwal"], "answer": "Dhul-Hijjah"},
        {"question": "Quran Majeed mein total kitni Surahs hain?", "options": ["110", "112", "114", "116"], "answer": "114"},
        {"question": "Islam ka pehla mahina kaunsa hai?", "options": ["Ramadan", "Muharram", "Shawwal", "Rajab"], "answer": "Muharram"},
        {"question": "Ramadan ke baad kaunsa Islamic month aata hai?", "options": ["Shawwal", "Rajab", "Safar", "Muharram"], "answer": "Shawwal"},
        {"question": "Zakat Islam ka kaunsa rukn hai?", "options": ["Pehla", "Doosra", "Teesra", "Paanchwa"], "answer": "Teesra"},
        {"question": "Hajj Islam ka kaunsa rukn hai?", "options": ["Doosra", "Teesra", "Chautha", "Paanchwa"], "answer": "Paanchwa"},
        {"question": "Roza Islam ka kaunsa rukn hai?", "options": ["Doosra", "Teesra", "Chautha", "Paanchwa"], "answer": "Chautha"},
        {"question": "Namaz Islam ka kaunsa rukn hai?", "options": ["Pehla", "Doosra", "Teesra", "Chautha"], "answer": "Doosra"},
        {"question": "Quran Majeed kis Nabi par nazil hua?", "options": ["Hazrat Musa (A.S.)", "Hazrat Muhammad (P.B.U.H.)", "Hazrat Isa (A.S.)", "Hazrat Nuh (A.S.)"], "answer": "Hazrat Muhammad (P.B.U.H.)"},
        {"question": "Wahi lane wale farishte ka naam kya hai?", "options": ["Jibreel (A.S.)", "Mikaeel (A.S.)", "Israfeel (A.S.)", "Izraeel (A.S.)"], "answer": "Jibreel (A.S.)"},
        {"question": "Quran Majeed ki pehli Surah kaunsi hai?", "options": ["Al-Baqarah", "Al-Fatiha", "Al-Ikhlas", "An-Naas"], "answer": "Al-Fatiha"},
        {"question": "Quran Majeed ki sabse lambi Surah kaunsi hai?", "options": ["Al-Fatiha", "Al-Baqarah", "Yaseen", "Al-Kahf"], "answer": "Al-Baqarah"},
        {"question": "Quran Majeed ki sabse chhoti Surah kaunsi hai?", "options": ["Al-Kawthar", "Al-Falaq", "An-Naas", "Al-Ikhlas"], "answer": "Al-Kawthar"},
        {"question": "Masjid al-Haram kis shehar mein hai?", "options": ["Madina", "Makkah", "Taif", "Jeddah"], "answer": "Makkah"},
        {"question": "Masjid-e-Nabawi kis shehar mein hai?", "options": ["Makkah", "Madina", "Taif", "Riyadh"], "answer": "Madina"},
        {"question": "Islamic calendar kis event se associated hai?", "options": ["Hijrah", "Battle of Badr", "Conquest of Makkah", "Birth of Isa (A.S.)"], "answer": "Hijrah"},
        {"question": "Jumma ki namaz kis din hoti hai?", "options": ["Thursday", "Friday", "Saturday", "Sunday"], "answer": "Friday"},
        {"question": "Eid-ul-Fitr kis month ke baad aati hai?", "options": ["Muharram", "Ramadan", "Rajab", "Shaban"], "answer": "Ramadan"},
        {"question": "Eid-ul-Adha kis Islamic month mein hoti hai?", "options": ["Muharram", "Ramadan", "Dhul-Hijjah", "Shawwal"], "answer": "Dhul-Hijjah"},
        {"question": "Qibla kis muqaddas maqam ki taraf hai?", "options": ["Kaaba", "Masjid-e-Nabawi", "Al-Aqsa", "Mount Uhud"], "answer": "Kaaba"},
        {"question": "Islam mein compulsory charity ko kya kehte hain?", "options": ["Sadaqah", "Zakat", "Fitrana", "Khairat"], "answer": "Zakat"},
        {"question": "Islamic calendar mein kitne months hote hain?", "options": ["10", "11", "12", "13"], "answer": "12"},
        {"question": "Makkah se Madina migration ko kya kehte hain?", "options": ["Hijrah", "Jihad", "Zakat", "Hajj"], "answer": "Hijrah"},
        {"question": "Islam mein fasting ka Arabic naam kya hai?", "options": ["Salah", "Sawm", "Zakat", "Hajj"], "answer": "Sawm"}
    ]
}


# ==============================
# SESSION STATE
# ==============================
if "started" not in st.session_state:
    st.session_state.started = False

if "current_question" not in st.session_state:
    st.session_state.current_question = 0

if "score" not in st.session_state:
    st.session_state.score = 0

if "answers" not in st.session_state:
    st.session_state.answers = []

if "quiz_questions" not in st.session_state:
    st.session_state.quiz_questions = []

if "subject" not in st.session_state:
    st.session_state.subject = ""


# ==============================
# TITLE
# ==============================
st.title("🎓 MCQs Test App")
st.write("Apna subject select karo aur test start karo.")


# ==============================
# START SCREEN
# ==============================
if not st.session_state.started:

    subject = st.selectbox(
        "📚 Select Subject",
        list(questions.keys())
    )

    st.info("Har test mein 30 questions hain.")

    if st.button(   
        "🚀 Start Test",
        use_container_width=True
    ):

        st.session_state.subject = subject

        st.session_state.quiz_questions = questions[
            subject
        ].copy()

        random.shuffle(
            st.session_state.quiz_questions
        )

        st.session_state.current_question = 0
        st.session_state.score = 0
        st.session_state.answers = []
        st.session_state.started = True

        st.rerun()


# ==============================
# QUIZ SCREEN
# ==============================
else:

    total_questions = len(
        st.session_state.quiz_questions
    )

    current = st.session_state.current_question

    # ==============================
    # TEST COMPLETE
    # ==============================
    if current >= total_questions:

        st.success("🎉 Test Complete!")

        score = st.session_state.score

        percentage = (
            score / total_questions
        ) * 100

        st.metric(
            "🏆 Your Score",
            f"{score}/{total_questions}"
        )

        st.metric(
            "📊 Percentage",
            f"{percentage:.0f}%"
        )

        if percentage == 100:

            st.balloons()

            st.success(
                "🔥 Excellent! Perfect Score!"
            )

        elif percentage >= 80:

            st.success(
                "👏 Very Good!"
            )

        elif percentage >= 60:

            st.info(
                "👍 Good Job! Thori aur practice karo."
            )

        else:

            st.warning(
                "💪 Keep Practicing!"
            )

        st.divider()

        st.subheader("📋 Answer Review")

        for i, result in enumerate(
            st.session_state.answers
        ):

            st.write(
                f"### Question {i + 1}"
            )

            st.write(
                result["question"]
            )

            st.write(
                f"Your Answer: **{result['selected']}**"
            )

            st.write(
                f"Correct Answer: **{result['correct']}**"
            )

            if (
                result["selected"]
                == result["correct"]
            ):

                st.success("✅ Correct")

            else:

                st.error("❌ Wrong")

        st.divider()

        if st.button(
            "🔄 Try Again",
            use_container_width=True
        ):

            st.session_state.started = False
            st.session_state.current_question = 0
            st.session_state.score = 0
            st.session_state.answers = []
            st.session_state.quiz_questions = []
            st.session_state.subject = ""

            st.rerun()

    # ==============================
    # QUESTION SCREEN
    # ==============================
    else:

        question_data = (
            st.session_state.quiz_questions[
                current
            ]
        )

        st.progress(
            (current + 1)
            / total_questions
        )

        st.write(
            f"### Question {current + 1}/{total_questions}"
        )

        st.write(
            f"**{question_data['question']}**"
        )

        selected_answer = st.radio(
            "Select your answer:",
            question_data["options"],
            key=f"question_{current}"
        )

        if st.button(
            "➡️ Next Question",
            use_container_width=True
        ):

            correct_answer = (
                question_data["answer"]
            )

            st.session_state.answers.append(
                {
                    "question":
                        question_data["question"],
                    "selected":
                        selected_answer,
                    "correct":
                        correct_answer
                }
            )

            if (
                selected_answer
                == correct_answer
            ):

                st.session_state.score += 1

            st.session_state.current_question += 1

            st.rerun()