import os
import re

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

svg_replacement = """
<svg width="600" height="300" viewBox="0 0 600 300" class="adm-logo-hero vkb-custom-anim">
  <style>
    .vkb-text {
      font-size: 9rem;
      font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
      font-weight: 200;
      fill: none;
      stroke: #ff9100;
      stroke-width: 2.5;
      stroke-dasharray: 1000;
      stroke-dashoffset: 1000;
      /* Extended duration to 3.5s so the sketch is very visible and slower */
      animation: strokeDraw 3.5s ease-out forwards;
    }
    @keyframes strokeDraw {
      0% {
        stroke-dashoffset: 1000;
        fill: transparent;
      }
      65% {
        stroke-dashoffset: 0;
        fill: transparent;
      }
      100% {
        stroke-dashoffset: 0;
        /* Start fading in the fill slightly before the end */
        fill: #ff9100;
      }
    }
    .vkb-custom-anim {
        margin: auto;
        display: block;
        max-width: 80vw;
    }
  </style>
  <text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" class="vkb-text" letter-spacing="12">VKB</text>
</svg>
"""

# Match the previously injected SVG
pattern = r'<svg width="600" height="300" viewBox="0 0 600 300" class="adm-logo-hero vkb-custom-anim">.*?</svg>'
html = re.sub(pattern, svg_replacement.strip(), html, flags=re.DOTALL)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)

print("Updated SVG animation to sketch slower and be more visible.")
