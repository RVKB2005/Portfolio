"""
Swap cards 3 and 4, and their tab labels.
Current: _3=Interests, _4=Experience | Tabs: ...Interests, Experience
New:     _3=Experience, _4=Interests  | Tabs: ...Experience, Interests
"""
f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()

# 1. Swap tab labels 3 and 4
# Currently: ...Education</div>...<Interests</div>...</small>Experience</div>
# Use a temp placeholder to avoid collision
c = c.replace('<div class="meta-about-black">Interests</div>', '<div class="meta-about-black">%%TEMP%%</div>', 1)
c = c.replace('<div class="meta-about-black small">Experience</div>', '<div class="meta-about-black small">Interests</div>', 1)
c = c.replace('<div class="meta-about-black">%%TEMP%%</div>', '<div class="meta-about-black">Experience</div>', 1)
print('Tab labels swapped')

# 2. Swap card _3 and card _4 content
c3s = c.find('<div class="scroll-card-item-v2 _3">')
c4s = c.find('<div class="scroll-card-item-v2 _4">')
# Find end of card 4 (look for img-point-black-v2 after _4 start)
img_pt = c.find('img-point-black-v2', c4s)
c4e = c.find('</div>', img_pt) + len('</div>')

card3 = c[c3s:c4s]
card4 = c[c4s:c4e]

print(f'Card3 ({len(card3)} chars): {card3[:60]}')
print(f'Card4 ({len(card4)} chars): {card4[:60]}')

# Swap, keeping the _3 and _4 class numbers correct
new_card3 = card4.replace('scroll-card-item-v2 _4"', 'scroll-card-item-v2 _3"', 1)
new_card4 = card3.replace('scroll-card-item-v2 _3"', 'scroll-card-item-v2 _4"', 1)

c = c[:c3s] + new_card3 + new_card4 + c[c4e:]

# Verify
for tag in ['scroll-card-item-v2 _1','scroll-card-item-v2 _2','scroll-card-item-v2 _3','scroll-card-item-v2 _4']:
    idx=c.find(tag)
    a=c.find('>',c.find('accent-text-v2',idx))+1
    print(f'  {tag[-1]} -> "{c[a:c.find("<",a)]}"')

# Verify tabs
for t in ['meta-about-black">Technical','meta-about-black">Education','meta-about-black">Experience','meta-about-black">Interests','meta-about-black small']:
    idx=c.find(t)
    print(f'  TAB: {c[idx:idx+55]}')

f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','w',encoding='utf-8')
f.write(c)
f.close()
print('Saved.')
