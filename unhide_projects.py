"""
Script to unhide the section-3 (Projects) content.
Webflow's scroll animation is keeping `opacity: 0` because we might have messed with the triggers.
We will strip the `style="opacity:0"` from the relevant divs in section-3.
"""
f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()

# Find section 3 start
s3_start = c.find('<div data-w-id="740b4779-8d95-53c8-a13c-ed2531866edf" class="section-3">')
if s3_start != -1:
    s3_end = c.find('</section>', s3_start)
    if s3_end == -1: s3_end = c.find('<div class="section-4">', s3_start)
    if s3_end == -1: s3_end = len(c)
    
    # Extract the section 3 HTML
    s3_html = c[s3_start:s3_end]
    
    # Replace inline opacity:0 with opacity:1 (or remove style completely if it's the only thing)
    s3_html = s3_html.replace('style="opacity:0"', 'style="opacity:1"')
    
    # Put it back
    c = c[:s3_start] + s3_html + c[s3_end:]
    
    f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','w',encoding='utf-8')
    f.write(c)
    f.close()
    print("Opacity fixed for section 3.")
else:
    print("Section 3 not found.")
