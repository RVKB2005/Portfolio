import os

path = r'c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html'

with open(path, encoding='utf-8') as f:
    content = f.read()

# Webflow CSS for .strategy-circle c1/c2/c3 sets them up to be hidden and stacked.
# The class `.strategy-circle` applies generally, but sometimes Webflow IX2 
# relies on specific inline styles or specific generated class names for initial states.
# Let's forcefully apply an initial CSS block to guarantee they start out correctly.
# The new circles c4, c5 and c6 should have the same initial visual state.

# Also, our injected IX2 expands the container to 85vw. Let's make sure there isn't CSS overriding it.
style_block = '''
<style>
/* Initial state for c4, c5, c6 so Webflow IX2 animates them cleanly */
.strategy-circle.c4, .strategy-circle.c5, .strategy-circle.c6 {
    opacity: 0;
    width: 22vw;
    height: 22vw;
    /* Mirror the default Webflow positioning of c1, c2, c3 */
    position: absolute;
    top: 0;
    bottom: 0;
    left: 0;
    right: 0;
    margin: auto;
    z-index: 2;
    transform: translate3d(0,0,0) scale3d(1,1,1) rotateX(0deg) rotateY(0deg) rotateZ(0deg) skew(0deg, 0deg);
    transform-style: preserve-3d;
}

/* Ensure text is hidden initially */
.strategy-circle.c4 .text-desc,
.strategy-circle.c5 .text-desc,
.strategy-circle.c6 .text-desc {
    opacity: 0;
}
</style>
'''

# Find the start of strategy container
marker = '<div data-w-id="b3f8fef3-e717-afb8-6c65-a644c56fcc7f" class="strategy-container">'

if style_block not in content:
    idx = content.find(marker)
    if idx >= 0:
        content = content[:idx] + style_block + content[idx:]
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Successfully injected c4/c5/c6 initial CSS styles!")
    else:
        print("Could not find strategy-container marker.")
else:
    print("Style block already injected.")
