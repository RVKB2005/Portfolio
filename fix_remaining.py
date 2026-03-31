import re

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# ========================================================================
# 1) Fix certifications description - find the exact text
# ========================================================================
# The description text after the certifications title
old_cert_desc = 'I am a second-year B.Tech CSBS student continuously upskilling.'
new_cert_desc = 'Key certifications and recognition earned throughout my academic and professional journey.'

if old_cert_desc in html:
    # Need to also remove the old ADM part that follows
    # Find the full sentence including the ADM part
    idx = html.find(old_cert_desc)
    # Look for the next </div> after this text
    end_div = html.find('</div>', idx)
    old_full = html[idx:end_div]
    print(f"Replacing cert desc: {repr(old_full[:100])}")
    html = html[:idx] + new_cert_desc + html[end_div:]
    print("  OK: Fixed certifications description")
else:
    print("  MISS: cert desc not found")

# ========================================================================
# 2) Remove everything from section-5 onwards to the closing scripts,
#    and insert new Contact section + clean footer
# ========================================================================
# Find section-5 title marker
section5_marker = '<div class="title-section-5 desk">'
s5_idx = html.find(section5_marker)

# Find the Webflow scripts at the very end
# They start with: <script src="https://cdn.jsdelivr.net
scripts_marker = '<script src="https://cdn.jsdelivr.net'
sc_idx = html.find(scripts_marker)

# Also need to find the old footer which is after section-5
# The footer starts with: <div class="footer-v2">
footer_marker = '<div class="footer-v2">'
footer_idx = html.find(footer_marker)

# Also find the </body> tag
body_end = html.find('</body>')

# We want to cut from section-5 to just before </body>
if s5_idx != -1 and body_end != -1:
    # Find the rail-for-section-4 div - we need to keep that
    rail_marker = '<div class="rail-for-section-4">'
    rail_idx = html.find(rail_marker, s5_idx)
    
    # Find end of rail section
    if rail_idx != -1:
        # The rail section ends with </div></div></div>
        rail_end = html.find('</div></div></div>', rail_idx) + len('</div></div></div>')
        rail_html = html[rail_idx:rail_end]
    else:
        rail_html = ''
    
    new_ending = '''
<!-- Contact Section -->
<div style="padding: 80px 5vw; background: #0a0a0a;">
<div style="max-width: 1200px; margin: 0 auto;">
<div style="text-align: center; margin-bottom: 60px;">
<div style="color: #ff9100; text-transform: uppercase; letter-spacing: 3px; font-size: 0.85rem; margin-bottom: 16px;">get in touch</div>
<div style="font-size: clamp(2rem, 5vw, 3.5rem); font-weight: 600; color: white; line-height: 1.2;">Let's Connect</div>
<div style="color: rgba(255,255,255,0.6); max-width: 600px; margin: 20px auto 0; font-size: 1rem; line-height: 1.6;">I am always open to discussing new opportunities, projects, and collaborations. Feel free to reach out!</div>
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
<!-- Clean Footer -->
<div style="padding: 30px 5vw; background: #050505; border-top: 1px solid rgba(255,145,0,0.1); text-align: center;">
<div style="color: rgba(255,255,255,0.4); font-size: 0.85rem;">&copy; 2025 Venkata Krishna Balaji R. All Rights Reserved.</div>
</div>
'''

    # Cut from section-5 to </body>, insert new ending + rail + the CMS popup section if needed
    # Also need to keep the cms-popup-project section for modals
    cms_marker = '<div class="cms-popup-project">'
    cms_idx = html.find(cms_marker, s5_idx)
    
    # Find the </body> closing
    html = html[:s5_idx] + new_ending + rail_html + html[body_end:]
    print(f"  OK: Replaced from section-5 (idx {s5_idx}) to </body> (idx {body_end})")
else:
    print(f"  MISS: s5={s5_idx}, body_end={body_end}")

# ========================================================================
# 3) Fix project section description text
# ========================================================================
old_proj_desc = 'I am a motivated and detail-oriented developer with a strong foundation in C, Java, Python, and MySQL, passionate about leveraging technology for innovative solutions. I gained hands-on experience in website development, project execution, and CRM.'
new_proj_desc = 'A showcase of software and blockchain projects I have designed and developed, from healthcare data platforms to decentralized finance protocols.'

if old_proj_desc in html:
    html = html.replace(old_proj_desc, new_proj_desc)
    print("  OK: Fixed project section desc")
else:
    # Try partial match
    old_part = 'I gained hands-on experience in website development, project execution, and CRM.'
    if old_part in html:
        html = html.replace(old_part, '')
        print("  OK: Removed old project section desc tail")
    else:
        print("  MISS: project desc not found")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)

print("\nDone! Remaining fixes applied.")
