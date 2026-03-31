import os

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# Fix the image source paths that were accidentally renamed during text replacement
# "CONSTRUCTION" -> "Zero Sollutions"
# Let's be thorough
html = html.replace("Zero_Sollutions", "CONSTRUCTION")
html = html.replace("Zero%20Sollutions", "CONSTRUCTION")
html = html.replace("Zero Sollutions", "CONSTRUCTION")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)
print("Fixed Zero Sollutions image paths inside HTML.")

# Fix the Artboard json path in the JS file
js_dir = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\cdn.prod.website-files.com\68f8983186a14adafbf05ee2\js"

for filename in os.listdir(js_dir):
    if filename.endswith(".js"):
        js_file_path = os.path.join(js_dir, filename)
        with open(js_file_path, "r", encoding="utf-8") as f:
            js_content = f.read()
        
        if "Artboard" in js_content or "693fc7740dd5dd0961acf31f" in js_content:
            # Look for relative paths to the json and make them absolute
            js_content = js_content.replace('"/cdn.prod.website-files.com', '"https://cdn.prod.website-files.com')
            js_content = js_content.replace('"/6914124133830bdd5408ad98', '"https://cdn.prod.website-files.com/6914124133830bdd5408ad98')
            js_content = js_content.replace("'cdn.prod.website-files.com", "'https://cdn.prod.website-files.com")
            
            with open(js_file_path, "w", encoding="utf-8") as f:
                f.write(js_content)
            print(f"Fixed Artboard JSON path in {filename}")
