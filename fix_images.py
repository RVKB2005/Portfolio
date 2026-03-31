import os

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# Fix the image source paths that were accidentally renamed during text replacement
# "PLANNING" -> "SprintXplore"
html = html.replace("im-SprintXplore", "im-PLANNING")

# "DESIGNING" -> "dot cowork"
# Also accounting for URL encoding spaces
html = html.replace("im-dot cowork", "im-DESIGNING")
html = html.replace("im-dot%20cowork", "im-DESIGNING")

# "CONSTRUCTION" -> "Zero Sollutions"
html = html.replace("Zero Sollutions 1_2", "CONSTRUCTION 1_2")
html = html.replace("Zero%20Sollutions%201_2", "CONSTRUCTION%201_2")

# "MANAGEMENT" -> "Future Goals"
html = html.replace("Future Goals_2", "MANAGEMENT_2")
html = html.replace("Future%20Goals_2", "MANAGEMENT_2")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)
print("Fixed image path strings inside HTML.")
