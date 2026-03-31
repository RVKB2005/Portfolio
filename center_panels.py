"""
Centering Technical Skills, Education, and Interests perfectly.
To ensure the content sits exactly in the middle of the available scrolling panel real estate,
we apply a flex centering approach to the grids.
"""
f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()

# Remove the failed padding hack
c = c.replace('''/* ===== Technical Skills card vertical centering ===== */
.scroll-card-item-v2._1 {
  padding-top: 100px;
}''', '')

# Apply a new CSS rule that forces vertical centering in the scroll cards
css_marker = '<style id="portfolio-custom-styles">'
new_css_to_add = '''
/* Force Vertical Centering for all custom cards */
.scroll-card-item-v2._1,
.scroll-card-item-v2._2,
.scroll-card-item-v2._4 {
  display: flex !important;
  flex-direction: column !important;
  justify-content: center !important;
  padding-top: 0 !important;
}

/* Ensure the grid doesn't scrunch up */
.experience-grid {
  margin-top: 30px; /* Space between title and cards */
}
'''
if "Force Vertical Centering" not in c:
    c = c.replace(css_marker, css_marker + new_css_to_add)

f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','w',encoding='utf-8')
f.write(c)
f.close()
print('Center applied.')
