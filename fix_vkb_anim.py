import os
import re

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# I want to find the exact lottie div:
# <div data-is-ix2-target="1" class="adm-logo-hero" data-w-id="c1c76b6d-d77c-acfd-e25e-d80a3e96e4f0" data-animation-type="lottie" ...></div>
# Let's use regex to replace it.

svg_replacement = """
<svg width="600" height="300" viewBox="0 0 600 300" class="adm-logo-hero vkb-custom-anim">
  <style>
    .vkb-text {
      font-size: 12rem;
      font-family: Arial, sans-serif;
      font-weight: 600;
      fill: none;
      stroke: #ff9100;
      stroke-width: 2.5;
      stroke-dasharray: 2000;
      stroke-dashoffset: 2000;
      animation: strokeDraw 2.5s cubic-bezier(0.25, 0.1, 0.25, 1) forwards;
    }
    @keyframes strokeDraw {
      0% {
        stroke-dashoffset: 2000;
        fill: transparent;
      }
      70% {
        stroke-dashoffset: 0;
        fill: transparent;
      }
      100% {
        stroke-dashoffset: 0;
        fill: #ff9100;
      }
    }
    .vkb-custom-anim {
        margin: auto;
        display: block;
        max-width: 80vw;
    }
  </style>
  <text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" class="vkb-text" letter-spacing="8">VKB</text>
</svg>
"""

# The lottie div regex
pattern = r'<div data-is-ix2-target="1" class="adm-logo-hero" data-w-id="c1c76b6d[^>]*></div>'
html = re.sub(pattern, svg_replacement, html)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)

print("Replaced Lottie with SVG animation.")
