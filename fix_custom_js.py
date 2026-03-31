import os

filepath = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# We need to replace the custom animation code block with a fixed version
old_code_start = '<!-- Custom extra circles animation:'
old_code_end = '<!-- REMOVE END -->' # We will do a substring replacement

idx_start = content.find(old_code_start)
if idx_start == -1:
    print("Old code block not found.")
else:
    idx_end = content.find('</script>', idx_start) + len('</script>')
    old_code = content[idx_start:idx_end]

    new_code = '''<!-- Custom extra circles animation: mirrors Webflow IX2 for c4/c5/c6 -->
  <style>
    /* Initially hide extra circles just like c1/c2/c3 before animation */
    /* Give them the same absolute position logic as the other circles */
    .strategy-circle.extra-cert-circle {
      position: absolute;
      top: 0; left: 0; right: 0; bottom: 0; margin: auto;
      width: 22vw !important;
      height: 22vw !important;
      opacity: 0 !important;
      pointer-events: none;
      transform: translate3d(0vw, 40vh, 0px) scale(0.5) !important;
      transition: width 1s cubic-bezier(0.215, 0.61, 0.355, 1), 
                  height 1s cubic-bezier(0.215, 0.61, 0.355, 1), 
                  transform 1s cubic-bezier(0.215, 0.61, 0.355, 1), 
                  opacity 0.6s ease;
      z-index: 10;
    }
    
    /* When section is active, show them */
    .strategy-circle.extra-cert-circle.cert-visible {
      opacity: 1 !important;
      width: 40vw !important;
      height: 40vw !important;
      pointer-events: auto;
    }
    
    /* Specific end locations for c4, c5, c6 */
    .strategy-circle.c4.extra-cert-circle.cert-visible {
      transform: translate3d(-23vw, 25vw, 0px) scale(1) !important;
    }
    .strategy-circle.c5.extra-cert-circle.cert-visible {
      transform: translate3d(0vw, 30.5vw, 0px) scale(1) !important;
    }
    .strategy-circle.c6.extra-cert-circle.cert-visible {
      transform: translate3d(23vw, 25vw, 0px) scale(1) !important;
    }

    /* Dynamically increase section height to fit 6 circles */
    .strategy-container.expanded-for-6 {
      height: 85vw !important;
      margin-bottom: 25vw !important;
      transition: height 1s cubic-bezier(0.215, 0.61, 0.355, 1), margin-bottom 1s cubic-bezier(0.215, 0.61, 0.355, 1);
    }
    
    /* When expanded, show text */
    .strategy-circle.extra-cert-circle .text-desc.center.strategy {
      opacity: 0 !important;
      transition: opacity 1s ease;
    }
    .strategy-circle.extra-cert-circle.cert-expanded .text-desc.center.strategy {
      opacity: 1 !important;
    }
  </style>
  <script>
  (function() {
    // Mirror Webflow's IX2 behavior for c4/c5/c6 extra circles
    
    function onCertSectionEnter() {
      const container = document.querySelector('.strategy-container');
      if (container) container.classList.add('expanded-for-6');
      
      const extras = document.querySelectorAll('.strategy-circle.extra-cert-circle');
      extras.forEach(function(el) {
        el.classList.add('cert-visible');
      });
      // After a delay, show expanded state text
      setTimeout(function() {
        extras.forEach(function(el) {
          el.classList.add('cert-expanded');
        });
      }, 1000);
    }
    
    function onCertSectionLeave() {
      const container = document.querySelector('.strategy-container');
      if (container) container.classList.remove('expanded-for-6');
      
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
        // The container expands dynamically, so check against top
        const inView = rect.top < vh * 0.55 && rect.bottom > vh * 0.1;
        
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
    
    content = content.replace(old_code, new_code)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Successfully updated custom JS and CSS!")
