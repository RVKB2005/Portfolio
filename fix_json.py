import os

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# Fix the Artboard JSON path inside index.html
# It is defined as: data-src="../cdn.prod.website-files.com/6914124133830bdd5408ad98/693fc7740dd5dd0961acf31f_Artboard%201.json"
html = html.replace('data-src="../cdn.prod.website-files.com/6914124133830bdd5408ad98/693fc7740dd5dd0961acf31f_Artboard%201.json"', 'data-src="https://cdn.prod.website-files.com/6914124133830bdd5408ad98/693fc7740dd5dd0961acf31f_Artboard%201.json"')
html = html.replace('data-src="https://cdn.prod.website-files.com/6914124133830bdd5408ad98/693fc7740dd5dd0961acf31f_Artboard%201.json"', 'data-src="https://cdn.prod.website-files.com/6914124133830bdd5408ad98/693fc7740dd5dd0961acf31f_Artboard%201.json"')

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)
print("Fixed Artboard json path inside index.html")
