import os

def process_a2(a2_text):
    # a-2 rotates c1/c2/c3 in to position (c1 moves down, c2 moves left, c3 moves right)
    # We will add c4, c5, c6 to simply start in the center (x:0, y:0) or wherever c1 starts
    
    # Let's clone c1's initial state for c4, c5, c6
    c1_state1 = '{id:"a-2-n",actionTypeId:"TRANSFORM_MOVE",config:{delay:0,easing:"",duration:500,target:{selector:".strategy-circle.c1",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","03cf502b-8a02-ae4c-0165-0cc0863a7d3c"]},xValue:0,yValue:60,xUnit:"px",yUnit:"vh",zUnit:"PX"}}'
    
    # We don't have selectorGuids for c4, c5, c6 so we will just use the selector class
    # Webflow IX2 falls back to selector if selectorGuids are missing/invalid
    c4_state1 = c1_state1.replace('.strategy-circle.c1', '.strategy-circle.c4').replace('"a-2-n"', '"a-2-c4"')
    c5_state1 = c1_state1.replace('.strategy-circle.c1', '.strategy-circle.c5').replace('"a-2-n"', '"a-2-c5"')
    c6_state1 = c1_state1.replace('.strategy-circle.c1', '.strategy-circle.c6').replace('"a-2-n"', '"a-2-c6"')
    
    c1_state2 = '{id:"a-2-n-2",actionTypeId:"TRANSFORM_MOVE",config:{delay:0,easing:"outCubic",duration:1200,target:{selector:".strategy-circle.c1",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","03cf502b-8a02-ae4c-0165-0cc0863a7d3c"]},xValue:0,yValue:0,xUnit:"px",yUnit:"vh",zUnit:"PX"}}'
    c4_state2 = c1_state2.replace('.strategy-circle.c1', '.strategy-circle.c4').replace('"a-2-n-2"', '"a-2-c4-2"')
    c5_state2 = c1_state2.replace('.strategy-circle.c1', '.strategy-circle.c5').replace('"a-2-n-2"', '"a-2-c5-2"')
    c6_state2 = c1_state2.replace('.strategy-circle.c1', '.strategy-circle.c6').replace('"a-2-n-2"', '"a-2-c6-2"')
    
    # Inject into the groups
    part1_marker = '{id:"a-2-n-5"'
    idx1 = a2_text.find(part1_marker)
    # Find the end of c3's config object
    idx1_end = a2_text.find('}}', idx1) + 2
    
    a2_new = a2_text[:idx1_end] + ',' + c4_state1 + ',' + c5_state1 + ',' + c6_state1 + a2_text[idx1_end:]
    
    part2_marker = '{id:"a-2-n-6"'
    idx2 = a2_new.find(part2_marker)
    idx2_end = a2_new.find('}}', idx2) + 2
    
    a2_new = a2_new[:idx2_end] + ',' + c4_state2 + ',' + c5_state2 + ',' + c6_state2 + a2_new[idx2_end:]
    return a2_new

def process_a22(a22_text):
    # a-22 expands circles to 40vw, and positions them.
    # c2 moves left/up, c3 moves right/up.
    # We will make c4 move bottom-left, c5 move straight down, c6 move bottom-right.
    
    # 1. State 1: initial rotation for everyone. Just clone c2's rotation for c4,c5,c6
    c2_rot1 = '{id:"a-22-n-4",actionTypeId:"TRANSFORM_ROTATE",config:{delay:0,easing:"",duration:500,target:{selector:".strategy-circle.c2",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","b99ac27b-7735-590c-82e1-4a0761afb68a"]},zValue:0,xUnit:"DEG",yUnit:"DEG",zUnit:"deg"}}'
    
    c4_rot1 = c2_rot1.replace('.strategy-circle.c2', '.strategy-circle.c4').replace('"a-22-n-4"', '"a-22-c4-rot1"')
    c5_rot1 = c2_rot1.replace('.strategy-circle.c2', '.strategy-circle.c5').replace('"a-22-n-4"', '"a-22-c5-rot1"')
    c6_rot1 = c2_rot1.replace('.strategy-circle.c2', '.strategy-circle.c6').replace('"a-22-n-4"', '"a-22-c6-rot1"')
    
    part1_marker = '{id:"a-22-n-5"'
    idx1 = a22_text.find(part1_marker)
    idx1_end = a22_text.find('}}', idx1) + 2
    a22_new = a22_text[:idx1_end] + ',' + c4_rot1 + ',' + c5_rot1 + ',' + c6_rot1 + a22_text[idx1_end:]
    
    # 2. State 2: move
    # c2 moves: x:-23vw, y:-5.5vw
    # c3 moves: x:23vw, y:-5.5vw
    # Let's add:
    # c4 moves: x:-23vw, y:20vw
    # c5 moves: x:0vw, y:25.5vw
    # c6 moves: x:23vw, y:20vw
    
    c2_move2 = '{id:"a-22-n-9",actionTypeId:"TRANSFORM_MOVE",config:{delay:0,easing:"outCubic",duration:1000,target:{selector:".strategy-circle.c2",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","b99ac27b-7735-590c-82e1-4a0761afb68a"]},xValue:-23,yValue:-5.5,xUnit:"vw",yUnit:"vw",zUnit:"PX"}}'
    
    c4_move2 = c2_move2.replace('.strategy-circle.c2', '.strategy-circle.c4').replace('"a-22-n-9"', '"a-22-c4-move2"').replace('xValue:-23,yValue:-5.5', 'xValue:-23,yValue:30')
    c5_move2 = c2_move2.replace('.strategy-circle.c2', '.strategy-circle.c5').replace('"a-22-n-9"', '"a-22-c5-move2"').replace('xValue:-23,yValue:-5.5', 'xValue:0,yValue:36')
    c6_move2 = c2_move2.replace('.strategy-circle.c2', '.strategy-circle.c6').replace('"a-22-n-9"', '"a-22-c6-move2"').replace('xValue:-23,yValue:-5.5', 'xValue:23,yValue:30')
    
    # 3. State 2: rotation
    # c2 rotates -90deg, c3 rotates 90deg, let's keep c4/c5/c6 at 0 or rotate them matching bottom
    c2_rot2 = '{id:"a-22-n-10",actionTypeId:"TRANSFORM_ROTATE",config:{delay:0,easing:"outCubic",duration:1000,target:{selector:".strategy-circle.c2",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","b99ac27b-7735-590c-82e1-4a0761afb68a"]},zValue:-90,xUnit:"DEG",yUnit:"DEG",zUnit:"deg"}}'
    c4_rot2 = c2_rot2.replace('.strategy-circle.c2', '.strategy-circle.c4').replace('"a-22-n-10"', '"a-22-c4-rot2"').replace('zValue:-90', 'zValue:-180')
    c5_rot2 = c2_rot2.replace('.strategy-circle.c2', '.strategy-circle.c5').replace('"a-22-n-10"', '"a-22-c5-rot2"').replace('zValue:-90', 'zValue:0')
    c6_rot2 = c2_rot2.replace('.strategy-circle.c2', '.strategy-circle.c6').replace('"a-22-n-10"', '"a-22-c6-rot2"').replace('zValue:-90', 'zValue:180')
    
    # Strategy container size adjustment
    # Currently a-22-n-7 adjusts .strategy-container to height 55vw. We need to boost it to 85vw.
    a22_new = a22_new.replace('heightValue:55', 'heightValue:85')
    
    part2_marker = '{id:"a-22-n-11"'
    idx2 = a22_new.find(part2_marker)
    idx2_end = a22_new.find('}}', idx2) + 2
    
    # Make sure we use 1000 instead of 1e3 if required, but 1e3 works in JSON if it's JS literal.
    # The original has duration:1e3. We used duration:1000 in our clones. Both are identical in js obj.
    
    injected_moves = c4_move2 + ',' + c5_move2 + ',' + c6_move2 + ',' + c4_rot2 + ',' + c5_rot2 + ',' + c6_rot2
    a22_new = a22_new[:idx2_end] + ',' + injected_moves + a22_new[idx2_end:]
    
    return a22_new

with open('a2.txt', encoding='utf-8') as f:
    orig_a2 = f.read()
    
with open('a22.txt', encoding='utf-8') as f:
    orig_a22 = f.read()

new_a2 = process_a2(orig_a2)
new_a22 = process_a22(orig_a22)

# Write to modified JS
js_path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\cdn.prod.website-files.com\68f8983186a14adafbf05ee2\js\webflow.schunk.a9ed517300d74e6d.js'

with open(js_path, encoding='utf-8', errors='ignore') as f:
    js = f.read()

# Make backup if not exists
if not os.path.exists(js_path + '.a9_backup'):
    with open(js_path + '.a9_backup', 'w', encoding='utf-8') as f:
        f.write(js)

js = js.replace(orig_a2, new_a2)
js = js.replace(orig_a22, new_a22)

with open(js_path, 'w', encoding='utf-8') as f:
    f.write(js)

print("Successfully patched Webflow IX2 animation data with c4, c5 and c6!")

