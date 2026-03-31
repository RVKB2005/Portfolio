import os

def process_a2(a2_text):
    c1_state1 = '{id:"a-2-n",actionTypeId:"TRANSFORM_MOVE",config:{delay:0,easing:"",duration:500,target:{selector:".strategy-circle.c1",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","03cf502b-8a02-ae4c-0165-0cc0863a7d3c"]},xValue:0,yValue:60,xUnit:"px",yUnit:"vh",zUnit:"PX"}}'
    
    c4_state1 = c1_state1.replace('.strategy-circle.c1', '.strategy-circle.c4').replace('"a-2-n"', '"a-2-c4"').replace('"03cf502b-8a02-ae4c-0165-0cc0863a7d3c"', '"c4-uid"')
    c5_state1 = c1_state1.replace('.strategy-circle.c1', '.strategy-circle.c5').replace('"a-2-n"', '"a-2-c5"').replace('"03cf502b-8a02-ae4c-0165-0cc0863a7d3c"', '"c5-uid"')
    c6_state1 = c1_state1.replace('.strategy-circle.c1', '.strategy-circle.c6').replace('"a-2-n"', '"a-2-c6"').replace('"03cf502b-8a02-ae4c-0165-0cc0863a7d3c"', '"c6-uid"')
    
    c1_state2 = '{id:"a-2-n-2",actionTypeId:"TRANSFORM_MOVE",config:{delay:0,easing:"outCubic",duration:1200,target:{selector:".strategy-circle.c1",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","03cf502b-8a02-ae4c-0165-0cc0863a7d3c"]},xValue:0,yValue:0,xUnit:"px",yUnit:"vh",zUnit:"PX"}}'
    
    c4_state2 = c1_state2.replace('.strategy-circle.c1', '.strategy-circle.c4').replace('"a-2-n-2"', '"a-2-c4-2"').replace('"03cf502b-8a02-ae4c-0165-0cc0863a7d3c"', '"c4-uid"')
    c5_state2 = c1_state2.replace('.strategy-circle.c1', '.strategy-circle.c5').replace('"a-2-n-2"', '"a-2-c5-2"').replace('"03cf502b-8a02-ae4c-0165-0cc0863a7d3c"', '"c5-uid"')
    c6_state2 = c1_state2.replace('.strategy-circle.c1', '.strategy-circle.c6').replace('"a-2-n-2"', '"a-2-c6-2"').replace('"03cf502b-8a02-ae4c-0165-0cc0863a7d3c"', '"c6-uid"')
    
    part1_marker = '{id:"a-2-n-5"'
    idx1 = a2_text.find(part1_marker)
    idx1_end = a2_text.find('}}', idx1) + 2
    
    a2_new = a2_text[:idx1_end] + ',' + c4_state1 + ',' + c5_state1 + ',' + c6_state1 + a2_text[idx1_end:]
    
    part2_marker = '{id:"a-2-n-6"'
    idx2 = a2_new.find(part2_marker)
    idx2_end = a2_new.find('}}', idx2) + 2
    
    a2_new = a2_new[:idx2_end] + ',' + c4_state2 + ',' + c5_state2 + ',' + c6_state2 + a2_new[idx2_end:]
    return a2_new

def process_a22(a22_text):
    c2_rot1 = '{id:"a-22-n-4",actionTypeId:"TRANSFORM_ROTATE",config:{delay:0,easing:"",duration:500,target:{selector:".strategy-circle.c2",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","b99ac27b-7735-590c-82e1-4a0761afb68a"]},zValue:0,xUnit:"DEG",yUnit:"DEG",zUnit:"deg"}}'
    
    c4_rot1 = c2_rot1.replace('.strategy-circle.c2', '.strategy-circle.c4').replace('"a-22-n-4"', '"a-22-c4-rot1"').replace('"b99ac27b-7735-590c-82e1-4a0761afb68a"', '"c4-uid"')
    c5_rot1 = c2_rot1.replace('.strategy-circle.c2', '.strategy-circle.c5').replace('"a-22-n-4"', '"a-22-c5-rot1"').replace('"b99ac27b-7735-590c-82e1-4a0761afb68a"', '"c5-uid"')
    c6_rot1 = c2_rot1.replace('.strategy-circle.c2', '.strategy-circle.c6').replace('"a-22-n-4"', '"a-22-c6-rot1"').replace('"b99ac27b-7735-590c-82e1-4a0761afb68a"', '"c6-uid"')
    
    part1_marker = '{id:"a-22-n-5"'
    idx1 = a22_text.find(part1_marker)
    idx1_end = a22_text.find('}}', idx1) + 2
    a22_new = a22_text[:idx1_end] + ',' + c4_rot1 + ',' + c5_rot1 + ',' + c6_rot1 + a22_text[idx1_end:]
    
    c2_move2 = '{id:"a-22-n-9",actionTypeId:"TRANSFORM_MOVE",config:{delay:0,easing:"outCubic",duration:1000,target:{selector:".strategy-circle.c2",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","b99ac27b-7735-590c-82e1-4a0761afb68a"]},xValue:-23,yValue:-5.5,xUnit:"vw",yUnit:"vw",zUnit:"PX"}}'
    
    c4_move2 = c2_move2.replace('.strategy-circle.c2', '.strategy-circle.c4').replace('"a-22-n-9"', '"a-22-c4-move2"').replace('"b99ac27b-7735-590c-82e1-4a0761afb68a"', '"c4-uid"').replace('xValue:-23,yValue:-5.5', 'xValue:-23,yValue:28')
    c5_move2 = c2_move2.replace('.strategy-circle.c2', '.strategy-circle.c5').replace('"a-22-n-9"', '"a-22-c5-move2"').replace('"b99ac27b-7735-590c-82e1-4a0761afb68a"', '"c5-uid"').replace('xValue:-23,yValue:-5.5', 'xValue:0,yValue:28')
    c6_move2 = c2_move2.replace('.strategy-circle.c2', '.strategy-circle.c6').replace('"a-22-n-9"', '"a-22-c6-move2"').replace('"b99ac27b-7735-590c-82e1-4a0761afb68a"', '"c6-uid"').replace('xValue:-23,yValue:-5.5', 'xValue:23,yValue:28')
    
    c2_rot2 = '{id:"a-22-n-10",actionTypeId:"TRANSFORM_ROTATE",config:{delay:0,easing:"outCubic",duration:1000,target:{selector:".strategy-circle.c2",selectorGuids:["5c6363d6-66a1-a9f0-b587-38eb05740deb","b99ac27b-7735-590c-82e1-4a0761afb68a"]},zValue:-90,xUnit:"DEG",yUnit:"DEG",zUnit:"deg"}}'
    
    # FORCED ZERO ROTATION FOR c4, c5, c6
    c4_rot2 = c2_rot2.replace('.strategy-circle.c2', '.strategy-circle.c4').replace('"a-22-n-10"', '"a-22-c4-rot2"').replace('"b99ac27b-7735-590c-82e1-4a0761afb68a"', '"c4-uid"').replace('zValue:-90', 'zValue:0')
    c5_rot2 = c2_rot2.replace('.strategy-circle.c2', '.strategy-circle.c5').replace('"a-22-n-10"', '"a-22-c5-rot2"').replace('"b99ac27b-7735-590c-82e1-4a0761afb68a"', '"c5-uid"').replace('zValue:-90', 'zValue:0')
    c6_rot2 = c2_rot2.replace('.strategy-circle.c2', '.strategy-circle.c6').replace('"a-22-n-10"', '"a-22-c6-rot2"').replace('"b99ac27b-7735-590c-82e1-4a0761afb68a"', '"c6-uid"').replace('zValue:-90', 'zValue:0')
    
    a22_new = a22_new.replace('heightValue:55', 'heightValue:85')
    
    part2_marker = '{id:"a-22-n-11"'
    idx2 = a22_new.find(part2_marker)
    idx2_end = a22_new.find('}}', idx2) + 2
    
    injected_moves = c4_move2 + ',' + c5_move2 + ',' + c6_move2 + ',' + c4_rot2 + ',' + c5_rot2 + ',' + c6_rot2
    a22_new = a22_new[:idx2_end] + ',' + injected_moves + a22_new[idx2_end:]
    
    return a22_new

js_path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\cdn.prod.website-files.com\68f8983186a14adafbf05ee2\js\webflow.schunk.a9ed517300d74e6d.js'
js_backup_path = js_path + '.a9_backup'

# ALWAYS restore from backup first so we don't pile up garbage JSON edits
with open(js_backup_path, encoding='utf-8', errors='ignore') as f:
    js_orig = f.read()

idx_a2 = js_orig.find('"a-2":{id:"a-2"')
idx_a2_end = js_orig.find('createdOn:', idx_a2)
idx_a2_end = js_orig.find('}', idx_a2_end) + 1
orig_a2 = js_orig[idx_a2:idx_a2_end]

idx_a22 = js_orig.find('"a-22":{id:"a-22"')
idx_a22_end = js_orig.find('createdOn:', idx_a22)
idx_a22_end = js_orig.find('}', idx_a22_end) + 1
orig_a22 = js_orig[idx_a22:idx_a22_end]

new_a2 = process_a2(orig_a2)
new_a22 = process_a22(orig_a22)

js_new = js_orig.replace(orig_a2, new_a2)
js_new = js_new.replace(orig_a22, new_a22)

with open(js_path, 'w', encoding='utf-8') as f:
    f.write(js_new)

print("V2 Patch applied completely cleanly from backup!")
