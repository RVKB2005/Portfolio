import os
import re

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# Replace local relative CDNs to use absolute https:// links so opening the HTML file natively works.
html = html.replace('href="../cdn', 'href="https://cdn')
html = html.replace('src="../cdn', 'src="https://cdn')
html = html.replace('src="../d3e54v103j8qbb.cloudfront.net', 'src="https://d3e54v103j8qbb.cloudfront.net')

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)
