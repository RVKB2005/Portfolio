"""
Precise About Me restructure:
- Replace only scroll-card-item-v2 _1 through _4 inner content
- Update 4 tab labels
- Add modern CSS styles
"""

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

original_len = len(html)
changes = 0

def rep(html, old, new, label):
    global changes
    if old in html:
        html = html.replace(old, new, 1)
        changes += 1
        print(f"  [OK] {label}")
    else:
        print(f"  [!!] MISS: {label}")
    return html

# ========================================================
# STEP 1: Update tab labels (left side navigation)
# Current: Summary | Technical Skills | Interests | Contact
# New:     Technical Skills | Interests | Education | Experience
# ========================================================
print("\n=== STEP 1: Tab labels ===")

# Tab 1: Summary -> Technical Skills
html = rep(html,
    '<div id="meta-ab" class="meta-about-black">Summary</div>',
    '<div id="meta-ab" class="meta-about-black">Technical Skills</div>',
    "Tab 1: Summary -> Technical Skills")

# Tab 2: Technical Skills -> Interests
html = rep(html,
    '<div class="meta-about-black">Technical Skills</div>',
    '<div class="meta-about-black">Interests</div>',
    "Tab 2: Technical Skills -> Interests")

# Tab 3: Interests -> Education
html = rep(html,
    '<div class="meta-about-black">Interests</div>',
    '<div class="meta-about-black">Education</div>',
    "Tab 3: Interests -> Education")

# Tab 4: Contact -> Experience
html = rep(html,
    '<div class="meta-about-black small">Contact</div>',
    '<div class="meta-about-black small">Experience</div>',
    "Tab 4: Contact -> Experience")

# ========================================================
# STEP 2: Replace Card 1 (Summary/counters) -> Technical Skills
# Current card ends just before scroll-card-item-v2 _2
# ========================================================
print("\n=== STEP 2: Card 1 - Technical Skills ===")

old_card1 = '<div class="scroll-card-item-v2 _1"><div class="accent-text-v2">Summary</div><div class="counter-wrapper-v2"><div class="counter-rell-black wwa"><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a789" class="counter-item-black _1"><div class="counter-text-black">8.3</div><div class="counter-title-black">CGPA<br>(Current)</div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a78e" class="counter-item-black _2"><div class="counter-text-black">1</div><div class="counter-title-black">Internships<br>Completed</div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a793" class="counter-item-black _3"><div class="stat-number-container"><div class="counter-text-black">1</div><div class="counter-text-black">st</div></div><div class="counter-title-black">Position in<br>Project Expo</div></div></div></div><img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'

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

html = rep(html, old_card1, new_card1, "Card 1 full replacement")

# ========================================================
# STEP 3: Replace Card 2 (our Values/skills) -> Interests
# ========================================================
print("\n=== STEP 3: Card 2 - Interests ===")

old_card2 = '<div class="scroll-card-item-v2 _2"><div class="accent-text-v2">our Values</div><div class="values-wrapper-v2"><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a79d" class="values-card-v2 _1"><div class="title-card-values-v2"><div class="values-card-title-v2">Languages</div><div class="description-text-v2">Proficient in<br>English, Tamil, and Hindi</div></div><div class="values-number-v2">01<br></div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7a8" class="values-card-v2 _2"><div class="title-card-values-v2"><div class="values-card-title-v2">Core Tech</div><div class="description-text-v2 value-card">C, Java, Python,<br>MySQL, HTML, CSS</div></div><div class="values-number-v2">02<br></div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7b3" class="values-card-v2 _3"><div class="title-card-values-v2"><div class="values-card-title-v2">Web &amp; App</div><div class="description-text-v2">React, Flutter, JavaScript</div></div><div class="values-number-v2">03<br></div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7bc" class="values-card-v2 _4"><div class="title-card-values-v2"><div class="values-card-title-v2">Blockchain</div><div class="description-text-v2">Web3, Solidity, Smart Contracts</div></div><div class="values-number-v2">04<br></div></div></div><img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'

new_card2 = '''<div class="scroll-card-item-v2 _2">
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

html = rep(html, old_card2, new_card2, "Card 2 full replacement")

# ========================================================
# STEP 4: Replace Card 3 (team images / Interests viz) -> Education
# The card 3 starts at: <div class="scroll-card-item-v2 _3">
# and ends before <div class="scroll-card-item-v2 _4">
# ========================================================
print("\n=== STEP 4: Card 3 - Education ===")

c3_start = html.find('<div class="scroll-card-item-v2 _3">')
c4_start = html.find('<div class="scroll-card-item-v2 _4">')

if c3_start != -1 and c4_start != -1:
    old_card3 = html[c3_start:c4_start]
    new_card3 = '''<div class="scroll-card-item-v2 _3">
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
    html = html[:c3_start] + new_card3 + html[c4_start:]
    changes += 1
    print("  [OK] Card 3 full replacement")
else:
    print(f"  [!!] MISS: Card 3/4 boundaries not found (c3={c3_start}, c4={c4_start})")

# ========================================================
# STEP 5: Replace Card 4 (founders/contact) -> Experience
# Find card 4 start and next section start
# ========================================================
print("\n=== STEP 5: Card 4 - Experience ===")

c4_start = html.find('<div class="scroll-card-item-v2 _4">')
# Card 4 end: find the closing </div> - it's followed by the mobile section or next wrapper
# Look for the scroll-rell-black-mob or some other section after
next_section = html.find('scroll-rell-black-mob', c4_start)
if next_section == -1:
    next_section = html.find('class="counter-rell-black-mob"', c4_start)
if next_section == -1:
    # find the <div that follows closing of card 4
    next_section = html.find('</div><div class="scroll-section-2-black">', c4_start)
if next_section == -1:
    next_section = html.find('<div class="scroll-section-2-black">', c4_start)

# Actually let's find it by finding the containing div's end
# The card 4 ends before the mobile version of the scroll section
# Search for mobile anchor after card 4
mob_anchor = html.find('scroll-mob', c4_start)
if mob_anchor == -1:
    mob_anchor = html.find('class="img-wrap-black"', c4_start)

print(f"  Card 4 starts at {c4_start}, next section at {next_section}, mob at {mob_anchor}")

if c4_start != -1:
    # Find the end of card 4 by looking for the closing pattern
    # Card 4 contains mof-image, let's find the next top-level section div after it
    # Walk forward to find </div> that closes scroll-card-item-v2 _4
    # Strategy: find img-point-black-v2 after c4_start and then find its enclosing </div>
    img_point = html.find('img-point-black-v2', c4_start)
    if img_point != -1:
        point_close = html.find('</div>', img_point)
        c4_end = point_close + len('</div>')
        old_card4 = html[c4_start:c4_end]
        new_card4 = '''<div class="scroll-card-item-v2 _4">
<div class="accent-text-v2">Experience</div>
<div class="experience-grid">
<div class="experience-card">
<h4 class="exp-company">Zero Sollutions</h4>
<span class="exp-period">Internship &bull; Feb 2024 &ndash; Mar 2024</span>
<p class="exp-desc">Built websites using HTML, CSS and JavaScript and completed a full web development project, gaining practical front-end experience.</p>
</div>
<div class="experience-card">
<h4 class="exp-company">dot cowork</h4>
<span class="exp-period">Internship &bull; Jun 2025 &ndash; Jul 2025</span>
<p class="exp-desc">Worked with CRM tools, managed inventory and attendance using Excel, and contributed to digital marketing campaigns.</p>
</div>
<div class="experience-card">
<h4 class="exp-company">SprintXplore Infotech Pvt Ltd</h4>
<span class="exp-period">Internship &bull; Jan 2026 &ndash; Present</span>
<p class="exp-desc">Developing DeFiScore, a decentralized credit scoring protocol integrating blockchain, smart contracts and zero-knowledge proofs.</p>
</div>
</div>
<img loading="lazy" src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20e7c3_point-icon.svg" alt="" class="img-point-black-v2"></div>'''
        html = html[:c4_start] + new_card4 + html[c4_end:]
        changes += 1
        print(f"  [OK] Card 4 replaced ({len(old_card4)} chars -> {len(new_card4)} chars)")
    else:
        print("  [!!] MISS: img-point-black-v2 not found after card 4")
else:
    print("  [!!] MISS: card 4 start not found")

# ========================================================
# STEP 6: Inject modern CSS styles into <head>
# ========================================================
print("\n=== STEP 6: CSS injection ===")

new_css = '''<style id="portfolio-custom-styles">
/* ===== Skills Grid ===== */
.skills-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 18px;
  margin-top: 22px;
}
.skill-cat-title {
  color: rgba(255,255,255,0.5);
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  margin: 0 0 10px 0;
  font-weight: 500;
}
.skill-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.skill-tag {
  display: inline-block;
  background: rgba(255,145,0,0.1);
  color: #ff9100;
  border: 1px solid rgba(255,145,0,0.25);
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 13px;
  font-weight: 500;
  letter-spacing: 0.3px;
}
/* ===== Interests ===== */
.interest-grid {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-top: 22px;
}
.interest-card {
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.08);
  padding: 18px 20px;
  border-radius: 12px;
}
.interest-title {
  color: white;
  font-size: 15px;
  margin: 0 0 6px 0;
  font-weight: 600;
}
.interest-desc {
  color: rgba(255,255,255,0.55);
  font-size: 13px;
  margin: 0;
  line-height: 1.5;
}
/* ===== Education Timeline ===== */
.timeline {
  display: flex;
  flex-direction: column;
  gap: 22px;
  margin-top: 22px;
}
.timeline-item {
  border-left: 2px solid #ff9100;
  padding-left: 18px;
}
.timeline-title {
  color: white;
  font-size: 14px;
  font-weight: 600;
  margin: 0 0 5px 0;
  line-height: 1.4;
}
.timeline-place {
  color: rgba(255,255,255,0.55);
  font-size: 12.5px;
  margin: 0 0 5px 0;
}
.timeline-year {
  color: #ff9100;
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 0.5px;
}
/* ===== Experience ===== */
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
@media (max-width: 768px) {
  .skills-grid { grid-template-columns: 1fr; }
}
</style>
'''

# Inject before closing </head>
html = html.replace('</head>', new_css + '</head>', 1)
changes += 1
print("  [OK] CSS injected into <head>")

print(f"\n=== DONE: {changes} changes. Size {original_len} -> {len(html)} ===")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)

print("File saved.")
