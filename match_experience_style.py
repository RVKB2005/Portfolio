"""
Make Technical Skills, Education, Interests all match Experience card style exactly.
Interests keeps paragraphs and tags but emojis removed.
"""
f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()

# ---- CARD 1: Technical Skills ----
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
print('[OK] Card 1 - Technical Skills')

# ---- CARD 2: Education ----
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
<p class="exp-desc">Class XII &bull; Central Board of Secondary Education</p>
</div>
<div class="experience-card">
<h4 class="exp-company">AISSE</h4>
<span class="exp-period">Velammal Vidyalaya Viraganoor &bull; Madurai &bull; 2021</span>
<p class="exp-desc">Class X &bull; Central Board of Secondary Education</p>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''
c = c[:c2s] + new_card2 + c[c3s:]
print('[OK] Card 2 - Education')

# ---- CARD 4: Interests (no emojis, same experience-card style) ----
c4s = c.find('<div class="scroll-card-item-v2 _4">')
img_pt = c.find('img-point-black-v2', c4s)
c4e = c.find('</div>', img_pt) + len('</div>')
new_card4 = '''<div class="scroll-card-item-v2 _4">
<div class="accent-text-v2">Interests</div>
<div class="experience-grid">
<div class="experience-card">
<h4 class="exp-company">Reading</h4>
<span class="exp-period">Books &amp; Literature</span>
<p class="exp-desc">I enjoy reading across genres &mdash; fiction, non-fiction, and technical books on software, blockchain, and systems design.</p>
</div>
<div class="experience-card">
<h4 class="exp-company">Keyboard (Music)</h4>
<span class="exp-period">Keyboard Instrument &bull; Basic to Intermediate</span>
<p class="exp-desc">Playing the keyboard gives me a creative outlet and helps develop discipline and pattern recognition alongside coding.</p>
</div>
<div class="experience-card">
<h4 class="exp-company">Problem Solving</h4>
<span class="exp-period">Logic &amp; Critical Thinking</span>
<p class="exp-desc">I love tackling analytical puzzles and logic challenges. This passion directly fuels my approach to software and system design.</p>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''
c = c[:c4s] + new_card4 + c[c4e:]
print('[OK] Card 4 - Interests (no emojis)')

# Verify
for tag in ['_1','_2','_3','_4']:
    idx=c.find(f'scroll-card-item-v2 {tag}')
    a=c.find('>',c.find('accent-text-v2',idx))+1
    print(f'  Card {tag} -> "{c[a:c.find("<",a)]}"')

f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','w',encoding='utf-8')
f.write(c)
f.close()
print('Saved.')
