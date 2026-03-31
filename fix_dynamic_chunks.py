import os

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# The user is getting 404s for:
# cdn.jsdelivr.net/npm/%40finsweet/attributes%402/dist/chunk-J3PPETVR.js
# This is because attributes.js tries to dynamically import chunks, 
# but saveweb2zip didn't download those chunks. So they 404 locally.

# We need to change the src of attributes.js back to absolute https:// so it loads chunks from the real CDN!
html = html.replace('src="../cdn.jsdelivr.net/npm/%40finsweet/attributes%402/attributes.js"', 'src="https://cdn.jsdelivr.net/npm/@finsweet/attributes@2/attributes.js"')

# Let's do the same for the hamburger icon if it's there
html = html.replace('href="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf060bb_hamburger-menu-svgrepo-com.svg"', 'href="https://cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf060bb_hamburger-menu-svgrepo-com.svg"')
html = html.replace('src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf060bb_hamburger-menu-svgrepo-com.svg"', 'src="https://cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf060bb_hamburger-menu-svgrepo-com.svg"')


with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)
print("Pointed missing dynamic chunks back to real CDN.")
