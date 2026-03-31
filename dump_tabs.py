f=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html','r',encoding='utf-8')
c=f.read()
f.close()
out=open(r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\dump_tabs.txt','w',encoding='utf-8')

# Find tabs
for s in ['meta-about-black">Summary','meta-about-black">Technical','meta-about-black is-inline','meta-about-black small']:
    idx=c.find(s)
    out.write(f'[{s}] at {idx}:\n')
    if idx!=-1:
        out.write(c[max(0,idx-100):idx+300])
    out.write('\n\n')

# Card boundaries
for tag in ['scroll-card-item-v2 _1','scroll-card-item-v2 _2','scroll-card-item-v2 _3','scroll-card-item-v2 _4']:
    idx=c.find(tag)
    out.write(f'[{tag}] at {idx}\n')

# Mobile cards
for tag in ['scroll-mob-card _1','scroll-mob-card _2','scroll-mob-card _3','scroll-mob-card _4']:
    idx=c.find(tag)
    out.write(f'MOB [{tag}] at {idx}\n')
    if idx!=-1:
        out.write(c[idx:idx+150]+'\n')

out.close()
print('Done')
