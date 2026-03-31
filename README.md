# Portfolio Website - Venkata Krishna Balaji R

A modern, interactive portfolio website built with Webflow and enhanced with custom JavaScript animations.

## 🚀 Quick Start

Simply open `index.html` in your browser, or run a local server:

```bash
# Python 3
python -m http.server 8000

# Then open: http://localhost:8000
```

All assets are locally referenced using `assets/` paths.

## 📁 Project Structure

```
.
├── index.html                # Main portfolio page (at root)
│
└── assets/                   # All website assets (396 files)
    ├── cdn.jsdelivr.net/     # Third-party libraries
    │   └── npm/
    │       ├── @finsweet/    # Finsweet Attributes
    │       │   ├── attributes@2/        # Core attributes
    │       │   └── attributes-modal@1/  # Modal system
    │       └── swiper@11/    # Swiper.js carousel
    │           ├── swiper-bundle.min.css
    │           └── swiper-bundle.min.js
    │
    ├── cdn.prod.website-files.com/  # Webflow assets
    │   └── 68f8983186a14adafbf05ee2/
    │       ├── css/          # Webflow CSS (1 file)
    │       ├── js/           # Webflow JavaScript (5 chunks)
    │       └── [images]      # 300+ portfolio images
    │
    ├── d3e54v103j8qbb.cloudfront.net/  # CloudFront CDN
    │   ├── js/               # jQuery 3.5.1
    │   └── static/           # Static assets
    │
    └── [project-images]      # Standalone images
        ├── CBlock.png
        ├── DefiScore.png
        ├── HDIMS.png
        └── MedChain.png
```

## 🔧 Critical Dependencies

### CSS Files (2)
1. **Webflow Shared CSS** - `adm-61e2ed-27e5aea1ff2995edfc700082ecf6.webflow.shared.1a1d3b177.css`
   - Core Webflow styles
   - Layout and responsive design
   - Component styles

2. **Swiper CSS** - `swiper-bundle.min.css`
   - Carousel/slider styles
   - Touch interaction styles

### JavaScript Files (9)

#### Core Libraries
1. **jQuery 3.5.1** - `jquery-3.5.1.min.dc5e7f18c8_site=68f8983186a14adafbf05ee2.js`
   - DOM manipulation
   - Event handling
   - AJAX functionality

2. **Swiper.js** - `swiper-bundle.min.js`
   - Touch-enabled carousels
   - Project galleries
   - Testimonial sliders

3. **Finsweet Attributes** - `@finsweet/attributes@2/attributes.js`
   - Enhanced Webflow functionality
   - List filtering
   - Dynamic content

4. **Finsweet Modal** - `@finsweet/attributes-modal@1/modal.js`
   - Modal system
   - Project detail popups

#### Webflow JavaScript Chunks (5)
These are code-split chunks from Webflow that handle different aspects:

1. **webflow.schunk.36b8fb49256177c8.js**
   - Core Webflow interactions
   - Animation engine

2. **webflow.schunk.8208d3e53b97e3c7.js**
   - Navigation functionality
   - Menu interactions

3. **webflow.schunk.a9ed517300d74e6d.js**
   - Form handling
   - User interactions

4. **webflow.schunk.121b0d7ff03e0f4a.js**
   - Additional interactions
   - Component behaviors

5. **webflow.020e8abe.09e6e94272a2baff.js**
   - Main Webflow runtime
   - Orchestrates all chunks

### External CDN Resources (Kept as External URLs)
These remain as external URLs and are loaded from the internet:
- **DevIcons** - `cdn.jsdelivr.net/gh/devicons/devicon/icons/...`
  - Technology stack logos (Python, JavaScript, React, etc.)
  - Used in the tech stack marquee section

## ✨ Features

### Animations & Interactions
- ✨ Animated SVG logo with custom paths
- 🎨 3D parallax depth effects on scroll
- 🔄 Smooth scroll animations with GSAP-like effects
- 🎯 Hover effects on interactive elements
- 📱 Touch-enabled swipe gestures

### Sections
- 🏠 Hero section with animated logo
- 👤 About section with 3D room visualization
- 💼 Project showcase with modal galleries
- 🎓 Achievements and certifications
- 🛠️ Tech stack marquee
- 💬 Testimonials carousel
- 📧 Contact section

### Technical Features
- 📱 Fully responsive (mobile, tablet, desktop)
- ⚡ Optimized asset loading
- 🎭 Custom modal system
- 🖼️ Image lazy loading
- 🔄 Infinite scroll marquees
- 📊 Dynamic content filtering

## 🌐 Browser Support

- ✅ Chrome (latest)
- ✅ Firefox (latest)
- ✅ Safari (latest)
- ✅ Edge (latest)
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

## 📦 Asset Breakdown

- **Total Files**: 396
- **CSS Files**: 2
- **JavaScript Files**: 9
- **Images**: 368 (PNG, JPG, WEBP, SVG)
- **Fonts**: 14 (TTF format)

## 🔄 How It Works

### Loading Sequence
1. HTML loads with inline critical CSS
2. External CSS files load (Webflow + Swiper)
3. jQuery loads first (required by Webflow)
4. Webflow chunks load in sequence
5. Swiper and Finsweet load asynchronously
6. Custom inline scripts execute on DOMContentLoaded
7. External DevIcon images load on demand

### Path Structure
- All local assets use relative paths: `../assets/`
- External resources use absolute URLs: `https://cdn.jsdelivr.net/gh/...`
- This allows the site to work offline while still loading external icons online

## 🚀 Deployment

### Option 1: Static Hosting
Upload the entire project to any static host:
- Netlify: Drag and drop the entire folder
- Vercel: Connect to Git repository
- GitHub Pages: Push to repository
- AWS S3 + CloudFront: Upload all files

### Option 2: Traditional Web Server
Upload to your web server:
```
public_html/
├── index.html
└── assets/
```

### Important Notes
- ✅ Maintain the exact folder structure
- ✅ Keep relative paths intact
- ✅ Ensure `.htaccess` or server config allows access to assets
- ✅ Enable GZIP compression for faster loading
- ✅ Set proper cache headers for static assets

## 🛠️ Technologies Used

- **HTML5** - Semantic markup
- **CSS3** - Modern styling with flexbox/grid
- **JavaScript (ES6+)** - Interactive features
- **Webflow** - Design and CMS platform
- **jQuery 3.5.1** - DOM manipulation
- **Swiper.js 11** - Touch carousels
- **Finsweet Attributes** - Extended Webflow capabilities
- **DevIcons** - Technology logos

## 📝 Customization

### Updating Content
Edit `frontend-ui/www.admdesign.com.sg/index.html`:
- Text content is directly in HTML
- Images can be replaced in `assets/`
- Colors and styles in inline `<style>` tags

### Adding Projects
1. Add project images to `assets/cdn.prod.website-files.com/68f8983186a14adafbf05ee2/`
2. Update HTML with new project cards
3. Add modal content for project details

### Changing Colors
Main color scheme uses:
- Primary: `#ff7900` (Orange)
- Background: `#080808` (Dark)
- Text: `#ffffff` (White)

## 🐛 Troubleshooting

### Images Not Loading
- Check that `assets/` folder is in the correct location
- Verify relative paths are correct
- Check browser console for 404 errors

### JavaScript Not Working
- Ensure jQuery loads before Webflow scripts
- Check browser console for errors
- Verify all 9 JS files are present

### Styles Not Applied
- Confirm both CSS files are loading
- Check for CSS path errors in browser console
- Verify no conflicting styles

## 📄 License

© 2026 Venkata Krishna Balaji R. All Rights Reserved.

## 🔗 Links

- Portfolio: [www.admdesign.com.sg](https://www.admdesign.com.sg)
- GitHub: [RVKB2005](https://github.com/RVKB2005)

---

**Note**: This project has been reorganized for better structure while maintaining 100% functionality. All CDN assets are preserved locally, and external resources (like DevIcons) remain as external URLs for optimal performance.
