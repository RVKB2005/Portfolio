#!/usr/bin/env python3
"""
Add c4/c5/c6 circles to the Certifications section and inject custom scroll animation JS.
"""

import shutil, re

path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html'
backup = path + '.circles_backup'

# Backup first
shutil.copy2(path, backup)
print(f"Backup created: {backup}")

with open(path, encoding='utf-8') as f:
    content = f.read()

# ============================================================
# 1. Add c4/c5/c6 circles after the existing c3 in strategy-container (desktop)
# ============================================================
old_desktop_container = '''      <div data-w-id="b3f8fef3-e717-afb8-6c65-a644c56fcc7f" class="strategy-container">
        <div data-w-id="487dec34-9760-df7b-b68d-2bb73b904e39" class="strategy-circle c1"><img
            src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06013_icon-str-1.svg"
            loading="lazy" alt="" class="ico-stra">
          <div class="stra-title">B.Tech<br>CSBS</div>
          <div data-w-id="d13774df-788d-e92c-00ab-989bb79c0ac2" class="text-desc center strategy">Sri Sairam Engineering
            College (2023 - 2027)<br>Currently in my second year of study with a CGPA of 8.3.</div>
        </div>
        <div data-w-id="caaf14d2-61de-09a2-efe6-9fb5a36eee0c" class="strategy-circle c2"><img
            src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06012_icon-str-3.svg"
            loading="lazy" alt="" class="ico-stra">
          <div class="stra-title">AISSCE<br>Maths-CS</div>
          <div data-w-id="821708b3-a122-9ccc-eaa6-4f8587af02ef" class="text-desc center strategy">Sunshine SSM Senior
            Secondary School (2023). Achieved strong foundation.</div>
        </div>
        <div data-w-id="5306eab6-ba48-c122-b592-1fa5038053e9" class="strategy-circle c3"><img
            src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06011_icon-str-2.svg"
            loading="lazy" alt="" class="ico-stra">
          <div class="stra-title">Certificates<br>& Awards</div>
          <div data-w-id="0f2992bb-68aa-b69a-c1fd-a41651b37e8f" class="text-desc center strategy">Java Full Stack w/
            React & AI. 1st Position Project Expo. SIH Finalist.</div>
        </div>
      </div>'''

new_desktop_container = '''      <div data-w-id="b3f8fef3-e717-afb8-6c65-a644c56fcc7f" class="strategy-container">
        <div data-w-id="487dec34-9760-df7b-b68d-2bb73b904e39" class="strategy-circle c1"><img
            src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06013_icon-str-1.svg"
            loading="lazy" alt="" class="ico-stra">
          <div class="stra-title">B.Tech<br>CSBS</div>
          <div data-w-id="d13774df-788d-e92c-00ab-989bb79c0ac2" class="text-desc center strategy">Sri Sairam Engineering
            College (2023 - 2027)<br>Currently in my second year of study with a CGPA of 8.3.</div>
        </div>
        <div data-w-id="caaf14d2-61de-09a2-efe6-9fb5a36eee0c" class="strategy-circle c2"><img
            src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06012_icon-str-3.svg"
            loading="lazy" alt="" class="ico-stra">
          <div class="stra-title">AISSCE<br>Maths-CS</div>
          <div data-w-id="821708b3-a122-9ccc-eaa6-4f8587af02ef" class="text-desc center strategy">Sunshine SSM Senior
            Secondary School (2023). Achieved strong foundation.</div>
        </div>
        <div data-w-id="5306eab6-ba48-c122-b592-1fa5038053e9" class="strategy-circle c3"><img
            src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06011_icon-str-2.svg"
            loading="lazy" alt="" class="ico-stra">
          <div class="stra-title">Certificates<br>& Awards</div>
          <div data-w-id="0f2992bb-68aa-b69a-c1fd-a41651b37e8f" class="text-desc center strategy">Java Full Stack w/
            React & AI. 1st Position Project Expo. SIH Finalist.</div>
        </div>
        <div class="strategy-circle c4 extra-cert-circle"><img
            src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06013_icon-str-1.svg"
            loading="lazy" alt="" class="ico-stra">
          <div class="stra-title">AWS Cloud<br>Practitioner</div>
          <div class="text-desc center strategy">Amazon Web Services – Cloud Foundations certification. Covers core AWS services, cloud concepts, security, pricing, and support.</div>
        </div>
        <div class="strategy-circle c5 extra-cert-circle"><img
            src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06012_icon-str-3.svg"
            loading="lazy" alt="" class="ico-stra">
          <div class="stra-title">Smart India<br>Hackathon</div>
          <div class="text-desc center strategy">SIH 2024 Finalist – Built a blockchain-powered FHIR-based healthcare data exchange platform under the Ministry of Health.</div>
        </div>
        <div class="strategy-circle c6 extra-cert-circle"><img
            src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06011_icon-str-2.svg"
            loading="lazy" alt="" class="ico-stra">
          <div class="stra-title">Google UX<br>Design</div>
          <div class="text-desc center strategy">Google-issued UX Design Certificate – Mastered user research, wireframing, prototyping, and usability testing methodologies.</div>
        </div>
      </div>'''

# ============================================================
# 2. Add c4/c5/c6 slides to the mobile swiper
# ============================================================
old_mobile_swiper = '''      <div class="mobile-three-cricle">
        <div class="swiper three-circle-mobs">
          <div class="swiper-wrapper">
            <div class="swiper-slide">
              <div data-w-id="d360f780-9a6d-e9e9-d285-a8d144dc7220" class="strategy-circle c1"><img
                  src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06013_icon-str-1.svg"
                  loading="lazy" alt="" class="ico-stra">
                <div class="stra-title">B.Tech<br>CSBS</div>
                <div data-w-id="d360f780-9a6d-e9e9-d285-a8d144dc7226" class="text-desc center strategy">Sri Sairam
                  Engineering College (2023 - 2027)<br>Currently in my second year of study with a CGPA of 8.3.</div>
              </div>
            </div>
            <div class="swiper-slide">
              <div data-w-id="72390665-8ba1-39bb-139f-cc0ead5c5544" class="strategy-circle c2"><img
                  src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06012_icon-str-3.svg"
                  loading="lazy" alt="" class="ico-stra">
                <div class="stra-title">AISSCE<br>Maths-CS</div>
                <div class="text-desc center strategy _2">Sunshine SSM Senior Secondary School (2023). Achieved strong
                  foundation.</div>
              </div>
            </div>
            <div class="swiper-slide">
              <div data-w-id="ac89da25-5e5b-1246-3382-a703fe9b35ed" class="strategy-circle c3"><img
                  src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06011_icon-str-2.svg"
                  loading="lazy" alt="" class="ico-stra">
                <div class="stra-title">Certificates<br>& Awards</div>
                <div class="text-desc center strategy _3">Java Full Stack w/ React & AI. 1st Position Project Expo. SIH
                  Finalist.</div>
              </div>
            </div>
          </div>
        </div>
      </div>'''

new_mobile_swiper = '''      <div class="mobile-three-cricle">
        <div class="swiper three-circle-mobs">
          <div class="swiper-wrapper">
            <div class="swiper-slide">
              <div data-w-id="d360f780-9a6d-e9e9-d285-a8d144dc7220" class="strategy-circle c1"><img
                  src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06013_icon-str-1.svg"
                  loading="lazy" alt="" class="ico-stra">
                <div class="stra-title">B.Tech<br>CSBS</div>
                <div data-w-id="d360f780-9a6d-e9e9-d285-a8d144dc7226" class="text-desc center strategy">Sri Sairam
                  Engineering College (2023 - 2027)<br>Currently in my second year of study with a CGPA of 8.3.</div>
              </div>
            </div>
            <div class="swiper-slide">
              <div data-w-id="72390665-8ba1-39bb-139f-cc0ead5c5544" class="strategy-circle c2"><img
                  src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06012_icon-str-3.svg"
                  loading="lazy" alt="" class="ico-stra">
                <div class="stra-title">AISSCE<br>Maths-CS</div>
                <div class="text-desc center strategy _2">Sunshine SSM Senior Secondary School (2023). Achieved strong
                  foundation.</div>
              </div>
            </div>
            <div class="swiper-slide">
              <div data-w-id="ac89da25-5e5b-1246-3382-a703fe9b35ed" class="strategy-circle c3"><img
                  src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06011_icon-str-2.svg"
                  loading="lazy" alt="" class="ico-stra">
                <div class="stra-title">Certificates<br>& Awards</div>
                <div class="text-desc center strategy _3">Java Full Stack w/ React & AI. 1st Position Project Expo. SIH
                  Finalist.</div>
              </div>
            </div>
            <div class="swiper-slide">
              <div class="strategy-circle c4"><img
                  src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06013_icon-str-1.svg"
                  loading="lazy" alt="" class="ico-stra">
                <div class="stra-title">AWS Cloud<br>Practitioner</div>
                <div class="text-desc center strategy">Amazon Web Services – Cloud Foundations. Covers core AWS services,
                  cloud concepts, security, pricing, and support.</div>
              </div>
            </div>
            <div class="swiper-slide">
              <div class="strategy-circle c5"><img
                  src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06012_icon-str-3.svg"
                  loading="lazy" alt="" class="ico-stra">
                <div class="stra-title">Smart India<br>Hackathon</div>
                <div class="text-desc center strategy">SIH 2024 Finalist – Blockchain-powered FHIR healthcare data
                  exchange platform under Ministry of Health.</div>
              </div>
            </div>
            <div class="swiper-slide">
              <div class="strategy-circle c6"><img
                  src="../cdn.prod.website-files.com/68f8983186a14adafbf05ee2/68f8983186a14adafbf06011_icon-str-2.svg"
                  loading="lazy" alt="" class="ico-stra">
                <div class="stra-title">Google UX<br>Design</div>
                <div class="text-desc center strategy">Google-issued UX Design Certificate – User research, wireframing,
                  prototyping, and usability testing.</div>
              </div>
            </div>
          </div>
        </div>
      </div>'''

# ============================================================
# 3. Custom CSS + JS to animate c4/c5/c6 the same way Webflow does c1/c2/c3
# ============================================================
custom_animation_code = '''
  <!-- Custom extra circles animation: mirrors Webflow IX2 for c4/c5/c6 -->
  <style>
    /* Initially hide extra circles just like c1/c2/c3 before animation */
    .strategy-circle.extra-cert-circle {
      width: 22vw;
      height: 22vw;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.4s ease;
    }
    /* When section is active, show them */
    .strategy-circle.extra-cert-circle.cert-visible {
      opacity: 1;
      pointer-events: auto;
    }
    /* When expanded, show text */
    .strategy-circle.extra-cert-circle .text-desc.center.strategy {
      opacity: 0;
      transition: opacity 1s ease;
    }
    .strategy-circle.extra-cert-circle.cert-expanded .text-desc.center.strategy {
      opacity: 1;
    }
  </style>
  <script>
  (function() {
    // Mirror Webflow's IX2 behavior for c4/c5/c6 extra circles
    // Webflow expands .strategy-circle to 40vw and moves c2 left, c3 right on scroll-in
    // We do the same conceptually for c4/c5/c6 but triggered by the SAME section scroll
    
    function onCertSectionEnter() {
      const extras = document.querySelectorAll('.strategy-circle.extra-cert-circle');
      extras.forEach(function(el) {
        el.classList.add('cert-visible');
      });
      // After a delay, show expanded state text
      setTimeout(function() {
        extras.forEach(function(el) {
          el.classList.add('cert-expanded');
        });
      }, 1200);
    }
    
    function onCertSectionLeave() {
      const extras = document.querySelectorAll('.strategy-circle.extra-cert-circle');
      extras.forEach(function(el) {
        el.classList.remove('cert-visible', 'cert-expanded');
      });
    }
    
    document.addEventListener('DOMContentLoaded', function() {
      const container = document.querySelector('.strategy-container');
      if (!container) return;
      
      let entered = false;
      
      function checkVisibility() {
        const rect = container.getBoundingClientRect();
        const vh = window.innerHeight;
        const inView = rect.top < vh * 0.6 && rect.bottom > vh * 0.2;
        
        if (inView && !entered) {
          entered = true;
          onCertSectionEnter();
        } else if (!inView && entered) {
          entered = false;
          onCertSectionLeave();
        }
      }
      
      window.addEventListener('scroll', checkVisibility, { passive: true });
      checkVisibility();
    });
  })();
  </script>'''

# Apply the replacements  
print("Replacing desktop container...")
if old_desktop_container in content:
    content = content.replace(old_desktop_container, new_desktop_container, 1)
    print("  ✓ Desktop container replaced")
else:
    print("  ✗ Desktop container NOT FOUND - checking...")
    # Try to find it partially
    partial = 'data-w-id="b3f8fef3-e717-afb8-6c65-a644c56fcc7f" class="strategy-container"'
    idx = content.find(partial)
    print(f"  Partial match at: {idx}")
    if idx >= 0:
        print(f"  Context: {content[idx:idx+200]}")

print("Replacing mobile swiper...")
if old_mobile_swiper in content:
    content = content.replace(old_mobile_swiper, new_mobile_swiper, 1)
    print("  ✓ Mobile swiper replaced")
else:
    print("  ✗ Mobile swiper NOT FOUND")
    
# Inject the custom animation code before </body>
print("Injecting custom animation code...")
if custom_animation_code not in content:
    content = content.replace('</body>', custom_animation_code + '\n</body>', 1)
    print("  ✓ Custom animation code injected")
else:
    print("  Already present")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("\nDone! File updated successfully.")
