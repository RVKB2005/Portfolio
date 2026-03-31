import os

path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\cdn.prod.website-files.com\68f8983186a14adafbf05ee2\js\webflow.schunk.a9ed517300d74e6d.js'

with open(path, encoding='utf-8', errors='ignore') as f:
    js = f.read()

# I need to add 'c4-uid', 'c5-uid', 'c6-uid' as selectorGuids to the injected Webflow IX2 data.
# Replace the selectorGuids so they actually match 'c4-uid' etc. 

# Notice earlier we literally cloned c1/c2 state, meaning our extra circles have c1/c2's selectorGuids!
# e.g., selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","03cf502b-8a02-ae4c-0165-0cc0863a7d3c"]
# Let's replace those copied Guids with 'c4-uid' 
js = js.replace('selector:".strategy-circle.c4",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","03cf502b-8a02-ae4c-0165-0cc0863a7d3c"]', 'selector:".strategy-circle.c4",selectorGuids:["c4-uid"]')
js = js.replace('selector:".strategy-circle.c5",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","03cf502b-8a02-ae4c-0165-0cc0863a7d3c"]', 'selector:".strategy-circle.c5",selectorGuids:["c5-uid"]')
js = js.replace('selector:".strategy-circle.c6",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","03cf502b-8a02-ae4c-0165-0cc0863a7d3c"]', 'selector:".strategy-circle.c6",selectorGuids:["c6-uid"]')

# We also cloned c2's state for the rotations in a-22, let's fix that
js = js.replace('selector:".strategy-circle.c4",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","b99ac27b-7735-590c-82e1-4a0761afb68a"]', 'selector:".strategy-circle.c4",selectorGuids:["c4-uid"]')
js = js.replace('selector:".strategy-circle.c5",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","b99ac27b-7735-590c-82e1-4a0761afb68a"]', 'selector:".strategy-circle.c5",selectorGuids:["c5-uid"]')
js = js.replace('selector:".strategy-circle.c6",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","b99ac27b-7735-590c-82e1-4a0761afb68a"]', 'selector:".strategy-circle.c6",selectorGuids:["c6-uid"]')


with open(path, 'w', encoding='utf-8') as f:
    f.write(js)

print('Patched webflow.schunk.a9ed517300d74e6d.js directly with proper data-w-id selectorGuids for c4, c5 and c6.')
