f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()

# Find card 2 exact boundaries using index
c2s=c.find('<div class="scroll-card-item-v2 _2">')
c3s=c.find('<div class="scroll-card-item-v2 _3">')

print(f'Card 2: {c2s} to {c3s}')

old_card2 = c[c2s:c3s]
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

c = c[:c2s] + new_card2 + c[c3s:]
print(f'Replaced card 2 ({len(old_card2)} -> {len(new_card2)} chars)')

# Verify all 4 cards
import re
for tag in ['scroll-card-item-v2 _1','scroll-card-item-v2 _2','scroll-card-item-v2 _3','scroll-card-item-v2 _4']:
    idx=c.find(tag)
    accent=c.find('accent-text-v2',idx)
    end_accent=c.find('<',accent+len('accent-text-v2">')+1)
    print(f'  {tag}: {c[accent:end_accent+50]}')

f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','w',encoding='utf-8')
f.write(c)
f.close()
print('Saved.')
