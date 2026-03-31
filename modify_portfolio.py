import os
import re

file_path = r"c:\Users\RVKB\Downloads\saveweb2zip-com-www-admdesign-com-sg\www.admdesign.com.sg\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# Header & Nav Replacements
replacements = {
    "About Us": "About Me",
    "Services": "Experience",
    # "Projects" -> "Projects" (keep)
    "Clients": "Education",
    "What’s On": "Certifications",
    "Contact Us": "Contact Me",
    "enquiry@admdesign.com": "rsvkb2005@gmail.com",
    "8:00 AM to 4:00 PM": "Available for Tech Roles",
    "Monday through Friday": "Full-Time / Internships",
    ">Singapore<": ">Chennai<",
    ">Thailand<": ">Tamil Nadu<",
    ">Vietnam<": ">India<",
    ">China<": ">Global<",
    
    # Hero Replacements
    "Transform A Space for<br>Work, Into A Space for Life": "Hi, I am<br>Venkata Krishna<br>Balaji R",
    "Transform<br>A Space for Work into<br>A Space for Life": "Hi, I am<br>Venkata Krishna<br>Balaji R",
    "Transform a Space<br>for Work into a Space for Life": "Hi, I am<br>Venkata Krishna<br>Balaji R",
    "ADM Design and Build is a reliable interior designer &amp; builder in Singapore that provides integrated services for industrial / office &amp; retail spaces.": "I am a motivated and detail-oriented developer with a strong foundation in C, Java, Python, and MySQL, passionate about problem-solving and web technologies.",
    "ADM Design and Build is a reliable interior designer & builder in Singapore that<br>provides integrated services for industrial / office & retail spaces.": "I am a motivated and detail-oriented developer with a strong foundation in C, Java, Python, and MySQL, passionate about problem-solving and web technologies.",
    
    # About Me (Stats)
    "about us": "about me",
    "Who We Are": "Summary",
    ">20+<": ">8.3<",
    "Years of<br>Experience": "CGPA<br>(Current)",
    ">08<": ">3<",
    "Global Offices<br>In Asia Pacific": "Internships<br>Completed",
    ">3<": ">1<",
    ">M<": ">st<",
    "SQM Project<br>Completed": "Position in<br>Project Expo",
    
    # About Me Context Values
    "Our Values": "Technical Skills",
    "values-card-title-v2\">Experience<": "values-card-title-v2\">Languages<",
    "More than 20 years of <br>experiences in interior fit-out field": "Proficient in<br>English, Tamil, and Hindi",
    
    "values-card-title-v2\">Expansion<": "values-card-title-v2\">Core Tech<",
    "8 regional offices<br>around Asia Pacific": "C, Java, Python,<br>MySQL, HTML, CSS",
    
    "values-card-title-v2\">Reliable<": "values-card-title-v2\">Web & App<",
    "Accountability and creditability": "React, Flutter, JavaScript",
    
    "values-card-title-v2\">Performance<": "values-card-title-v2\">Blockchain<",
    "Solid track record": "Web3, Solidity, Smart Contracts",
    
    # Our Team
    "Our Team": "Interests",
    "INTERIOR DESIGNER": "Reading Books",
    "PROJECT MANAGEMENT": "Playing Keyboard",
    "CONSTRUCTION TEAM": "Problem-Solving",
    "CAD TEAM": "Puzzles",
    "SITE SUPERVISOR &amp; SAFETY TEAM": "Fiction",
    "MECHANICAL &amp; ELECTRICAL": "Non-fiction",
    "QUANTITY SURVEYOR": "Technical Books",
    "SITE SUPERVISOR & SAFETY TEAM": "Fiction",
    "MECHANICAL & ELECTRICAL": "Non-fiction",
    
    # Founders
    "Founders": "Contact",
    "David Zhang": "Venkata Krishna",
    "Molly Liu": "Balaji R",
    "Jason Pang": "RSVKB",
    "Founder": "Developer",
    
    # What We Do
    "what we do": "experience",
    "Designing Life into<br>Every Space": "My Internship<br>Journey",
    "Designing Life into Every Space": "My Internship Journey",
    "We take pride in delivering personalized, professional.": "I gained hands-on experience in website development, project execution, and CRM.",
    
    "PLANNING": "SprintXplore",
    "Pre-release Planning and Site Survey": "Protocol Concept & Implementation",
    "Workplace Study Strategic Facilities Planning": "Wallet Analysis & Scoring Engine",
    
    "DESIGNING": "dot cowork",
    "Design Consultation and Development": "CRM, Client Data & Workflow",
    "Design & Build / Minor Additional & Alteration Works": "Excel Inventory & Digital Marketing",
    "Design &amp; Build / Minor Additional &amp; Alteration Works": "Excel Inventory & Digital Marketing",
    
    "CONSTRUCTION": "Zero Sollutions",
    "Construction & Project Management": "Built frontend (HTML, CSS, JS)",
    "Construction &amp; Project Management": "Built frontend (HTML, CSS, JS)",
    "Reinstatement Specialist": "Completed successful web project",
    
    "MANAGEMENT": "Future Goals",
    "Move & Migration Management": "Applying tech expertise",
    "Move &amp; Migration Management": "Applying tech expertise",
    "After Sales / Facility Maintenance Services": "Expanding knowledge in Data & AI",
    
    # Strategy / Bold Design
    "Bold Design.<br>Clear Strategy.<br>Dependable Results.": "Education.<br>Hackathons.<br>Certifications.",
    "Bold Design. Clear Strategy.<br>Dependable Results.": "Education. Hackathons.<br>Certifications.",
    "WHY ADM?": "MY PROFILE",
    "ADM is founded upon the idea of providing first-rate quality design & construction work tailored to each client’s specific needs.": "I am a second-year B.Tech CSBS student continuously upskilling.",
    "ADM is founded upon the idea of providing first-rate quality design &amp; construction work tailored to each client’s specific needs.  We are an integrated total solutions provider for industrial / office &amp; retail fit-out projects.": "I am currently pursuing my B.Tech in CSBS. I actively participate in hackathons (SIH Finalist) and continuously upskill through certifications like Java Full Stack with React JS and AI.",
    
    "Perfectly<br>Designed": "B.Tech<br>CSBS",
    "We are design and construction professionals that focus on delivering innovative, creative projects which meet our client’s standards.": "Sri Sairam Engineering College (2023 - 2027)<br>Currently in my second year of study with a CGPA of 8.3.",
    
    "Carefully<br>Planned": "AISSCE<br>Maths-CS",
    "We analyse the nature of your business, operations requirement and workflow of your organization.": "Sunshine SSM Senior Secondary School (2023). Achieved strong foundation.",
    
    "Smartly<br>Executed": "Certificates<br>& Awards",
    "Our efficient project execute team ensure projects are delivered in a timely manner including to perform inspection.": "Java Full Stack w/ React & AI. 1st Position Project Expo. SIH Finalist.",
    
    # Projects Area
    "Projects That Define<br>Our Craft": "Software &<br>Web Projects",
    "Projects That Define Our Craft": "Software & Web Projects",
    "Corporate HQ": "Web & App",
    "Others": "Blockchain",
    
    # Project 1
    "Bank Negara Indonesia": "HDIMS",
    "30 Raffles Place, Singapore": "Mobile Application",
    "Financial / Investments": "Healthcare",
    "17,900 sqft": "Frontend Developer",
    "BNI’s Singapore branch office was delivered through a design and build approach, creating a functional and elegant workspace within a strict timeline.": "A mobile app providing better data updates and visualization for healthcare providers across administrative divisions.",
    
    # Project 2
    "Singapore Symphony Group": "WebChain",
    ">Singapore<": ">Web Platform<", # Will this clash? Handled differently if so.
    "Entertainment": "Healthcare / Blockchain",
    "8,900 sqft": "Blockchain Developer",
    "The Singapore Symphony Group’s office was transformed over eight months through a design and build project, delivering a contemporary and functional workspace within budget and schedule.": "A decentralized blockchain platform using FHIR standards that securely encrypts and shares patient records across hospitals."
}

for old, new in replacements.items():
    html = html.replace(old, new)

html = html.replace(">Singapore<", ">Web Platform<")

# Replace HDIMS long desc
hdims_old = '''<p>adm Design & Build enhanced BNI Singapore’s new office at 30 Raffles Place with a nature-inspired design concept incorporating luxurious elements, diverse workspaces, and employee wellness features.</p><p>PT Bank Negara Indonesia (BNI) Singapore is the first BNI branch opened overseas and the only Indonesian bank to hold Full-Bank license in Singapore since 1955.</p><p>BNI Singapore engaged the services of adm Design & Build (Singapore) for their new office at 30 Raffles Place, which is spread over two floors with a total size of 18,000 square feet.</p><p>To provide top-notch banking experiences to BNI’s customers, our design team meticulously planned the design concept, enhancing the ambience through incorporating natural elements such as stone and wood finishes, that synergize BNI’s strong identity and touches of Indonesia flavours throughout the space.</p><p>Inspired by Indonesia’s beautiful landscape of natural terrain, the feature wall design of the reception counters coupled with the natural floor marble, the reception area offers a fusion of luxurious and immersive hospitality experience to BNI’s clientele.</p><p>Our design team has designed the back of the house to accommodate the diverse needs of various departments – featuring a mix of private offices, open-concept workspaces that facilitate open communication and collaboration among the employees and various-sized meeting rooms tailored to different group needs, incorporating acoustic features to ensure content privacy.</p><p>Employee’s wellness is always on BNI’s priority list. The staff café on Level 26 exudes a warm & tranquil ambience, providing a social space for employees that encourages interaction, mingling, and find a respite during breaks. The office also features a prayer room designed to provide individuals with a space for reflection, prayer, and finding inner peace.</p><p>BNI’s new office in Singapore has not only refreshed their workspace but also established a new benchmark in design that not only enhances modern work dynamics, but at the same time, prioritizes employees’ wellbeing.</p>'''
hdims_new = '''<p>Health Data Information Management System (HDIMS) is a mobile app which provides better data updates, with separate interfaces for hospitals and departments, improving data management and visualization for healthcare providers on different schemes at various levels of administrative divisions (district, sub-district, state/union-territory).</p><p><a href="https://youtu.be/SP7m-flGhzo?si=qj8kPvbQKmy40hOL" target="_blank" style="color: #FF8400; text-decoration: underline;">Watch our Full Solution Video here</a></p>'''
html = html.replace(hdims_old, hdims_new)

# Replace WebChain long desc
webchain_old = '''<p>Singapore Symphony Group (SSG), Singapore’s flagship classical music company, moved into their expansive office space spanning 8,900 square feet, and conveniently located at Esplanade Mall on Level 3.</p><p>Celebrating the identity of Singapore Symphony Orchestra (SSO) with its state-of-the-art personality and a masterpiece of melody, the new space was inspired by the motion of movement of a melody. Designed to create a dramatic departure from the orchestra’s elegant and sophisticated environment, the waves of sounds of orchestra flow through the space with the soft and curvilinear design elements and a balance of functionality and creativity.</p><p>Inspired by the enchanting world of the symphony, where musical notes are transformed into an intricate tapestry of shapes and colours, translating the tempo, rhythm, and melody of music into a captivating office interior design, creating an environment that harmoniously blends creativity and functionality.</p><p>When entering the space, visitors are welcomed and greeted by the serene & inviting ambience with the Concierge counter and a bar-styled seating area. The area can be dualled for a casual spot or a hot desk.</p><p>The office is designed in an open concept with multiple seating options and acoustic panels rhythmically positioned at the ceiling in vibrant red, serenity blue, and neutral grey colours. Meeting rooms are equipped with acoustic panels and writing panels with frosted stickers on the double-glazing glass.</p><p>The large pantry and breakout space allow employees, admin crew, programmers and musicians to connect, interact or even, take a respite from work. Modular furniture in place for town halls, networking events, collaboration spaces, or discussion spots, where curvy and smooth lines are the main melodies in this space, offering bold and vibrant vibes to the space.</p>'''
webchain_new = '''<p>WebChain is a decentralized blockchain platform built on the Ethereum blockchain and incorporating FHIR standards that securely encrypts and shares patient records across hospitals and clinics.</p><p>It leverages smart contracts for role-based access control, patient consent management, and maintains immutable audit trails, ensuring real-time, interoperable healthcare data management.</p>'''
html = html.replace(webchain_old, webchain_new)

# Additional cleanup / replacements where necessary
html = html.replace("Interior designer & builder in Singapore", "Software Developer Portfolio")
html = re.sub(r'adm Design and Build: Office Interior Design \| Office Renovation', 'Venkata Krishna Balaji R - Portfolio', html)


with open(file_path, "w", encoding="utf-8") as f:
    f.write(html)

print("HTML Replaced successfully.")
