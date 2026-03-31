import re

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

count = 0

def safe_replace(html, old, new, label=""):
    global count
    if old in html:
        html = html.replace(old, new)
        count += 1
        print(f"  OK: {label}")
    else:
        print(f"  MISS: {label}")
    return html

# ========================================================================
# 1) About Me tabs: Reorder to Technical Skills, Interests, Education, Experience
#    Currently: Technical Skills, Interests, Contact
#    Change: Contact -> Education (3rd tab), then we need a 4th tab for Experience
# ========================================================================
# Change the 3rd tab label "Contact" -> "Education"  
html = safe_replace(html,
    'meta-about-black small">Contact',
    'meta-about-black small">Education',
    "Tab 3: Contact -> Education")

# Also change the mobile version tab 3
html = safe_replace(html,
    'meta-about-black">Contact',
    'meta-about-black">Education',
    "Tab 3 mob: Contact -> Education")

# ========================================================================
# 2) About Me: Technical Skills cards - expand with all requested skills
#    Current cards: Languages(01), Core Tech(02), Web & App(03), Blockchain(04)
#    New: React(01), Flutter(02), HTML&CSS(03), Java & C(04), MySQL & Python(05), Blockchain(06)
# ========================================================================
# Desktop version
html = safe_replace(html,
    'values-card-title-v2">Languages</div><div class="description-text-v2">Proficient in<br>English, Tamil, and Hindi',
    'values-card-title-v2">React</div><div class="description-text-v2">Frontend Framework',
    "Card 1: Languages -> React")

html = safe_replace(html,
    'values-card-title-v2">Core Tech</div><div class="description-text-v2 value-card">C, Java, Python,<br>MySQL, HTML, CSS',
    'values-card-title-v2">Flutter</div><div class="description-text-v2 value-card">Cross-platform Mobile Dev',
    "Card 2: Core Tech -> Flutter")

html = safe_replace(html,
    'values-card-title-v2">Web &amp; App</div><div class="description-text-v2">React, Flutter, JavaScript',
    'values-card-title-v2">HTML &amp; CSS</div><div class="description-text-v2">Web Fundamentals',
    "Card 3: Web&App -> HTML&CSS")

html = safe_replace(html,
    'values-card-title-v2">Blockchain</div><div class="description-text-v2">Web3, Solidity, Smart Contracts</div></div><div class="values-number-v2">04',
    'values-card-title-v2">Java &amp; C</div><div class="description-text-v2">Core Programming Languages</div></div><div class="values-number-v2">04',
    "Card 4: Blockchain -> Java & C")

# Add cards 05 and 06 after the 04 card (find the closing of card 4 and add after it)
card4_end = '</div></div><div class="values-number-v2">04<br></div></div></div>'
card4_end_new = '</div></div><div class="values-number-v2">04<br></div></div>'
card5 = '<div class="values-card-v2 _4"><div class="title-card-values-v2"><div class="values-card-title-v2">MySQL &amp; Python</div><div class="description-text-v2">Data &amp; Scripting</div></div><div class="values-number-v2">05<br></div></div>'
card6 = '<div class="values-card-v2 _4"><div class="title-card-values-v2"><div class="values-card-title-v2">Blockchain</div><div class="description-text-v2">Web3, Solidity, Smart Contracts</div></div><div class="values-number-v2">06<br></div></div>'

# Find first occurrence of card4_end and insert extra cards
idx = html.find(card4_end)
if idx != -1:
    html = html[:idx] + card4_end_new + card5 + card6 + '</div>' + html[idx+len(card4_end):]
    count += 1
    print("  OK: Added cards 05 & 06 (desktop)")
else:
    print("  MISS: card4_end pattern not found for desktop")

# ========================================================================
# 3) About Me: Replace the 3rd scroll panel (Contact/Founders) with Education
#    The founders section has names like "Venkata Krishna", "Balaji R", "RSVKB"
# ========================================================================
html = safe_replace(html,
    'class="inner-mof m1"><div class="mof-name">Venkata Krishna</div><div class="mof-title hide">Developer',
    'class="inner-mof m1"><div class="mof-name">B.Tech CSBS</div><div class="mof-title">Sri Sairam Engg College \u2022 2023-2027',
    "Education entry 1: B.Tech")

# Second occurrence (there are two sets - desktop and mobile)
html = safe_replace(html,
    'class="inner-mof m1"><div class="mof-name">Venkata Krishna</div><div class="mof-title hide">Developer',
    'class="inner-mof m1"><div class="mof-name">B.Tech CSBS</div><div class="mof-title">Sri Sairam Engg College \u2022 2023-2027',
    "Education entry 1 (mob): B.Tech")

# Mobile version that has mof-title without hide
html = safe_replace(html,
    'class="inner-mof m1"><div class="mof-name">Venkata Krishna</div><div class="mof-title">Developer',
    'class="inner-mof m1"><div class="mof-name">B.Tech CSBS</div><div class="mof-title">Sri Sairam Engg College \u2022 2023-2027',
    "Education entry 1 (mob2): B.Tech")

# m2 entries
html = safe_replace(html,
    'class="inner-mof m2"><div class="mof-name">Venkata Krishna</div><div class="mof-title hide">Developer',
    'class="inner-mof m2"><div class="mof-name">AISSCE Maths-CS</div><div class="mof-title">Sunshine SSM Sr Sec \u2022 2023',
    "Education entry 2: AISSCE (1)")

html = safe_replace(html,
    'class="inner-mof m2"><div class="mof-name">Venkata Krishna</div><div class="mof-title hide">Developer',
    'class="inner-mof m2"><div class="mof-name">AISSCE Maths-CS</div><div class="mof-title">Sunshine SSM Sr Sec \u2022 2023',
    "Education entry 2: AISSCE (2)")

html = safe_replace(html,
    'class="inner-mof m2"><div class="mof-name">Venkata Krishna</div><div class="mof-title">Developer',
    'class="inner-mof m2"><div class="mof-name">AISSCE Maths-CS</div><div class="mof-title">Sunshine SSM Sr Sec \u2022 2023',
    "Education entry 2: AISSCE (mob)")

# m3 entries
html = safe_replace(html,
    'class="inner-mof m3"><div class="mof-name">Balaji R</div><div class="mof-title hide">Developer',
    'class="inner-mof m3"><div class="mof-name">AISSE</div><div class="mof-title">Velammal Vidyalaya \u2022 2021',
    "Education entry 3: AISSE (1)")
html = safe_replace(html,
    'class="inner-mof m3"><div class="mof-name">Balaji R</div><div class="mof-title hide">Developer',
    'class="inner-mof m3"><div class="mof-name">AISSE</div><div class="mof-title">Velammal Vidyalaya \u2022 2021',
    "Education entry 3: AISSE (2)")

# m5 entries
html = safe_replace(html,
    'class="inner-mof m5"><div class="mof-name">RSVKB</div><div class="mof-title hide">Developer',
    'class="inner-mof m5"><div class="mof-name">Chennai</div><div class="mof-title">Tamil Nadu, India',
    "Education m5: RSVKB -> Chennai (1)")
html = safe_replace(html,
    'class="inner-mof m5"><div class="mof-name">RSVKB</div><div class="mof-title hide">Developer',
    'class="inner-mof m5"><div class="mof-name">Chennai</div><div class="mof-title">Tamil Nadu, India',
    "Education m5: RSVKB -> Chennai (2)")

# m4 entries  
html = safe_replace(html,
    'class="inner-mof m4"><div class="mof-name right">Balaji R</div><div class="mof-title right hide">Developer',
    'class="inner-mof m4"><div class="mof-name right">Education</div><div class="mof-title right">Academic Journey',
    "Education m4 (1)")
html = safe_replace(html,
    'class="inner-mof m4"><div class="mof-name right">Balaji R</div><div class="mof-title right hide">Developer',
    'class="inner-mof m4"><div class="mof-name right">Education</div><div class="mof-title right">Academic Journey',
    "Education m4 (2)")
html = safe_replace(html,
    'class="inner-mof m4"><div class="mof-name right">Balaji R</div><div class="mof-title right">Developer',
    'class="inner-mof m4"><div class="mof-name right">Education</div><div class="mof-title right">Academic Journey',
    "Education m4 (mob)")

# ========================================================================
# 4) Section 3: "experience" + "My Internship Journey" -> "projects" + "My Projects"
# ========================================================================
html = safe_replace(html,
    'sub-heading orange">experience</div><div class="big-text-2 s2">My Internship Journey',
    'sub-heading orange">projects</div><div class="big-text-2 s2">My Projects',
    "Section 3 title: experience -> projects (desk)")

html = safe_replace(html,
    'sub-heading orange">experience</div><div class="big-text-2 s2">My Internship<br>Journey',
    'sub-heading orange">projects</div><div class="big-text-2 s2">My Projects',
    "Section 3 title: experience -> projects (mob)")

# Replace section 3 description
html = safe_replace(html,
    'ADM Design and Build is a reliable interior designer &amp; builder in Singapore that provides integrated services for industrial / office &amp; retail spaces. I gained hands-on experience in website development, project execution, and CRM.',
    'A showcase of software and blockchain projects I have designed and developed, from healthcare data platforms to decentralized finance protocols.',
    "Section 3 desc (all)")

# Section 3 cards: SprintXplore -> HDIMS, dot cowork -> WebChain, CONSTRUCTION -> CBlock, Future Goals -> DeFiScore
html = safe_replace(html, 'big-text-1">SprintXplore', 'big-text-1">HDIMS', "Card: SprintXplore -> HDIMS")
html = safe_replace(html, 'Protocol Concept &amp; Implementation', 'Mobile healthcare data management app', "Card detail 1a")
html = safe_replace(html, 'Wallet Analysis &amp; Scoring Engine', 'Hospital &amp; department interfaces', "Card detail 1b")

html = safe_replace(html, 'big-text-1">dot cowork', 'big-text-1">WebChain', "Card: dot cowork -> WebChain")
html = safe_replace(html, 'CRM, Client Data &amp; Workflow', 'Blockchain patient records on Ethereum', "Card detail 2a")
html = safe_replace(html, 'Excel Inventory &amp; Digital Marketing', 'FHIR standards &amp; smart contracts', "Card detail 2b")

html = safe_replace(html, 'big-text-1">CONSTRUCTION', 'big-text-1">CBlock', "Card: CONSTRUCTION -> CBlock")
html = safe_replace(html, 'Built frontend (HTML, CSS, JS)', 'Carbon credit marketplace on Ethereum', "Card detail 3a")
html = safe_replace(html, 'Completed successful web project', 'Smart contract trading &amp; IPFS storage', "Card detail 3b")

html = safe_replace(html, 'big-text-1 right">Future Goals', 'big-text-1 right">DeFiScore', "Card: Future Goals -> DeFiScore")
html = safe_replace(html, 'Applying tech expertise', 'Decentralized credit scoring protocol', "Card detail 4a")
html = safe_replace(html, 'After Sales / Facility Maintenance Experience', 'Zero-knowledge proofs &amp; DAO governance', "Card detail 4b")

# ========================================================================
# 5) Section 4: "Education. Hackathons. Certifications." -> "Certifications & Achievements"
# ========================================================================
html = safe_replace(html,
    'text-section-4 desk vi-adjst">Education. Hackathons.<br>Certifications.',
    'text-section-4 desk vi-adjst">Certifications &amp;<br>Achievements',
    "Section 4 title desk")
html = safe_replace(html,
    'text-section-4 mob">Education.<br>Hackathons.<br>Certifications.',
    'text-section-4 mob">Certifications &amp;<br>Achievements',
    "Section 4 title mob")

html = safe_replace(html,
    'I am a second-year B.Tech CSBS student continuously upskilling.  We are an integrated total solutions provider for industrial / office &amp; retail fit-out projects.',
    'Key certifications and recognition earned throughout my academic and professional journey.',
    "Section 4 desc")

# Circle 1: B.Tech CSBS -> Java Diploma
html = safe_replace(html,
    'stra-title">B.Tech<br>CSBS',
    'stra-title">Java<br>Diploma',
    "Circle 1 title")
html = safe_replace(html,
    'Sri Sairam Engineering College (2023 - 2027)<br>Currently in my second year of study with a CGPA of 8.3.',
    'Advanced Diploma in Java Programming<br>Computer Software College (CSC) \u2022 2023',
    "Circle 1 desc")
# Mobile circle 1
html = safe_replace(html,
    'Sri Sairam Engineering College (2023 - 2027)<br>Currently in my second year of study with a CGPA of 8.3.',
    'Advanced Diploma in Java Programming<br>Computer Software College (CSC) \u2022 2023',
    "Circle 1 desc mob")

# Circle 2: AISSCE -> SIH Finalist
html = safe_replace(html,
    'stra-title">AISSCE<br>Maths-CS',
    'stra-title">SIH<br>Finalist',
    "Circle 2 title")
html = safe_replace(html,
    'Sunshine SSM Senior Secondary School (2023). Achieved strong foundation.',
    'Smart India Hackathon Finalist \u2022 12/2025<br>Government of India',
    "Circle 2 desc")
html = safe_replace(html,
    'Sunshine SSM Senior Secondary School (2023). Achieved strong foundation.',
    'Smart India Hackathon Finalist \u2022 12/2025<br>Government of India',
    "Circle 2 desc mob")

# Circle 3: Certificates & Awards -> AICTE Full Stack
html = safe_replace(html,
    'stra-title">Certificates<br>&amp; Awards',
    'stra-title">Full Stack<br>AICTE',
    "Circle 3 title")
html = safe_replace(html,
    'Java Full Stack w/ React &amp; AI. 1st Position Project Expo. SIH Finalist.',
    'Java Full Stack with React JS &amp; AI \u2022 2024<br>AICTE Certified',
    "Circle 3 desc")
html = safe_replace(html,
    'Java Full Stack w/ React &amp; AI. 1st Position Project Expo. SIH Finalist.',
    'Java Full Stack with React JS &amp; AI \u2022 2024<br>AICTE Certified',
    "Circle 3 desc mob")

# ========================================================================
# 6) Remove everything from section-5 ("Software & Web Projects") to the
#    closing scripts, and replace with Contact section + clean footer
# ========================================================================
section5_marker = '<div class="title-section-5 desk">'
scripts_marker = '<script src="https://cdn.jsdelivr.net'

s5_idx = html.find(section5_marker)
sc_idx = html.find(scripts_marker)

if s5_idx != -1 and sc_idx != -1 and sc_idx > s5_idx:
    new_ending = '''
<!-- Contact & Footer -->
<div class="section-6 home" style="padding: 80px 5vw; background: #0a0a0a;">
<div style="max-width: 1200px; margin: 0 auto;">
<div style="text-align: center; margin-bottom: 60px;">
<div class="sub-heading orange" style="color: #ff9100; text-transform: uppercase; letter-spacing: 3px; font-size: 0.85rem; margin-bottom: 16px;">get in touch</div>
<div style="font-size: clamp(2rem, 5vw, 3.5rem); font-weight: 600; color: white; line-height: 1.2;">Let\\'s Connect</div>
<div class="text-desc" style="color: rgba(255,255,255,0.6); max-width: 600px; margin: 20px auto 0; font-size: 1rem; line-height: 1.6;">I am always open to discussing new opportunities, projects, and collaborations. Feel free to reach out!</div>
</div>
<div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 40px;">
<a href="mailto:rsvkb2005@gmail.com" style="display: flex; align-items: center; gap: 16px; padding: 24px 36px; background: rgba(255,145,0,0.08); border: 1px solid rgba(255,145,0,0.2); border-radius: 12px; text-decoration: none; transition: all 0.3s ease; min-width: 280px;" onmouseover="this.style.background='rgba(255,145,0,0.15)';this.style.borderColor='rgba(255,145,0,0.4)'" onmouseout="this.style.background='rgba(255,145,0,0.08)';this.style.borderColor='rgba(255,145,0,0.2)'">
<div style="width: 48px; height: 48px; background: rgba(255,145,0,0.15); border-radius: 50%; display: flex; align-items: center; justify-content: center;">
<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#ff9100" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
</div>
<div>
<div style="color: rgba(255,255,255,0.5); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">Email</div>
<div style="color: white; font-size: 1rem; margin-top: 4px;">rsvkb2005@gmail.com</div>
</div>
</a>
<a href="tel:+916381908781" style="display: flex; align-items: center; gap: 16px; padding: 24px 36px; background: rgba(255,145,0,0.08); border: 1px solid rgba(255,145,0,0.2); border-radius: 12px; text-decoration: none; transition: all 0.3s ease; min-width: 280px;" onmouseover="this.style.background='rgba(255,145,0,0.15)';this.style.borderColor='rgba(255,145,0,0.4)'" onmouseout="this.style.background='rgba(255,145,0,0.08)';this.style.borderColor='rgba(255,145,0,0.2)'">
<div style="width: 48px; height: 48px; background: rgba(255,145,0,0.15); border-radius: 50%; display: flex; align-items: center; justify-content: center;">
<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#ff9100" stroke-width="2"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
</div>
<div>
<div style="color: rgba(255,255,255,0.5); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">Phone</div>
<div style="color: white; font-size: 1rem; margin-top: 4px;">+91-6381908781</div>
</div>
</a>
<a href="https://linkedin.com/in/rsvkb" target="_blank" style="display: flex; align-items: center; gap: 16px; padding: 24px 36px; background: rgba(255,145,0,0.08); border: 1px solid rgba(255,145,0,0.2); border-radius: 12px; text-decoration: none; transition: all 0.3s ease; min-width: 280px;" onmouseover="this.style.background='rgba(255,145,0,0.15)';this.style.borderColor='rgba(255,145,0,0.4)'" onmouseout="this.style.background='rgba(255,145,0,0.08)';this.style.borderColor='rgba(255,145,0,0.2)'">
<div style="width: 48px; height: 48px; background: rgba(255,145,0,0.15); border-radius: 50%; display: flex; align-items: center; justify-content: center;">
<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#ff9100" stroke-width="2"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/></svg>
</div>
<div>
<div style="color: rgba(255,255,255,0.5); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">LinkedIn</div>
<div style="color: white; font-size: 1rem; margin-top: 4px;">linkedin.com/in/rsvkb</div>
</div>
</a>
</div>
</div>
</div>
<div style="padding: 30px 5vw; background: #050505; border-top: 1px solid rgba(255,145,0,0.1); text-align: center;">
<div style="color: rgba(255,255,255,0.4); font-size: 0.85rem;">\u00a9 2025 Venkata Krishna Balaji R. All Rights Reserved.</div>
</div>
<!-- Scroll rail needed by Webflow animations -->
<div class="rail-for-section-4"><div class="section-4-rail"><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c909d" class="inner-sec-4rail"></div><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c909e" class="inner-sec-4rail s2"></div><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c909f" class="inner-sec-4rail s3"></div><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c90a0" class="inner-sec-4rail s4"></div></div></div>
'''
    html = html[:s5_idx] + new_ending + html[sc_idx:]
    count += 1
    print("  OK: Removed sections 5-footer, inserted Contact + clean footer")
else:
    print(f"  MISS: section5={s5_idx}, scripts={sc_idx}")

# ========================================================================
# 7) Fix remaining ADM references in the about me description
# ========================================================================
html = safe_replace(html,
    'ADM Design and Build is a reliable interior designer &amp; builder in Singapore that provides integrated services for industrial / office &amp; retail spaces.',
    'I am a motivated and detail-oriented developer with a strong foundation in C, Java, Python, and MySQL, passionate about leveraging technology for innovative solutions.',
    "Fix remaining ADM desc")

# ========================================================================
# 8) Clean up CTA text
# ========================================================================
html = safe_replace(html,
    'Bring Your Vision to Life\u2014Connect with ADM Today',
    "Let's Connect",
    "CTA cleanup")
html = safe_replace(html,
    'Send Your Inquiry',
    'Get in Touch',
    "CTA button")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)

print(f"\nDone! {count} replacements made successfully.")
