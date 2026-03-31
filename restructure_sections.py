import re

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# ========================================================================
# 1) About Me section: Change "Contact" tab to "Education"
# ========================================================================
html = html.replace(
    '<div class="meta-about-black small">Contact</div>',
    '<div class="meta-about-black small">Education</div>'
)
html = html.replace(
    '<div id="meta-ab-3" class="meta-about-black">Contact</div>',
    '<div id="meta-ab-3" class="meta-about-black">Education</div>'
)

# ========================================================================
# 2) About Me section: Replace the "our Values" (Technical Skills) card content
#    with the user's actual skills in a nice card format
# ========================================================================
# Desktop version - replace the values cards
old_values_cards = '''<div class="accent-text-v2">our Values</div><div class="values-wrapper-v2"><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a79d" class="values-card-v2 _1"><div class="title-card-values-v2"><div class="values-card-title-v2">Languages</div><div class="description-text-v2">Proficient in<br>English, Tamil, and Hindi</div></div><div class="values-number-v2">01<br></div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7a8" class="values-card-v2 _2"><div class="title-card-values-v2"><div class="values-card-title-v2">Core Tech</div><div class="description-text-v2 value-card">C, Java, Python,<br>MySQL, HTML, CSS</div></div><div class="values-number-v2">02<br></div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7b3" class="values-card-v2 _3"><div class="title-card-values-v2"><div class="values-card-title-v2">Web &amp; App</div><div class="description-text-v2">React, Flutter, JavaScript</div></div><div class="values-number-v2">03<br></div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7bc" class="values-card-v2 _4"><div class="title-card-values-v2"><div class="values-card-title-v2">Blockchain</div><div class="description-text-v2">Web3, Solidity, Smart Contracts</div></div><div class="values-number-v2">04<br></div></div></div>'''

new_values_cards = '''<div class="accent-text-v2">Technical Skills</div><div class="values-wrapper-v2"><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a79d" class="values-card-v2 _1"><div class="title-card-values-v2"><div class="values-card-title-v2">React</div><div class="description-text-v2">Frontend Framework</div></div><div class="values-number-v2">01<br></div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7a8" class="values-card-v2 _2"><div class="title-card-values-v2"><div class="values-card-title-v2">Flutter</div><div class="description-text-v2">Cross-platform Mobile</div></div><div class="values-number-v2">02<br></div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7b3" class="values-card-v2 _3"><div class="title-card-values-v2"><div class="values-card-title-v2">HTML &amp; CSS</div><div class="description-text-v2">Web Fundamentals</div></div><div class="values-number-v2">03<br></div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7bc" class="values-card-v2 _4"><div class="title-card-values-v2"><div class="values-card-title-v2">Java &amp; C</div><div class="description-text-v2">Core Languages</div></div><div class="values-number-v2">04<br></div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7bc" class="values-card-v2 _4"><div class="title-card-values-v2"><div class="values-card-title-v2">MySQL &amp; Python</div><div class="description-text-v2">Data &amp; Scripting</div></div><div class="values-number-v2">05<br></div></div><div data-w-id="660a70d2-6b73-7416-9abd-24b96351a7bc" class="values-card-v2 _4"><div class="title-card-values-v2"><div class="values-card-title-v2">Blockchain</div><div class="description-text-v2">Web3, Solidity, Smart Contracts</div></div><div class="values-number-v2">06<br></div></div></div>'''

html = html.replace(old_values_cards, new_values_cards)

# Mobile version - replace the values cards
old_mob_values = '''<div class="accent-text-v2 desk">our Values</div><div class="values-wrapper-v2"><div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd121" class="values-card-v2 _1"><div class="title-card-values-v2"><div class="values-card-title-v2">Languages</div><div class="description-text-v2">Proficient in<br>English, Tamil, and Hindi</div></div><div class="values-number-v2">01<br></div></div><div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd12c" class="values-card-v2 _2"><div class="title-card-values-v2"><div class="values-card-title-v2">Core Tech</div><div class="description-text-v2 value-card">C, Java, Python,<br>MySQL, HTML, CSS</div></div><div class="values-number-v2">02<br></div></div><div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd137" class="values-card-v2 _3"><div class="title-card-values-v2"><div class="values-card-title-v2">Web &amp; App</div><div class="description-text-v2">React, Flutter, JavaScript</div></div><div class="values-number-v2">03<br></div></div><div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd140" class="values-card-v2 _4"><div class="title-card-values-v2"><div class="values-card-title-v2">Blockchain</div><div class="description-text-v2">Web3, Solidity, Smart Contracts</div></div><div class="values-number-v2">04<br></div></div></div>'''

new_mob_values = '''<div class="accent-text-v2 desk">Technical Skills</div><div class="values-wrapper-v2"><div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd121" class="values-card-v2 _1"><div class="title-card-values-v2"><div class="values-card-title-v2">React</div><div class="description-text-v2">Frontend Framework</div></div><div class="values-number-v2">01<br></div></div><div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd12c" class="values-card-v2 _2"><div class="title-card-values-v2"><div class="values-card-title-v2">Flutter</div><div class="description-text-v2">Cross-platform Mobile</div></div><div class="values-number-v2">02<br></div></div><div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd137" class="values-card-v2 _3"><div class="title-card-values-v2"><div class="values-card-title-v2">HTML &amp; CSS</div><div class="description-text-v2">Web Fundamentals</div></div><div class="values-number-v2">03<br></div></div><div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd140" class="values-card-v2 _4"><div class="title-card-values-v2"><div class="values-card-title-v2">Java, C, Python, MySQL</div><div class="description-text-v2">Core Languages &amp; Data</div></div><div class="values-number-v2">04<br></div></div><div data-w-id="da38125a-ae4d-006e-8143-9dd4937bd140" class="values-card-v2 _4"><div class="title-card-values-v2"><div class="values-card-title-v2">Blockchain</div><div class="description-text-v2">Web3, Solidity, Smart Contracts</div></div><div class="values-number-v2">05<br></div></div></div>'''

html = html.replace(old_mob_values, new_mob_values)

# ========================================================================
# 3) About Me section: Replace the 3rd scroll card (Contact/Founders)
#    with Education content.
#    The "founders" card currently shows names. We replace with education details.
# ========================================================================
# The Contact/Founders card is the 3rd scrollable panel (_3).
# Find the desktop version of the _3 card and replace names with education info
# The names section currently says "Venkata Krishna", "Balaji R", "RSVKB"
# We need to replace the entire mof-image content with education entries

# Replace the desktop founders card content
old_founders_desktop = '''<div class="mof-image"><div data-w-id="bcdf83d5-4bda-4bbc-eaa4-3e257f6f19e8" class="inner-mof m1"><div class="mof-name">Venkata Krishna</div><div class="mof-title hide">Developer</div></div><div data-w-id="99a5c18a-7e69-8cb7-4871-5bbb224e8f8b" class="inner-mof m2"><div class="mof-name">Venkata Krishna</div><div class="mof-title hide">Developer</div></div><div data-w-id="c1c0aa0d-ada8-83ee-6c5b-d42292f3b004" class="inner-mof m3"><div class="mof-name">Balaji R</div><div class="mof-title hide">Developer</div></div><div data-w-id="5d3c740d-f932-7f1b-a6b1-aeb6bc6c956f" class="inner-mof m5"><div class="mof-name">RSVKB</div><div class="mof-title hide">Developer</div></div><div data-w-id="424182d8-304c-3b7b-8a67-8fc1eeea38d0" class="inner-mof m4"><div class="mof-name right">Balaji R</div><div class="mof-title right hide">Developer</div></div></div>'''

new_founders_desktop = '''<div class="mof-image"><div data-w-id="bcdf83d5-4bda-4bbc-eaa4-3e257f6f19e8" class="inner-mof m1"><div class="mof-name">B.Tech CSBS</div><div class="mof-title">Sri Sairam Engg College &bull; 2023-2027</div></div><div data-w-id="99a5c18a-7e69-8cb7-4871-5bbb224e8f8b" class="inner-mof m2"><div class="mof-name">AISSCE Maths-CS</div><div class="mof-title">Sunshine SSM Sr Sec School &bull; 2023</div></div><div data-w-id="c1c0aa0d-ada8-83ee-6c5b-d42292f3b004" class="inner-mof m3"><div class="mof-name">AISSE</div><div class="mof-title">Velammal Vidyalaya &bull; 2021</div></div><div data-w-id="5d3c740d-f932-7f1b-a6b1-aeb6bc6c956f" class="inner-mof m5"><div class="mof-name">Chennai</div><div class="mof-title">Tamil Nadu, India</div></div><div data-w-id="424182d8-304c-3b7b-8a67-8fc1eeea38d0" class="inner-mof m4"><div class="mof-name right">Education</div><div class="mof-title right">Academic Journey</div></div></div>'''

html = html.replace(old_founders_desktop, new_founders_desktop)

# Mobile founders card
old_founders_mob = '''<div class="mof-image"><div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f092" class="inner-mof m1"><div class="mof-name">Venkata Krishna</div><div class="mof-title">Developer</div></div><div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f097" class="inner-mof m2"><div class="mof-name">Venkata Krishna</div><div class="mof-title hide">Developer</div></div><div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f09c" class="inner-mof m3"><div class="mof-name">Balaji R</div><div class="mof-title hide">Developer</div></div><div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f0a1" class="inner-mof m5"><div class="mof-name">RSVKB</div><div class="mof-title hide">Developer</div></div><div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f0a6" class="inner-mof m4"><div class="mof-name right">Balaji R</div><div class="mof-title right">Developer</div></div></div>'''

new_founders_mob = '''<div class="mof-image"><div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f092" class="inner-mof m1"><div class="mof-name">B.Tech CSBS</div><div class="mof-title">Sri Sairam Engg College &bull; 2023-2027</div></div><div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f097" class="inner-mof m2"><div class="mof-name">AISSCE Maths-CS</div><div class="mof-title">Sunshine SSM Sr Sec School &bull; 2023</div></div><div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f09c" class="inner-mof m3"><div class="mof-name">AISSE</div><div class="mof-title">Velammal Vidyalaya &bull; 2021</div></div><div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f0a1" class="inner-mof m5"><div class="mof-name">Chennai</div><div class="mof-title">Tamil Nadu, India</div></div><div data-w-id="67563023-cd70-b4a6-ec8e-7f1e5fd7f0a6" class="inner-mof m4"><div class="mof-name right">Education</div><div class="mof-title right">Academic Journey</div></div></div>'''

html = html.replace(old_founders_mob, new_founders_mob)

# ========================================================================
# 4) Section 3: Change "experience / My Internship Journey" to "Projects"
# ========================================================================
# Desktop title
html = html.replace(
    '<div class="sub-heading orange">experience</div><div class="big-text-2 s2">My Internship Journey</div><div class="text-desc center sec-3">ADM Design and Build is a reliable interior designer &amp; builder in Singapore that provides integrated services for industrial / office &amp; retail spaces. I gained hands-on experience in website development, project execution, and CRM.</div>',
    '<div class="sub-heading orange">projects</div><div class="big-text-2 s2">My Projects</div><div class="text-desc center sec-3">A showcase of software and blockchain projects I have designed and developed, from healthcare data platforms to decentralized finance protocols.</div>'
)

# Mobile title
html = html.replace(
    '<div class="sub-heading orange">experience</div><div class="big-text-2 s2">My Internship<br>Journey</div><div class="text-desc center sec-3">ADM Design and Build is a reliable interior designer &amp; builder in Singapore that provides integrated services for industrial / office &amp; retail spaces. I gained hands-on experience in website development, project execution, and CRM.</div>',
    '<div class="sub-heading orange">projects</div><div class="big-text-2 s2">My Projects</div><div class="text-desc center sec-3">A showcase of software and blockchain projects I have designed and developed.</div>'
)

# Replace the 4 service cards with 4 project cards
# Card 1: SprintXplore -> HDIMS
html = html.replace(
    '<div class="big-text-1">SprintXplore</div>',
    '<div class="big-text-1">HDIMS</div>'
)
html = html.replace(
    'Protocol Concept &amp; Implementation',
    'Mobile healthcare data management app'
)
html = html.replace(
    'Wallet Analysis &amp; Scoring Engine',
    'Hospital &amp; department interfaces'
)

# Card 2: dot cowork -> WebChain
html = html.replace(
    '<div class="big-text-1">dot cowork</div>',
    '<div class="big-text-1">WebChain</div>'
)
html = html.replace(
    'CRM, Client Data &amp; Workflow',
    'Blockchain patient records on Ethereum'
)
html = html.replace(
    'Excel Inventory &amp; Digital Marketing',
    'FHIR standards &amp; smart contracts'
)

# Card 3: CONSTRUCTION -> CBlock
html = html.replace(
    '<div class="big-text-1">CONSTRUCTION</div>',
    '<div class="big-text-1">CBlock</div>'
)
html = html.replace(
    'Built frontend (HTML, CSS, JS)',
    'Carbon credit marketplace on Ethereum'
)
html = html.replace(
    'Completed successful web project',
    'Smart contract trading &amp; IPFS storage'
)

# Card 4: Future Goals -> DeFiScore
html = html.replace(
    '<div class="big-text-1 right">Future Goals</div>',
    '<div class="big-text-1 right">DeFiScore</div>'
)
html = html.replace(
    'Applying tech expertise',
    'Decentralized credit scoring protocol'
)
html = html.replace(
    'After Sales / Facility Maintenance Experience',
    'Zero-knowledge proofs &amp; DAO governance'
)

# ========================================================================
# 5) Section 4: Change "Education. Hackathons. Certifications." to just "Certifications"
# ========================================================================
html = html.replace(
    '<div class="big-text-3 text-section-4 desk vi-adjst">Education. Hackathons.<br>Certifications.</div>',
    '<div class="big-text-3 text-section-4 desk vi-adjst">Certifications &amp;<br>Achievements</div>'
)
html = html.replace(
    '<div class="big-text-3 text-section-4 mob">Education.<br>Hackathons.<br>Certifications.</div>',
    '<div class="big-text-3 text-section-4 mob">Certifications &amp;<br>Achievements</div>'
)
html = html.replace(
    '<div class="text-desc width-mob-90">I am a second-year B.Tech CSBS student continuously upskilling.  We are an integrated total solutions provider for industrial / office &amp; retail fit-out projects.</div>',
    '<div class="text-desc width-mob-90">Key certifications and recognition earned throughout my academic and professional journey.</div>'
)

# Replace the 3 circles content
# Circle 1: B.Tech CSBS -> Advanced Diploma in Java
html = html.replace(
    '<div class="stra-title">B.Tech<br>CSBS</div><div data-w-id="d13774df-788d-e92c-00ab-989bb79c0ac2" class="text-desc center strategy">Sri Sairam Engineering College (2023 - 2027)<br>Currently in my second year of study with a CGPA of 8.3.</div>',
    '<div class="stra-title">Java<br>Diploma</div><div data-w-id="d13774df-788d-e92c-00ab-989bb79c0ac2" class="text-desc center strategy">Advanced Diploma in Java Programming<br>Computer Software College (CSC) &bull; 2023</div>'
)

# Circle 2: AISSCE -> SIH Finalist
html = html.replace(
    '<div class="stra-title">AISSCE<br>Maths-CS</div><div data-w-id="821708b3-a122-9ccc-eaa6-4f8587af02ef" class="text-desc center strategy">Sunshine SSM Senior Secondary School (2023). Achieved strong foundation.</div>',
    '<div class="stra-title">SIH<br>Finalist</div><div data-w-id="821708b3-a122-9ccc-eaa6-4f8587af02ef" class="text-desc center strategy">Smart India Hackathon (SIH) Finalist &bull; 12/2025<br>Government of India</div>'
)

# Circle 3: Certificates & Awards -> AICTE Full Stack
html = html.replace(
    '<div class="stra-title">Certificates<br>&amp; Awards</div><div data-w-id="0f2992bb-68aa-b69a-c1fd-a41651b37e8f" class="text-desc center strategy">Java Full Stack w/ React &amp; AI. 1st Position Project Expo. SIH Finalist.</div>',
    '<div class="stra-title">Full Stack<br>AICTE</div><div data-w-id="0f2992bb-68aa-b69a-c1fd-a41651b37e8f" class="text-desc center strategy">Java Full Stack with React JS and AI &bull; 2024<br>AICTE Certified</div>'
)

# Mobile circles
html = html.replace(
    '<div class="stra-title">B.Tech<br>CSBS</div><div data-w-id="d360f780-9a6d-e9e9-d285-a8d144dc7226" class="text-desc center strategy">Sri Sairam Engineering College (2023 - 2027)<br>Currently in my second year of study with a CGPA of 8.3.</div>',
    '<div class="stra-title">Java<br>Diploma</div><div data-w-id="d360f780-9a6d-e9e9-d285-a8d144dc7226" class="text-desc center strategy">Advanced Diploma in Java Programming<br>Computer Software College (CSC) &bull; 2023</div>'
)
html = html.replace(
    '<div class="stra-title">AISSCE<br>Maths-CS</div><div class="text-desc center strategy _2">Sunshine SSM Senior Secondary School (2023). Achieved strong foundation.</div>',
    '<div class="stra-title">SIH<br>Finalist</div><div class="text-desc center strategy _2">Smart India Hackathon Finalist &bull; 12/2025<br>Government of India</div>'
)
html = html.replace(
    '<div class="stra-title">Certificates<br>&amp; Awards</div><div class="text-desc center strategy _3">Java Full Stack w/ React &amp; AI. 1st Position Project Expo. SIH Finalist.</div>',
    '<div class="stra-title">Full Stack<br>AICTE</div><div class="text-desc center strategy _3">Java Full Stack with React JS &amp; AI &bull; 2024<br>AICTE Certified</div>'
)

# ========================================================================
# 6) Remove everything from section-5 onwards and replace with a clean footer
# ========================================================================
# Find the start of the "Software & Web Projects" title section and everything after
# The section starts with: <div class="title-section-5 desk">
# And we need to remove from there to the end (before closing body/html or the JS scripts)

# Find the Webflow script tags at the end - we need to keep those
# Let's find the closing pattern - the scripts start with specific patterns
webflow_scripts_match = re.search(r'(<script src="https://cdn\.jsdelivr\.net.*?</html>)', html, re.DOTALL)

if not webflow_scripts_match:
    # Alternative - just find </body>
    webflow_scripts_match = re.search(r'(</body>.*?</html>)', html, re.DOTALL)

closing_content = webflow_scripts_match.group(1) if webflow_scripts_match else '</body></html>'

# Now find the start of sections to remove - from "Software & Web Projects" title
section5_start = html.find('<div class="title-section-5 desk">')

if section5_start == -1:
    print("ERROR: Could not find section-5 start marker!")
else:
    # Build the new footer section
    new_footer = '''
<!-- New Clean Footer -->
<div class="footer-v2">
<div class="footer-wrapper">
<div class="footer-container">
<div class="inner-footer">
<div class="inner-footer-left">
<div class="div-block-28">
<div class="text-title-footer" style="font-size: 2rem; font-weight: 600; color: white; margin-bottom: 1rem;">Venkata Krishna Balaji R</div>
<div class="text-desc" style="color: rgba(255,255,255,0.7); max-width: 400px;">Developer | Problem Solver | Tech Enthusiast<br>Building innovative solutions with code.</div>
<div style="margin-top: 1.5rem; display: flex; gap: 1rem; align-items: center;">
<a href="mailto:rsvkb2005@gmail.com" class="button orange w-inline-block" style="display: inline-block;"><div>Get in Touch</div></a>
</div>
</div>
</div>
<div class="inner-footer-right">
<div class="div-block-4 add-gap">
<div class="div-block-3">
<div class="footer-menu-container">
<div class="sub-heading orange footer">Quick Links</div>
<a href="#" class="footer-menu-link w-inline-block"><div>Home</div></a>
<a href="#about" class="footer-menu-link w-inline-block"><div>About Me</div></a>
</div>
<div class="footer-menu-container">
<div class="sub-heading orange footer">Contact</div>
<div class="text-desc">rsvkb2005@gmail.com</div>
<div class="text-desc">+91-6381908781</div>
<div class="text-desc" style="margin-top: 0.5rem;"><a href="https://linkedin.com/in/rsvkb" target="_blank" style="color: #ff9100;">LinkedIn</a></div>
</div>
</div>
</div>
</div>
</div>
<div class="inner-footer bottom">
<div class="inner-footer-bottom-v2">
<div class="text-desc right center-mobile" style="text-align: center; width: 100%;">2025 Venkata Krishna Balaji R &copy; Portfolio. All Rights Reserved.</div>
</div>
</div>
</div>
</div>
</div>
<!-- End New Footer -->

<div class="rail-for-section-4"><div class="section-4-rail"><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c909d" class="inner-sec-4rail"></div><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c909e" class="inner-sec-4rail s2"></div><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c909f" class="inner-sec-4rail s3"></div><div data-w-id="7a27a543-1b33-545e-e0e9-c271e88c90a0" class="inner-sec-4rail s4"></div></div></div>

'''

    # Find where closing scripts begin
    scripts_start = html.find('<script src="https://cdn.jsdelivr.net')
    if scripts_start == -1:
        # Try another pattern
        scripts_start = html.find('</body>')
    
    # Replace from section-5 start to scripts start with new footer
    html = html[:section5_start] + new_footer + html[scripts_start:]

# ========================================================================
# 7) Clean up CTA section references
# ========================================================================
# Remove any remaining "Bring Your Vision to Life" and "Send Your Inquiry" 
html = html.replace('Bring Your Vision to Life—Connect with ADM Today', 'Let\'s Connect')
html = html.replace('Bring Your Office Vision to Life—<br>Connect with adm Today', 'Let\'s Connect')
html = html.replace('Send Your Inquiry', 'Get in Touch')

# ========================================================================
# 8) About me description text fix
# ========================================================================
html = html.replace(
    'ADM Design and Build is a reliable interior designer &amp; builder in Singapore that provides integrated services for industrial / office &amp; retail spaces.',
    'I am a motivated and detail-oriented developer with a strong foundation in C, Java, Python, and MySQL, passionate about leveraging technology for innovative solutions.'
)

# Write the modified file
with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)

print("All sections restructured successfully!")
print("- About Me: Technical Skills -> Interests -> Education -> (scroll panels updated)")
print("- Section 3: experience -> Projects (HDIMS, WebChain, CBlock, DeFiScore)")
print("- Section 4: Education/Hackathons/Certifications -> Certifications & Achievements")
print("- Removed: Projects carousel, testimonials, CTA, old ADM footer")
print("- Added: Clean personal footer")
