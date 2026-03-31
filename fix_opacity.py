import os
path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html'

with open(path, encoding='utf-8') as f:
    text = f.read()

# I injected this style block:
'''
.strategy-circle.c4, .strategy-circle.c5, .strategy-circle.c6 {
    opacity: 0;
...
'''
# I just need to replace opacity: 0; with opacity: 1; for the circles themselves.
# The text inside them (.strategy-circle.c4 .text-desc) should still start at opacity: 0.

import re
# Find the exact block we injected and modify it
text = re.sub(
    r'\.strategy-circle\.c4, \.strategy-circle\.c5, \.strategy-circle\.c6 \{\s*opacity: 0;',
    r'.strategy-circle.c4, .strategy-circle.c5, .strategy-circle.c6 {\n    opacity: 1;',
    text,
    flags=re.MULTILINE
)

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated c4, c5, and c6 to opacity 1 in CSS!")
