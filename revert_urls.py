import os

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

html = html.replace('href="https://cdn.prod.website-files.com', 'href="../cdn.prod.website-files.com')
html = html.replace('src="https://cdn.prod.website-files.com', 'src="../cdn.prod.website-files.com')

html = html.replace('href="https://cdn.jsdelivr.net', 'href="../cdn.jsdelivr.net')
html = html.replace('src="https://cdn.jsdelivr.net', 'src="../cdn.jsdelivr.net')

html = html.replace('href="https://d3e54v103j8qbb.cloudfront.net', 'href="../d3e54v103j8qbb.cloudfront.net')
html = html.replace('src="https://d3e54v103j8qbb.cloudfront.net', 'src="../d3e54v103j8qbb.cloudfront.net')

# Also revert the Swiper CDN link from fix_cors
html = html.replace('href="https://unpkg.com/swiper@11/swiper-bundle.min.css"', 'href="../unpkg.com/swiper@11/swiper-bundle.min.css"')
html = html.replace('src="https://unpkg.com/swiper@11/swiper-bundle.min.js"', 'src="../unpkg.com/swiper@11/swiper-bundle.min.js"')

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)
print("Reverted to local folder paths")
