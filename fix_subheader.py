import os

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# Replace the remaining ADM Design substring
html = html.replace("ADM Design and Build is a reliable interior designer & builder in Singapore", "I am a motivated and detail-oriented developer with a strong foundation in C, Java, Python, and MySQL")
html = html.replace("that provides integrated services for industrial / office & retail spaces.", "")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)
