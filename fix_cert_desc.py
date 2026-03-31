path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html'
with open(path, encoding='utf-8') as f:
    lines = f.readlines()

# Lines 2435-2436 (0-indexed: 2434-2435)
old_2435 = lines[2434]
old_2436 = lines[2435]
print('LINE 2435:', repr(old_2435))
print('LINE 2436:', repr(old_2436))

new_line = ('          <div class="text-desc width-mob-90">I am a second-year B.Tech CSBS student with a passion for blockchain,'
            ' web, and mobile development. I actively participate in hackathons and continuously upskill through'
            ' industry-recognized certifications.</div>\r\n')

lines[2434] = new_line
lines[2435] = ''   # remove the continuation line

with open(path, 'w', encoding='utf-8') as f:
    f.writelines(lines)
print('DONE')
