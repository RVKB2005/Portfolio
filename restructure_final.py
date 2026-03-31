#!/usr/bin/env python3
"""
Portfolio restructuring - precise replacements based on known exact HTML strings.
Runs each change one at a time with clear logging.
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

print("\n=== STEP 1: About Me tab labels ===")
# Tab 2: "Technical Skills" stays  (already correct from modify_portfolio.py)
# Tab 3: "Interests" stays (already correct)
# Tab 4 is "Contact" - rename to "Experience"
html = rep(html,
    '<div class="meta-about-black small">Contact</div>',
    '<div class="meta-about-black small">Experience</div>',
    "Tab 4 label: Contact -> Experience")

print("\n=== STEP 2: About Me scroll card 2 (Technical Skills cards) ===")
# Currently: Languages, Core Tech, Web & App, Blockchain
# Replace all 4 cards with 6 new skill cards
old_values_block = (
    '<div class="accent-text-v2">our Values</div>'
    '<div class="values-wrapper-v2">'
    '<div data-w-id="660a70d2-6b73-7416-9abd-24b96351a79d" class="values-card-v2 _1">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Languages</div>'
    '<div class="description-text-v2">Proficient in<br>English, Tamil, and Hindi</div></div>'
    '<div class="values-number-v2">01<br></div></div>'
    '<div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7a8" class="values-card-v2 _2">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Core Tech</div>'
    '<div class="description-text-v2 value-card">C, Java, Python,<br>MySQL, HTML, CSS</div></div>'
    '<div class="values-number-v2">02<br></div></div>'
    '<div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7b3" class="values-card-v2 _3">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Web &amp; App</div>'
    '<div class="description-text-v2">React, Flutter, JavaScript</div></div>'
    '<div class="values-number-v2">03<br></div></div>'
    '<div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7bc" class="values-card-v2 _4">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Blockchain</div>'
    '<div class="description-text-v2">Web3, Solidity, Smart Contracts</div></div>'
    '<div class="values-number-v2">04<br></div></div></div>'
)
new_values_block = (
    '<div class="accent-text-v2">Technical Skills</div>'
    '<div class="values-wrapper-v2">'
    '<div data-w-id="660a70d2-6b73-7416-9abd-24b96351a79d" class="values-card-v2 _1">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">React</div>'
    '<div class="description-text-v2">Frontend Framework</div></div>'
    '<div class="values-number-v2">01<br></div></div>'
    '<div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7a8" class="values-card-v2 _2">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Flutter</div>'
    '<div class="description-text-v2">Cross-platform Mobile</div></div>'
    '<div class="values-number-v2">02<br></div></div>'
    '<div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7b3" class="values-card-v2 _3">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">HTML &amp; CSS</div>'
    '<div class="description-text-v2">Web Fundamentals</div></div>'
    '<div class="values-number-v2">03<br></div></div>'
    '<div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7bc" class="values-card-v2 _4">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Java &amp; C</div>'
    '<div class="description-text-v2">Core Languages</div></div>'
    '<div class="values-number-v2">04<br></div></div>'
    '<div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7bc" class="values-card-v2 _4">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">MySQL &amp; Python</div>'
    '<div class="description-text-v2">Data &amp; Scripting</div></div>'
    '<div class="values-number-v2">05<br></div></div>'
    '<div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7bc" class="values-card-v2 _4">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Blockchain</div>'
    '<div class="description-text-v2">Web3 &amp; Smart Contracts</div></div>'
    '<div class="values-number-v2">06<br></div></div></div>'
)
html = rep(html, old_values_block, new_values_block, "Desktop: Our Values -> Technical Skills cards")

print("\n=== STEP 3: About Me scroll card 3 (Contact/Founders -> Education) ===")
# The founders block (desktop) - has 5 inner-mof divs
old_mof_desktop = (
    '<div data-w-id="bcdf83d5-4bda-4bbc-eaa4-3e257f6f19e8" class="inner-mof m1">'
    '<div class="mof-name">Venkata Krishna</div><div class="mof-title hide">Developer</div></div>'
    '<div data-w-id="99a5c18a-7e69-8cb7-4871-5bbb224e8f8b" class="inner-mof m2">'
    '<div class="mof-name">Venkata Krishna</div><div class="mof-title hide">Developer</div></div>'
    '<div data-w-id="c1c0aa0d-ada8-83ee-6c5b-d42292f3b004" class="inner-mof m3">'
    '<div class="mof-name">Balaji R</div><div class="mof-title hide">Developer</div></div>'
    '<div data-w-id="5d3c740d-f932-7f1b-a6b1-aeb6bc6c956f" class="inner-mof m5">'
    '<div class="mof-name">RSVKB</div><div class="mof-title hide">Developer</div></div>'
    '<div data-w-id="424182d8-304c-3b7b-8a67-8fc1eeea38d0" class="inner-mof m4">'
    '<div class="mof-name right">Balaji R</div><div class="mof-title right hide">Developer</div></div>'
)
new_mof_desktop = (
    '<div data-w-id="bcdf83d5-4bda-4bbc-eaa4-3e257f6f19e8" class="inner-mof m1">'
    '<div class="mof-name">B.Tech CSBS</div><div class="mof-title">Sri Sairam Engg College</div></div>'
    '<div data-w-id="99a5c18a-7e69-8cb7-4871-5bbb224e8f8b" class="inner-mof m2">'
    '<div class="mof-name">AISSCE</div><div class="mof-title">Sunshine SSM Sr Sec. School</div></div>'
    '<div data-w-id="c1c0aa0d-ada8-83ee-6c5b-d42292f3b004" class="inner-mof m3">'
    '<div class="mof-name">AISSE</div><div class="mof-title">Velammal Vidyalaya</div></div>'
    '<div data-w-id="5d3c740d-f932-7f1b-a6b1-aeb6bc6c956f" class="inner-mof m5">'
    '<div class="mof-name">Chennai</div><div class="mof-title">Tamil Nadu, India</div></div>'
    '<div data-w-id="424182d8-304c-3b7b-8a67-8fc1eeea38d0" class="inner-mof m4">'
    '<div class="mof-name right">Education</div><div class="mof-title right">Academic Journey</div></div>'
)
html = rep(html, old_mof_desktop, new_mof_desktop, "Desktop founders -> Education")

print("\n=== STEP 4: About Me mobile cards ===")
# Mobile values block (slightly different data-w-ids)
old_mob_values = (
    '<div class="accent-text-v2 desk">our Values</div>'
    '<div class="values-wrapper-v2">'
    '<div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd121" class="values-card-v2 _1">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Languages</div>'
    '<div class="description-text-v2">Proficient in<br>English, Tamil, and Hindi</div></div>'
    '<div class="values-number-v2">01<br></div></div>'
    '<div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd12c" class="values-card-v2 _2">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Core Tech</div>'
    '<div class="description-text-v2 value-card">C, Java, Python,<br>MySQL, HTML, CSS</div></div>'
    '<div class="values-number-v2">02<br></div></div>'
    '<div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd137" class="values-card-v2 _3">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Web &amp; App</div>'
    '<div class="description-text-v2">React, Flutter, JavaScript</div></div>'
    '<div class="values-number-v2">03<br></div></div>'
    '<div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd140" class="values-card-v2 _4">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Blockchain</div>'
    '<div class="description-text-v2">Web3, Solidity, Smart Contracts</div></div>'
    '<div class="values-number-v2">04<br></div></div></div>'
)
new_mob_values = (
    '<div class="accent-text-v2 desk">Technical Skills</div>'
    '<div class="values-wrapper-v2">'
    '<div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd121" class="values-card-v2 _1">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">React</div>'
    '<div class="description-text-v2">Frontend Framework</div></div>'
    '<div class="values-number-v2">01<br></div></div>'
    '<div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd12c" class="values-card-v2 _2">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">Flutter</div>'
    '<div class="description-text-v2 value-card">Cross-platform Mobile</div></div>'
    '<div class="values-number-v2">02<br></div></div>'
    '<div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd137" class="values-card-v2 _3">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">HTML &amp; CSS / Java &amp; C</div>'
    '<div class="description-text-v2">Web &amp; Core Languages</div></div>'
    '<div class="values-number-v2">03<br></div></div>'
    '<div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd140" class="values-card-v2 _4">'
    '<div class="title-card-values-v2"><div class="values-card-title-v2">MySQL / Python / Blockchain</div>'
    '<div class="description-text-v2">Data, Scripting &amp; Web3</div></div>'
    '<div class="values-number-v2">04<br></div></div></div>'
)
html = rep(html, old_mob_values, new_mob_values, "Mobile: Our Values -> Technical Skills")

# Mobile founders block
old_mob_founders = (
    '<div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f092" class="inner-mof m1">'
    '<div class="mof-name">Venkata Krishna</div><div class="mof-title">Developer</div></div>'
    '<div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f097" class="inner-mof m2">'
    '<div class="mof-name">Venkata Krishna</div><div class="mof-title hide">Developer</div></div>'
    '<div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f09c" class="inner-mof m3">'
    '<div class="mof-name">Balaji R</div><div class="mof-title hide">Developer</div></div>'
    '<div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f0a1" class="inner-mof m5">'
    '<div class="mof-name">RSVKB</div><div class="mof-title hide">Developer</div></div>'
    '<div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f0a6" class="inner-mof m4">'
    '<div class="mof-name right">Balaji R</div><div class="mof-title right">Developer</div></div>'
)
new_mob_founders = (
    '<div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f092" class="inner-mof m1">'
    '<div class="mof-name">B.Tech CSBS</div><div class="mof-title">Sri Sairam Engg College</div></div>'
    '<div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f097" class="inner-mof m2">'
    '<div class="mof-name">AISSCE</div><div class="mof-title">Sunshine SSM Sr Sec. School</div></div>'
    '<div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f09c" class="inner-mof m3">'
    '<div class="mof-name">AISSE</div><div class="mof-title">Velammal Vidyalaya</div></div>'
    '<div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f0a1" class="inner-mof m5">'
    '<div class="mof-name">Chennai</div><div class="mof-title">Tamil Nadu, India</div></div>'
    '<div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f0a6" class="inner-mof m4">'
    '<div class="mof-name right">Education</div><div class="mof-title right">Academic Journey</div></div>'
)
html = rep(html, old_mob_founders, new_mob_founders, "Mobile founders -> Education")

print("\n=== STEP 5: Section 3 - experience -> PROJECTS ===")
# Section 3 desktop heading
html = rep(html,
    '<div class="sub-heading orange">experience</div><div class="big-text-2 s2">My Internship Journey</div>',
    '<div class="sub-heading orange">projects</div><div class="big-text-2 s2">My Projects</div>',
    "Desktop: experience heading -> projects")

# Section 3 mobile heading
html = rep(html,
    '<div class="sub-heading orange">experience</div><div class="big-text-2 s2">My Internship<br>Journey</div>',
    '<div class="sub-heading orange">projects</div><div class="big-text-2 s2">My Projects</div>',
    "Mobile: experience heading -> projects")

# Section 3 description
html = rep(html,
    'I am a motivated and detail-oriented developer with a strong foundation in C, Java, Python, and MySQL  I gained hands-on experience in website development, project execution, and CRM.',
    'A showcase of software and blockchain projects I have designed and developed — from healthcare data platforms to decentralized finance protocols.',
    "Section 3 desc")

# Section 3 cards: 4 project cards
# Card 1: SprintXplore -> HDIMS
html = rep(html,
    '<div class="big-text-1">SprintXplore</div>',
    '<div class="big-text-1">HDIMS</div>',
    "Card 1 name: SprintXplore -> HDIMS")
html = rep(html,
    'Protocol Concept &amp; Implementation',
    'Mobile app for healthcare data updates',
    "Card 1 line 1")
html = rep(html,
    'Wallet Analysis &amp; Scoring Engine',
    'Hospital &amp; department data interfaces',
    "Card 1 line 2")

# Card 2: dot cowork -> WebChain
html = rep(html,
    '<div class="big-text-1">dot cowork</div>',
    '<div class="big-text-1">WebChain</div>',
    "Card 2 name: dot cowork -> WebChain")
html = rep(html,
    'CRM, Client Data &amp; Workflow',
    'Blockchain patient records on Ethereum',
    "Card 2 line 1")
html = rep(html,
    'Excel Inventory &amp; Digital Marketing',
    'FHIR standards &amp; smart contracts',
    "Card 2 line 2")

# Card 3: CONSTRUCTION -> CBlock
html = rep(html,
    '<div class="big-text-1">CONSTRUCTION</div>',
    '<div class="big-text-1">CBlock</div>',
    "Card 3 name: CONSTRUCTION -> CBlock")
html = rep(html,
    'Built frontend (HTML, CSS, JS)',
    'Ethereum carbon credit marketplace',
    "Card 3 line 1")
html = rep(html,
    'Completed successful web project',
    'Smart contracts &amp; IPFS storage',
    "Card 3 line 2")

# Card 4: Future Goals -> DeFiScore
html = rep(html,
    '<div class="big-text-1 right">Future Goals</div>',
    '<div class="big-text-1 right">DeFiScore</div>',
    "Card 4 name: Future Goals -> DeFiScore")
html = rep(html,
    'Applying tech expertise',
    'Decentralized credit scoring on Ethereum',
    "Card 4 line 1")
html = rep(html,
    'After Sales / Facility Maintenance Experience',
    'Zero-knowledge proofs &amp; DAO governance',
    "Card 4 line 2")

print("\n=== STEP 6: Section 4 - Certifications title + description ===")
html = rep(html,
    'text-section-4 desk vi-adjst">Education. Hackathons.<br>Certifications.',
    'text-section-4 desk vi-adjst">Certifications &amp;<br>Achievements',
    "Section 4 desktop title")
html = rep(html,
    'text-section-4 mob">Education.<br>Hackathons.<br>Certifications.',
    'text-section-4 mob">Certifications &amp;<br>Achievements',
    "Section 4 mobile title")
html = rep(html,
    'I am a second-year B.Tech CSBS student continuously upskilling.  We are an integrated total solutions provider for industrial / office &amp; retail fit-out projects.',
    'Key certifications and recognition earned throughout my academic and professional journey.',
    "Section 4 description")

print("\n=== STEP 7: Section 4 - 3 circles content ===")
# Circle 1: B.Tech CSBS -> Java Diploma
html = rep(html,
    'class="stra-title">B.Tech<br>CSBS</div><div data-w-id="d13774df-788d-e92c-00ab-989bb79c0ac2" class="text-desc center strategy">Sri Sairam Engineering College (2023 - 2027)<br>Currently in my second year of study with a CGPA of 8.3.',
    'class="stra-title">Java<br>Diploma</div><div data-w-id="d13774df-788d-e92c-00ab-989bb79c0ac2" class="text-desc center strategy">Advanced Diploma in Java Programming<br>Computer Software College (CSC) &bull; 2023',
    "Circle 1 desktop: B.Tech -> Java Diploma")

# Circle 2: AISSCE -> SIH Finalist
html = rep(html,
    'class="stra-title">AISSCE<br>Maths-CS</div><div data-w-id="821708b3-a122-9ccc-eaa6-4f8587af02ef" class="text-desc center strategy">Sunshine SSM Senior Secondary School (2023). Achieved strong foundation.',
    'class="stra-title">SIH<br>Finalist</div><div data-w-id="821708b3-a122-9ccc-eaa6-4f8587af02ef" class="text-desc center strategy">Smart India Hackathon Finalist &bull; 12/2025<br>Government of India',
    "Circle 2 desktop: AISSCE -> SIH Finalist")

# Circle 3: Certificates & Awards -> AICTE Full Stack
html = rep(html,
    'class="stra-title">Certificates<br>&amp; Awards</div><div data-w-id="0f2992bb-68aa-b69a-c1fd-a41651b37e8f" class="text-desc center strategy">Java Full Stack w/ React &amp; AI. 1st Position Project Expo. SIH Finalist.',
    'class="stra-title">Full Stack<br>AICTE</div><div data-w-id="0f2992bb-68aa-b69a-c1fd-a41651b37e8f" class="text-desc center strategy">Java Full Stack with React JS &amp; AI &bull; 2024<br>AICTE Certified',
    "Circle 3 desktop: Certificates -> AICTE Full Stack")

# Mobile circles
html = rep(html,
    'class="stra-title">B.Tech<br>CSBS</div><div data-w-id="d360f780-9a6d-e9e9-d285-a8d144dc7226" class="text-desc center strategy">Sri Sairam Engineering College (2023 - 2027)<br>Currently in my second year of study with a CGPA of 8.3.',
    'class="stra-title">Java<br>Diploma</div><div data-w-id="d360f780-9a6d-e9e9-d285-a8d144dc7226" class="text-desc center strategy">Advanced Diploma in Java Programming<br>Computer Software College (CSC) &bull; 2023',
    "Circle 1 mobile")
html = rep(html,
    'class="stra-title">AISSCE<br>Maths-CS</div><div class="text-desc center strategy _2">Sunshine SSM Senior Secondary School (2023). Achieved strong foundation.',
    'class="stra-title">SIH<br>Finalist</div><div class="text-desc center strategy _2">Smart India Hackathon Finalist &bull; 12/2025<br>Government of India',
    "Circle 2 mobile")
html = rep(html,
    'class="stra-title">Certificates<br>&amp; Awards</div><div class="text-desc center strategy _3">Java Full Stack w/ React &amp; AI. 1st Position Project Expo. SIH Finalist.',
    'class="stra-title">Full Stack<br>AICTE</div><div class="text-desc center strategy _3">Java Full Stack with React JS &amp; AI &bull; 2024<br>AICTE Certified',
    "Circle 3 mobile")

print("\n=== STEP 8: Remove everything after Certifications, add Contact footer ===")
section5_marker = '<div class="title-section-5 desk">'
s5_idx = html.find(section5_marker)
body_end_idx = html.rfind('</body>')

if s5_idx != -1 and body_end_idx != -1 and body_end_idx > s5_idx:
    # Keep the rail div (needed for Webflow scroll animations)
    rail_html = '<div class="rail-for-section-4"><div class="section-4-rail"><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c909d" class="inner-sec-4rail"></div><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c909e" class="inner-sec-4rail s2"></div><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c909f" class="inner-sec-4rail s3"></div><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c90a0" class="inner-sec-4rail s4"></div></div></div>'

    contact_section = '''
<div id="contact" style="padding: 80px 5vw; background: #0a0a0a;">
  <div style="max-width: 1100px; margin: 0 auto;">
    <div style="text-align: center; margin-bottom: 56px;">
      <div style="color: #ff9100; text-transform: uppercase; letter-spacing: 3px; font-size: 0.8rem; margin-bottom: 14px;">get in touch</div>
      <div style="font-size: clamp(2rem, 5vw, 3.2rem); font-weight: 600; color: white; line-height: 1.2;">Let&#39;s Connect</div>
      <div style="color: rgba(255,255,255,0.55); max-width: 540px; margin: 18px auto 0; font-size: 0.95rem; line-height: 1.7;">
        I am always open to discussing new opportunities, projects, and collaborations. Feel free to reach out!
      </div>
    </div>
    <div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 32px;">
      <a href="mailto:rsvkb2005@gmail.com" style="display:flex;align-items:center;gap:14px;padding:22px 32px;background:rgba(255,145,0,0.07);border:1px solid rgba(255,145,0,0.18);border-radius:12px;text-decoration:none;min-width:260px;transition:all 0.3s" onmouseover="this.style.background='rgba(255,145,0,0.14)'" onmouseout="this.style.background='rgba(255,145,0,0.07)'">
        <div style="width:44px;height:44px;background:rgba(255,145,0,0.13);border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#ff9100" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
        </div>
        <div>
          <div style="color:rgba(255,255,255,0.45);font-size:0.75rem;text-transform:uppercase;letter-spacing:1px">Email</div>
          <div style="color:white;font-size:0.95rem;margin-top:3px">rsvkb2005@gmail.com</div>
        </div>
      </a>
      <a href="tel:+916381908781" style="display:flex;align-items:center;gap:14px;padding:22px 32px;background:rgba(255,145,0,0.07);border:1px solid rgba(255,145,0,0.18);border-radius:12px;text-decoration:none;min-width:260px;transition:all 0.3s" onmouseover="this.style.background='rgba(255,145,0,0.14)'" onmouseout="this.style.background='rgba(255,145,0,0.07)'">
        <div style="width:44px;height:44px;background:rgba(255,145,0,0.13);border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#ff9100" stroke-width="2"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
        </div>
        <div>
          <div style="color:rgba(255,255,255,0.45);font-size:0.75rem;text-transform:uppercase;letter-spacing:1px">Phone</div>
          <div style="color:white;font-size:0.95rem;margin-top:3px">+91-6381908781</div>
        </div>
      </a>
      <a href="https://linkedin.com/in/rsvkb" target="_blank" style="display:flex;align-items:center;gap:14px;padding:22px 32px;background:rgba(255,145,0,0.07);border:1px solid rgba(255,145,0,0.18);border-radius:12px;text-decoration:none;min-width:260px;transition:all 0.3s" onmouseover="this.style.background='rgba(255,145,0,0.14)'" onmouseout="this.style.background='rgba(255,145,0,0.07)'">
        <div style="width:44px;height:44px;background:rgba(255,145,0,0.13);border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#ff9100" stroke-width="2"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/></svg>
        </div>
        <div>
          <div style="color:rgba(255,255,255,0.45);font-size:0.75rem;text-transform:uppercase;letter-spacing:1px">LinkedIn</div>
          <div style="color:white;font-size:0.95rem;margin-top:3px">linkedin.com/in/rsvkb</div>
        </div>
      </a>
    </div>
  </div>
</div>
<div style="padding:24px 5vw;background:#050505;border-top:1px solid rgba(255,145,0,0.1);text-align:center;">
  <div style="color:rgba(255,255,255,0.35);font-size:0.82rem">&copy; 2025 Venkata Krishna Balaji R &mdash; All Rights Reserved</div>
</div>
'''
    html = html[:s5_idx] + contact_section + rail_html + html[body_end_idx:]
    changes += 1
    print(f"  [OK] Replaced from section-5 to </body> with Contact + footer (cut at {s5_idx})")
else:
    print(f"  [!!] MISS: section5={s5_idx}, body_end={body_end_idx}")

print(f"\n=== DONE: {changes} changes applied. Original size: {original_len}, New size: {len(html)} ===")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)

print("File saved successfully.")
