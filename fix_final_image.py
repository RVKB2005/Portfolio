import os

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# Fix the last remaining broken image string for Zero Sollutions
# It seems my previous replace 'html.replace("Zero%20Sollutions%201_2", "CONSTRUCTION%201_2")' 
# missed it because maybe the actual text in html was "Zero Sollutions 1_2.webp" or similar.
html = html.replace("Zero Sollutions 1_2.webp", "CONSTRUCTION 1_2.webp")
html = html.replace("Zero%20Sollutions%201_2.webp", "CONSTRUCTION%201_2.webp")
html = html.replace("Zero_Sollutions_1_2", "CONSTRUCTION_1_2")

# Also the Artboard json:
# webflow.schunk.8208d3e53b97e3c7.js tries to load 693fc7740dd5dd0961acf31f_Artboard%201.json
# That js is a webflow chunk, which means saveweb2zip downloaded it into:
# cdn.prod.website-files.com/68f8983186a14adafbf05ee2/js/webflow.schunk.8208d3e53b97e3c7.js
# This JS file has a hardcoded path to the json file. Let's fix it in the JS file to point to the real CDN!

js_file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\cdn.prod.website-files.com\68f8983186a14adafbf05ee2\js\webflow.schunk.8208d3e53b97e3c7.js"
if os.path.exists(js_file_path):
    with open(js_file_path, "r", encoding="utf-8") as f:
        js_content = f.read()
    
    # Replace relative or root-relative paths to the json with absolute https cdn paths
    js_content = js_content.replace('"/cdn.prod.website-files.com', '"https://cdn.prod.website-files.com')
    js_content = js_content.replace('"/6914124133830bdd5408ad98/693fc7740dd5dd0961acf31f_Artboard%201.json"', '"https://cdn.prod.website-files.com/6914124133830bdd5408ad98/693fc7740dd5dd0961acf31f_Artboard%201.json"')
    
    with open(js_file_path, "w", encoding="utf-8") as f:
        f.write(js_content)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)

print("Fixed Zero Sollutions image and Artboard json.")
