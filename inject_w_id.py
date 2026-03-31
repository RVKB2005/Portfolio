import os

path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html'

with open(path, encoding='utf-8') as f:
    text = f.read()

# Desktop instances
text = text.replace('<div class="strategy-circle c4">', '<div data-w-id="c4-desk-uid" class="strategy-circle c4">')
text = text.replace('<div class="strategy-circle c5">', '<div data-w-id="c5-desk-uid" class="strategy-circle c5">')
text = text.replace('<div class="strategy-circle c6">', '<div data-w-id="c6-desk-uid" class="strategy-circle c6">')

# Wait, the earlier script might have placed them with slightly different spacing.
# Let's cleanly enforce data-w-id via string replacement on exact known strings in index.html

import re

# We can find all class="strategy-circle c4" and prefix data-w-id
text = re.sub(r'class="strategy-circle c4"', r'data-w-id="c4-uid" class="strategy-circle c4"', text)
text = re.sub(r'class="strategy-circle c5"', r'data-w-id="c5-uid" class="strategy-circle c5"', text)
text = re.sub(r'class="strategy-circle c6"', r'data-w-id="c6-uid" class="strategy-circle c6"', text)

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)

print("Injected data-w-id to all c4, c5 and c6 circles in index.html")
