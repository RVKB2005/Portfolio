"""
Make all 4 panels uniform in content density:
- Technical Skills: expand descriptions to match Experience length
- Education: remove CGPA, ensure similar text volume per card
- Interests: keep as-is (already good)
- Experience: untouched reference
"""
f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()

# ---- CARD 1: Technical Skills — expand descriptions ----
c1s = c.find('<div class="scroll-card-item-v2 _1">')
c2s = c.find('<div class="scroll-card-item-v2 _2">')
new_card1 = '''<div class="scroll-card-item-v2 _1">
<div class="accent-text-v2">Technical Skills</div>
<div class="experience-grid">
<div class="experience-card">
<h4 class="exp-company">Frontend &amp; Mobile</h4>
<span class="exp-period">Web &amp; Cross-platform Development</span>
<p class="exp-desc">Built projects and interfaces using React for web and Flutter for mobile. Solid foundation in HTML and CSS for responsive design.</p>
</div>
<div class="experience-card">
<h4 class="exp-company">Programming Languages</h4>
<span class="exp-period">Core &amp; Scripting</span>
<p class="exp-desc">Proficient in Java for object-oriented development, C for systems-level programming, and Python for scripting and automation tasks.</p>
</div>
<div class="experience-card">
<h4 class="exp-company">Database &amp; Blockchain</h4>
<span class="exp-period">Data Management &amp; Web3</span>
<p class="exp-desc">Hands-on experience with MySQL for relational database design and blockchain development including smart contracts and decentralised protocols.</p>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''
c = c[:c1s] + new_card1 + c[c2s:]
print('[OK] Card 1 - Technical Skills (expanded)')

# ---- CARD 2: Education — remove CGPA, keep similar length ----
c2s = c.find('<div class="scroll-card-item-v2 _2">')
c3s = c.find('<div class="scroll-card-item-v2 _3">')
new_card2 = '''<div class="scroll-card-item-v2 _2">
<div class="accent-text-v2">Education</div>
<div class="experience-grid">
<div class="experience-card">
<h4 class="exp-company">B.Tech &ndash; Computer Science &amp; Business Systems</h4>
<span class="exp-period">Sri Sairam Engineering College &bull; Chennai &bull; 2023 &ndash; 2027</span>
<p class="exp-desc">Currently pursuing B.Tech in CSBS, gaining expertise in software engineering, business systems, and emerging technologies.</p>
</div>
<div class="experience-card">
<h4 class="exp-company">AISSCE &ndash; Maths &amp; Computer Science</h4>
<span class="exp-period">Sunshine SSM Senior Secondary School &bull; Chennai &bull; 2023</span>
<p class="exp-desc">Completed Class XII under the Central Board of Secondary Education, focusing on Mathematics and Computer Science.</p>
</div>
<div class="experience-card">
<h4 class="exp-company">AISSE</h4>
<span class="exp-period">Velammal Vidyalaya Viraganoor &bull; Madurai &bull; 2021</span>
<p class="exp-desc">Completed Class X under the Central Board of Secondary Education with a broad academic foundation.</p>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''
c = c[:c2s] + new_card2 + c[c3s:]
print('[OK] Card 2 - Education (CGPA removed, descriptions balanced)')

# Verify
for tag in ['_1','_2','_3','_4']:
    idx=c.find(f'scroll-card-item-v2 {tag}')
    a=c.find('>',c.find('accent-text-v2',idx))+1
    print(f'  Card {tag} -> "{c[a:c.find("<",a)]}"')

f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','w',encoding='utf-8')
f.write(c)
f.close()
print('Saved.')
