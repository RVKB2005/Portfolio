import os

path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html'
with open(path, encoding='utf-8') as f:
    content = f.read()

content = content.replace('href="https://cdn', 'href="../cdn')
content = content.replace('src="https://cdn', 'src="../cdn')
content = content.replace('src="https://d3e54v103j8qbb', 'src="../d3e54v103j8qbb')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print('Reverted CDN links to local relative paths.')
