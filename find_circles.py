path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html'
with open(path, encoding='utf-8') as f:
    lines = f.readlines()

# Find the strategy-container section (certifications)
# Looking for the section-4 div, strategy-container, and mobile-three-cricle
for i, line in enumerate(lines, 1):
    if any(kw in line for kw in ['section-4', 'strategy-container', 'mobile-three-cricle', 'stra-title', 'ico-stra', 'skip-button-circle', 'three-circle-mobs']):
        print(f"Line {i}: {line.rstrip()[:150]}")
