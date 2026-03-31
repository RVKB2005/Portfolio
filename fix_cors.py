import os
import re

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# Fix CORS by replacing protocol-less URLs with https:// 
# Or by just relying on a local web server (which the user was previously trying)

# The user is opening file:/// directly in Chrome, which blocks cross-origin requests for file://
# To fix this, let's prepend https: to external scripts that start with //
html = re.sub(r'href="//', 'href="https://', html)
html = re.sub(r'src="//', 'src="https://', html)

# The console logs show errors like: file:///C:/Users/RVKB/Downloads/saveweb2zip-com-www-admdesign-com-sg/cdn.prod.website-files.com/...
# Because they were saved by a tool that downloaded the assets locally, but the paths in HTML might be pointing to:
# src="../cdn.prod.website-files.com/..." or similar, which browser interpret relative to the file.
# Let's check how the CSS/JS are linked.

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)
