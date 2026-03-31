import os
import re

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# Make sure all cdn. files and d3e54v103j8qbb.cloudfront.net use https://
# In case there are more formats like src="cdn..." or href="cdn..."
# Let's replace any instance of 'href="../cdn' completely
html = re.sub(r'href="[^"]*cdn\.prod\.website-files\.com', 'href="https://cdn.prod.website-files.com', html)
html = re.sub(r'src="[^"]*cdn\.prod\.website-files\.com', 'src="https://cdn.prod.website-files.com', html)

html = re.sub(r'href="[^"]*cdn\.jsdelivr\.net', 'href="https://cdn.jsdelivr.net', html)
html = re.sub(r'src="[^"]*cdn\.jsdelivr\.net', 'src="https://cdn.jsdelivr.net', html)

html = re.sub(r'href="[^"]*d3e54v103j8qbb\.cloudfront\.net', 'href="https://d3e54v103j8qbb.cloudfront.net', html)
html = re.sub(r'src="[^"]*d3e54v103j8qbb\.cloudfront\.net', 'src="https://d3e54v103j8qbb.cloudfront.net', html)

# Also remove crossorigin="anonymous" which trips up local file:// rendering sometimes
html = html.replace('crossorigin="anonymous"', '')

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)
print("Finished replacing all links to absolutely point to HTTPS.")
