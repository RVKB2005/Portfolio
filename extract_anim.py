import os

js_path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\cdn.prod.website-files.com\68f8983186a14adafbf05ee2\js\webflow.schunk.a9ed517300d74e6d.js'

with open(js_path, encoding='utf-8', errors='ignore') as f:
    js = f.read()

idx_a2 = js.find('"a-2":{id:"a-2"')
if idx_a2 >= 0:
    idx_a2_end = js.find('createdOn:', idx_a2)
    idx_a2_end = js.find('}', idx_a2_end) + 1
    with open('a2.txt', 'w', encoding='utf-8') as f:
        f.write(js[idx_a2:idx_a2_end])
    print('Found a-2')

idx_a22 = js.find('"a-22":{id:"a-22"')
if idx_a22 >= 0:
    idx_a22_end = js.find('createdOn:', idx_a22)
    idx_a22_end = js.find('}', idx_a22_end) + 1
    with open('a22.txt', 'w', encoding='utf-8') as f:
        f.write(js[idx_a22:idx_a22_end])
    print('Found a-22')
