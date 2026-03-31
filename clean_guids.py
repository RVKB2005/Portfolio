import os
import re

path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html'

with open(path, encoding='utf-8') as f:
    text = f.read()

# Current HTML has stuff like:
# <div data-w-id="c4-desk-uid" data-w-id="c4-uid" class="strategy-circle c4">
# We should clean this entirely by replacing all data-w-id attributes before the class name.

# Let's remove any existing data-w-id matching cX-desk-uid or cX-uid
text = re.sub(r'data-w-id="c\d-(desk-)?uid" ', '', text)

# Now, cleanly inject it exactly once
text = text.replace('class="strategy-circle c4"', 'data-w-id="c4-uid" class="strategy-circle c4"')
text = text.replace('class="strategy-circle c5"', 'data-w-id="c5-uid" class="strategy-circle c5"')
text = text.replace('class="strategy-circle c6"', 'data-w-id="c6-uid" class="strategy-circle c6"')

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)

print("Cleaned up duplicated data-w-id attributes for c4/c5/c6.")
