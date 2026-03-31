"""
Redesign Technical Skills, Education, and Interests with:
- Variety in layout (not cookie-cutter)
- Better space usage (fill empty areas)
- Consistent dark UI feel matching surroundings
"""
f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()

# =========================================================
# CARD 1: Technical Skills
# Design: All 8 skills as individual full-width rows with
# category dot + name + short label. Fills space naturally.
# =========================================================
c1s = c.find('<div class="scroll-card-item-v2 _1">')
c2s = c.find('<div class="scroll-card-item-v2 _2">')

new_card1 = '''<div class="scroll-card-item-v2 _1">
<div class="accent-text-v2">Technical Skills</div>
<div class="skill-list">
<div class="skill-row">
<span class="skill-dot" style="background:#ff9100"></span>
<span class="skill-name">React</span>
<span class="skill-label">Frontend Framework</span>
</div>
<div class="skill-row">
<span class="skill-dot" style="background:#ff9100"></span>
<span class="skill-name">Flutter</span>
<span class="skill-label">Cross-platform Mobile</span>
</div>
<div class="skill-row">
<span class="skill-dot" style="background:#ffb347"></span>
<span class="skill-name">HTML &amp; CSS</span>
<span class="skill-label">Web Fundamentals</span>
</div>
<div class="skill-row">
<span class="skill-dot" style="background:#fff"></span>
<span class="skill-name">Java</span>
<span class="skill-label">Core OOP Language</span>
</div>
<div class="skill-row">
<span class="skill-dot" style="background:#fff"></span>
<span class="skill-name">C</span>
<span class="skill-label">Systems Programming</span>
</div>
<div class="skill-row">
<span class="skill-dot" style="background:#ffb347"></span>
<span class="skill-name">Python</span>
<span class="skill-label">Scripting &amp; Automation</span>
</div>
<div class="skill-row">
<span class="skill-dot" style="background:#ff9100"></span>
<span class="skill-name">MySQL</span>
<span class="skill-label">Relational Database</span>
</div>
<div class="skill-row">
<span class="skill-dot" style="background:#ff9100"></span>
<span class="skill-name">Blockchain Dev</span>
<span class="skill-label">Web3 &amp; Smart Contracts</span>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''

c = c[:c1s] + new_card1 + c[c2s:]
print('[OK] Card 1 (Technical Skills) redesigned')

# =========================================================
# CARD 2: Education
# Design: Richer timeline items with more descriptive content,
# stacked layout that fills space, orange year badge style
# =========================================================
c2s = c.find('<div class="scroll-card-item-v2 _2">')
c3s = c.find('<div class="scroll-card-item-v2 _3">')

new_card2 = '''<div class="scroll-card-item-v2 _2">
<div class="accent-text-v2">Education</div>
<div class="edu-timeline">
<div class="edu-item">
<div class="edu-year-badge">2023 &ndash; 2027</div>
<h4 class="edu-degree">B.Tech in Computer Science &amp; Business Systems</h4>
<div class="edu-school">Sri Sairam Engineering College &bull; Chennai</div>
<div class="edu-detail">Current CGPA: 8.3 &nbsp;&bull;&nbsp; Second Year</div>
</div>
<div class="edu-item">
<div class="edu-year-badge">2023</div>
<h4 class="edu-degree">AISSCE &ndash; Maths &amp; Computer Science</h4>
<div class="edu-school">Sunshine SSM Senior Secondary School &bull; Chennai</div>
<div class="edu-detail">Class XII &nbsp;&bull;&nbsp; Central Board of Secondary Education</div>
</div>
<div class="edu-item">
<div class="edu-year-badge">2021</div>
<h4 class="edu-degree">AISSE</h4>
<div class="edu-school">Velammal Vidyalaya Viraganoor &bull; Madurai</div>
<div class="edu-detail">Class X &nbsp;&bull;&nbsp; Central Board of Secondary Education</div>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''

c = c[:c2s] + new_card2 + c[c3s:]
print('[OK] Card 2 (Education) redesigned')

# =========================================================
# CARD 4: Interests
# Design: Larger visual blocks with icon emojis + expanded
# descriptions, 3 items fill the entire panel height
# =========================================================
c4s = c.find('<div class="scroll-card-item-v2 _4">')
img_pt = c.find('img-point-black-v2', c4s)
c4e = c.find('</div>', img_pt) + len('</div>')

new_card4 = '''<div class="scroll-card-item-v2 _4">
<div class="accent-text-v2">Interests</div>
<div class="interest-blocks">
<div class="interest-block">
<div class="interest-icon-row">
<span class="interest-emoji">&#128218;</span>
<h4 class="interest-block-title">Reading</h4>
</div>
<p class="interest-block-desc">I enjoy reading across genres &mdash; from fiction and non-fiction to technical books on software, blockchain, and systems design. Reading helps me stay curious and think broadly.</p>
<div class="interest-tags">
<span class="itag">Fiction</span>
<span class="itag">Non-fiction</span>
<span class="itag">Technical Books</span>
</div>
</div>
<div class="interest-block">
<div class="interest-icon-row">
<span class="interest-emoji">&#127929;</span>
<h4 class="interest-block-title">Keyboard (Music)</h4>
</div>
<p class="interest-block-desc">I play the keyboard instrument at a basic to intermediate level. Music gives me a creative outlet and helps me develop discipline and pattern recognition alongside coding.</p>
<div class="interest-tags">
<span class="itag">Basic &rarr; Intermediate</span>
<span class="itag">Classical Style</span>
</div>
</div>
<div class="interest-block">
<div class="interest-icon-row">
<span class="interest-emoji">&#129504;</span>
<h4 class="interest-block-title">Problem Solving</h4>
</div>
<p class="interest-block-desc">I love tackling analytical puzzles, logic challenges, and algorithm problems. This passion directly fuels my approach to software development and system design.</p>
<div class="interest-tags">
<span class="itag">Puzzles</span>
<span class="itag">Algorithms</span>
<span class="itag">Logic</span>
</div>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''

c = c[:c4s] + new_card4 + c[c4e:]
print('[OK] Card 4 (Interests) redesigned')

# =========================================================
# Update the CSS with new styles (replace old style block)
# =========================================================
old_css_marker = '<style id="portfolio-custom-styles">'
new_css = '''<style id="portfolio-custom-styles">
/* ===== Technical Skills: skill-list rows ===== */
.skill-list {
  display: flex;
  flex-direction: column;
  gap: 0;
  margin-top: 18px;
}
.skill-row {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 12px 0;
  border-bottom: 1px solid rgba(255,255,255,0.06);
}
.skill-row:last-child { border-bottom: none; }
.skill-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  flex-shrink: 0;
}
.skill-name {
  color: #fff;
  font-size: 14px;
  font-weight: 600;
  min-width: 130px;
}
.skill-label {
  color: rgba(255,255,255,0.4);
  font-size: 12px;
  letter-spacing: 0.3px;
}

/* ===== Education: rich timeline ===== */
.edu-timeline {
  display: flex;
  flex-direction: column;
  gap: 24px;
  margin-top: 18px;
}
.edu-item {
  padding: 16px 18px;
  background: rgba(255,255,255,0.03);
  border-left: 3px solid #ff9100;
  border-radius: 0 8px 8px 0;
}
.edu-year-badge {
  display: inline-block;
  background: rgba(255,145,0,0.15);
  color: #ff9100;
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 1px;
  padding: 3px 10px;
  border-radius: 20px;
  margin-bottom: 8px;
}
.edu-degree {
  color: #fff;
  font-size: 14px;
  font-weight: 600;
  margin: 0 0 5px 0;
  line-height: 1.4;
}
.edu-school {
  color: rgba(255,255,255,0.5);
  font-size: 12.5px;
  margin-bottom: 4px;
}
.edu-detail {
  color: rgba(255,255,255,0.3);
  font-size: 11.5px;
  letter-spacing: 0.2px;
}

/* ===== Interests: rich blocks ===== */
.interest-blocks {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-top: 18px;
}
.interest-block {
  padding: 16px 18px;
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.07);
  border-radius: 10px;
}
.interest-icon-row {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 8px;
}
.interest-emoji {
  font-size: 20px;
  line-height: 1;
}
.interest-block-title {
  color: #fff;
  font-size: 15px;
  font-weight: 600;
  margin: 0;
}
.interest-block-desc {
  color: rgba(255,255,255,0.45);
  font-size: 12.5px;
  line-height: 1.65;
  margin: 0 0 10px 0;
}
.interest-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.itag {
  display: inline-block;
  background: rgba(255,145,0,0.1);
  color: #ff9100;
  border: 1px solid rgba(255,145,0,0.2);
  padding: 3px 10px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 500;
}

/* ===== Experience cards (unchanged) ===== */
.experience-grid {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-top: 22px;
}
.experience-card {
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.08);
  padding: 18px 20px;
  border-radius: 12px;
}
.exp-company {
  color: white;
  font-size: 15px;
  font-weight: 600;
  margin: 0 0 5px 0;
}
.exp-period {
  display: block;
  color: #ff9100;
  font-size: 12px;
  font-weight: 500;
  margin-bottom: 9px;
  letter-spacing: 0.3px;
}
.exp-desc {
  color: rgba(255,255,255,0.55);
  font-size: 13px;
  margin: 0;
  line-height: 1.6;
}
</style>
'''

css_end = c.find('</style>', c.find(old_css_marker)) + len('</style>')
c = c[:c.find(old_css_marker)] + new_css + c[css_end:]
print('[OK] CSS replaced with new layouts')

# Verify
for tag in ['_1','_2','_3','_4']:
    idx=c.find(f'scroll-card-item-v2 {tag}')
    a=c.find('>',c.find('accent-text-v2',idx))+1
    print(f'  Card {tag} -> "{c[a:c.find("<",a)]}"')

f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','w',encoding='utf-8')
f.write(c)
f.close()
print('Saved.')
