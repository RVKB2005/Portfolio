"""
Swap card 2 and card 3 content.
Currently: _2=Interests, _3=Education (but animation shows them reversed)
Fix: _2=Education, _3=Interests (so animation maps correctly)
"""
f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()

c2s=c.find('<div class="scroll-card-item-v2 _2">')
c3s=c.find('<div class="scroll-card-item-v2 _3">')
c4s=c.find('<div class="scroll-card-item-v2 _4">')

print(f'_2 at {c2s}, _3 at {c3s}, _4 at {c4s}')

card2_content = c[c2s:c3s]
card3_content = c[c3s:c4s]

print(f'Card2 content (first 80): {card2_content[:80]}')
print(f'Card3 content (first 80): {card3_content[:80]}')

# Swap: put education (card2 content) into _3, put interests (card3 content) into _2
# But we also swap the class numbers so they stay at _2 and _3
new_card2 = card3_content.replace('scroll-card-item-v2 _3"', 'scroll-card-item-v2 _2"', 1)
new_card3 = card2_content.replace('scroll-card-item-v2 _2"', 'scroll-card-item-v2 _3"', 1)

c = c[:c2s] + new_card2 + new_card3 + c[c4s:]

# Verify
for tag in ['scroll-card-item-v2 _1','scroll-card-item-v2 _2','scroll-card-item-v2 _3','scroll-card-item-v2 _4']:
    idx=c.find(tag)
    accent_start=c.find('>',c.find('accent-text-v2',idx))+1
    accent_end=c.find('<',accent_start)
    print(f'  {tag} -> "{c[accent_start:accent_end]}"')

f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','w',encoding='utf-8')
f.write(c)
f.close()
print('Saved.')
