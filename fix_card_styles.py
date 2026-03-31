"""
Fix Technical Skills, Education, and Interests to use the same
experience-card style (which user confirmed looks good).
"""
f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()

# ---- CARD 1: Technical Skills (currently _1) ----
c1s = c.find('<div class="scroll-card-item-v2 _1">')
c2s = c.find('<div class="scroll-card-item-v2 _2">')

new_card1 = '''<div class="scroll-card-item-v2 _1">
<div class="accent-text-v2">Technical Skills</div>
<div class="experience-grid">
<div class="experience-card">
<h4 class="exp-company">Frontend &amp; Mobile</h4>
<span class="exp-period">Web &amp; Cross-platform Development</span>
<p class="exp-desc">React &bull; Flutter &bull; HTML &bull; CSS</p>
</div>
<div class="experience-card">
<h4 class="exp-company">Programming Languages</h4>
<span class="exp-period">Core &amp; Scripting</span>
<p class="exp-desc">Java &bull; C &bull; Python</p>
</div>
<div class="experience-card">
<h4 class="exp-company">Database &amp; Blockchain</h4>
<span class="exp-period">Data Management &amp; Web3</span>
<p class="exp-desc">MySQL &bull; Blockchain Development</p>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''

c = c[:c1s] + new_card1 + c[c2s:]
print('[OK] Card 1 (Technical Skills) replaced')

# ---- CARD 2: Education (currently _2) ----
c2s = c.find('<div class="scroll-card-item-v2 _2">')
c3s = c.find('<div class="scroll-card-item-v2 _3">')

new_card2 = '''<div class="scroll-card-item-v2 _2">
<div class="accent-text-v2">Education</div>
<div class="experience-grid">
<div class="experience-card">
<h4 class="exp-company">B.Tech &ndash; Computer Science &amp; Business Systems</h4>
<span class="exp-period">Sri Sairam Engineering College &bull; Chennai &bull; 2023 &ndash; 2027</span>
<p class="exp-desc">Currently pursuing B.Tech in CSBS with a CGPA of 8.3.</p>
</div>
<div class="experience-card">
<h4 class="exp-company">AISSCE &ndash; Maths &amp; Computer Science</h4>
<span class="exp-period">Sunshine SSM Senior Secondary School &bull; Chennai &bull; 2023</span>
</div>
<div class="experience-card">
<h4 class="exp-company">AISSE</h4>
<span class="exp-period">Velammal Vidyalaya Viraganoor &bull; Madurai &bull; 2021</span>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''

c = c[:c2s] + new_card2 + c[c3s:]
print('[OK] Card 2 (Education) replaced')

# ---- CARD 4: Interests (currently _4) ----
c4s = c.find('<div class="scroll-card-item-v2 _4">')
# Find end of card 4
img_pt = c.find('img-point-black-v2', c4s)
c4e = c.find('</div>', img_pt) + len('</div>')

new_card4 = '''<div class="scroll-card-item-v2 _4">
<div class="accent-text-v2">Interests</div>
<div class="experience-grid">
<div class="experience-card">
<h4 class="exp-company">Reading</h4>
<span class="exp-period">Books &amp; Literature</span>
<p class="exp-desc">Fiction &bull; Non-fiction &bull; Technical Books</p>
</div>
<div class="experience-card">
<h4 class="exp-company">Music</h4>
<span class="exp-period">Keyboard Instrument</span>
<p class="exp-desc">Playing Keyboard (Basic &rarr; Intermediate Level)</p>
</div>
<div class="experience-card">
<h4 class="exp-company">Problem Solving</h4>
<span class="exp-period">Logic &amp; Critical Thinking</span>
<p class="exp-desc">Logical challenges, puzzles and analytical thinking</p>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''

c = c[:c4s] + new_card4 + c[c4e:]
print('[OK] Card 4 (Interests) replaced')

# Verify all cards
for tag in ['_1','_2','_3','_4']:
    idx=c.find(f'scroll-card-item-v2 {tag}')
    a=c.find('>',c.find('accent-text-v2',idx))+1
    print(f'  Card {tag} -> "{c[a:c.find("<",a)]}"')

f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','w',encoding='utf-8')
f.write(c)
f.close()
print('Saved.')
