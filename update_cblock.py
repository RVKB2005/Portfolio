"""
Replaces the first project 'SprintXplore' in the rotating 3D box section with 'CBlock'
according to user's specifications.
Preserves all HTML structure, just swapping the text and link.
"""
f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()

# The target area is where SprintXplore is defined in the grid
idx = c.find('SprintXplore')
if idx != -1:
    # Find the start of the title wrapper for this slide
    # We search forward from an earlier point instead of rfind to be safe
    # Let's find the text "01" right before it
    idx_01 = c.rfind('<div class="number-text v2">01</div>', 0, idx)
    start_tag = c.rfind('<div class="title-wrapper-c-v2">', 0, idx_01)
    
    # Find the end of this slide's content wrapper
    end_tag = c.find('</div>\n                  </div>', idx)
    if end_tag != -1:
        end_tag += len('</div>\n                  </div>')
        
    if start_tag != -1 and end_tag != -1 and start_tag < end_tag:
        # We will replace this entire chunk with the new CBlock structure
        # keeping the EXACT same classes
        new_content = '''<div class="title-wrapper-c-v2">
                        <div class="number-text v2">01</div>
                        <div class="big-title-v2 m-v2">CBlock</div>
                      </div>
                      <div class="project-detail-wrapper">
                        <div class="project-detail-row">
                          <div class="bullet-wrapper"><img loading="lazy"
                              src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20eb07_661502440eb1dc839a_orange%20bullet.svg"
                              alt="" class="img-bullet home"></div>
                          <div class="text-desc v3" style="max-width: 90%;">A blockchain-powered carbon credit marketplace on Ethereum for secure and transparent trading.</div>
                        </div>
                        <div class="project-detail-row">
                          <div class="bullet-wrapper"><img loading="lazy"
                              src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20eb07_661502440eb1dc839a_orange%20bullet.svg"
                              alt="" class="img-bullet home"></div>
                          <div class="text-desc v3" style="max-width: 90%;">Smart contracts automate verification, issuance, trading, and retirement with IPFS storage.</div>
                        </div>
                        <div class="project-detail-row">
                          <div class="bullet-wrapper"><img loading="lazy"
                              src="../cdn.prod.website-files.com/68b69beea89e06e32c20e76e/68b69beea89e06e32c20eb07_661502440eb1dc839a_orange%20bullet.svg"
                              alt="" class="img-bullet home"></div>
                          <div class="text-desc v3" style="max-width: 90%;">Built with React.js, Node.js, MetaMask, and IPFS for scalable management.</div>
                        </div>
                        
                        <div style="margin-top: 25px;">
                          <a href="https://youtu.be/I936C3rUE3E?si=8REHSucdmOiaJVh1" target="_blank" class="button-primary-v2 w-inline-block" style="display: inline-flex; align-items: center; padding: 12px 24px; background-color: #ff9100; border-radius: 4px; color: #fff; text-decoration: none; font-weight: 500; transition: background-color 0.3s; gap: 8px;">
                              <span>See Full Solution on YouTube</span>
                              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg>
                          </a>
                        </div>
                      </div>'''
                      
        c = c[:start_tag] + new_content + c[end_tag:]
        
        f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','w',encoding='utf-8')
        f.write(c)
        f.close()
        print("Successfully replaced SprintXplore with CBlock.")
    else:
        print("Could not find proper start", start_tag, "and end bounds", end_tag)
else:
    print("SprintXplore not found.")
