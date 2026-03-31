"""
Restore cards _1, _2, _4 to pre-fix_card_styles.py format.
Card _3 (Experience) stays unchanged.
"""
f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()

# ---- CARD 1: Technical Skills -> restore skills-grid ----
c1s = c.find('<div class="scroll-card-item-v2 _1">')
c2s = c.find('<div class="scroll-card-item-v2 _2">')

new_card1 = '''<div class="scroll-card-item-v2 _1">
<div class="accent-text-v2">Technical Skills</div>
<div class="skills-grid">
<div class="skill-category">
<h4 class="skill-cat-title">Frontend</h4>
<div class="skill-tags">
<span class="skill-tag">React</span>
<span class="skill-tag">Flutter</span>
<span class="skill-tag">HTML</span>
<span class="skill-tag">CSS</span>
</div>
</div>
<div class="skill-category">
<h4 class="skill-cat-title">Programming</h4>
<div class="skill-tags">
<span class="skill-tag">Java</span>
<span class="skill-tag">C</span>
<span class="skill-tag">Python</span>
</div>
</div>
<div class="skill-category">
<h4 class="skill-cat-title">Database</h4>
<div class="skill-tags">
<span class="skill-tag">MySQL</span>
</div>
</div>
<div class="skill-category">
<h4 class="skill-cat-title">Blockchain</h4>
<div class="skill-tags">
<span class="skill-tag">Blockchain Dev</span>
</div>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''

c = c[:c1s] + new_card1 + c[c2s:]
print('[OK] Card 1 restored to skills-grid')

# ---- CARD 2: Education -> restore timeline ----
c2s = c.find('<div class="scroll-card-item-v2 _2">')
c3s = c.find('<div class="scroll-card-item-v2 _3">')

new_card2 = '''<div class="scroll-card-item-v2 _2">
<div class="accent-text-v2">Education</div>
<div class="timeline">
<div class="timeline-item">
<h4 class="timeline-title">B.Tech &ndash; Computer Science and Business Systems</h4>
<p class="timeline-place">Sri Sairam Engineering College &bull; Chennai</p>
<span class="timeline-year">2023 &ndash; 2027</span>
</div>
<div class="timeline-item">
<h4 class="timeline-title">AISSCE &ndash; Maths &amp; Computer Science</h4>
<p class="timeline-place">Sunshine SSM Senior Secondary School &bull; Chennai</p>
<span class="timeline-year">2023</span>
</div>
<div class="timeline-item">
<h4 class="timeline-title">AISSE</h4>
<p class="timeline-place">Velammal Vidyalaya Viraganoor &bull; Madurai</p>
<span class="timeline-year">2021</span>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''

c = c[:c2s] + new_card2 + c[c3s:]
print('[OK] Card 2 restored to timeline')

# ---- CARD 4: Interests -> restore interest-grid ----
c4s = c.find('<div class="scroll-card-item-v2 _4">')
img_pt = c.find('img-point-black-v2', c4s)
c4e = c.find('</div>', img_pt) + len('</div>')

new_card4 = '''<div class="scroll-card-item-v2 _4">
<div class="accent-text-v2">Interests</div>
<div class="interest-grid">
<div class="interest-card">
<h4 class="interest-title">Reading</h4>
<p class="interest-desc">Fiction &bull; Non-fiction &bull; Technical Books</p>
</div>
<div class="interest-card">
<h4 class="interest-title">Music</h4>
<p class="interest-desc">Playing Keyboard (Basic &rarr; Intermediate)</p>
</div>
<div class="interest-card">
<h4 class="interest-title">Problem Solving</h4>
<p class="interest-desc">Logical thinking, puzzles and analytical challenges</p>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''

c = c[:c4s] + new_card4 + c[c4e:]
print('[OK] Card 4 restored to interest-grid')

# Verify
for tag in ['_1','_2','_3','_4']:
    idx=c.find(f'scroll-card-item-v2 {tag}')
    a=c.find('>',c.find('accent-text-v2',idx))+1
    print(f'  Card {tag} -> "{c[a:c.find("<",a)]}"')

f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','w',encoding='utf-8')
f.write(c)
f.close()
print('Saved.')
