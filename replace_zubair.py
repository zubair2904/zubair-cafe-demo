import os
import glob
import re

directory = r"c:\Users\DELL\.gemini\antigravity\scratch\java_point_cafe"

replacements = {
    r"Demo Cafe Restaurants": "Zubair Cafe",
    r"Demo Cafe": "Zubair Cafe",
    r"DEMO CAFE": "ZUBAIR CAFE",
    r"Demo City": "Zubair City",
    r"Demo Street": "Zubair Street",
    r"Demo Town": "Zubair Town",
    r"Demo Park": "Zubair Park",
    r"Demo Mall": "Zubair Mall",
    r"democaferestaurants": "zubaircafe",
    r"demo-cafe": "zubair-cafe",
    r"Java Point Café & Restaurant": "Zubair Cafe",
    r"Java Point Café": "Zubair Cafe",
    r"Java Point": "Zubair Cafe",
    r"JAVA POINT": "ZUBAIR CAFE",
    r"Java": "Zubair",
    r"java": "zubair"
}

for filepath in glob.glob(os.path.join(directory, "*.html")):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    for old, new in replacements.items():
        content = re.sub(old, new, content)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print("Replacements completed.")
