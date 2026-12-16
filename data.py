"""Structured content data for the K Stone Consultant Python website (K2)."""

CONSULTATION_FORM_URL = "https://forms.gle/mTWPpPFuYKGcBFZR8"
ADMIN_EMAIL = "admin@kstoneconsultancy.com"
GMAIL_COMPOSE_URL = (
    "https://mail.google.com/mail/?view=cm&fs=1"
    f"&to={ADMIN_EMAIL}&su=Consultation%20Inquiry%20-%20K%20Stone%20Consultant"
)
LINKEDIN_URL = "https://www.linkedin.com/company/kstoneconsulting/"
CONTACT_PHONE = "7077287767"

DEPARTMENTS = [
    {
        "id": "placement-training",
        "department": "Department 1",
        "title": "Placement Training",
        "tagline": "Master aptitude, reasoning, and company-specific assessment patterns.",
        "description": "Aptitude, reasoning, company-specific tests.",
        "overview": (
            "Designed specifically for students and fresh graduates aiming to clear initial "
            "screening rounds with confidence. This track builds speed, accuracy, and pattern "
            "recognition across quantitative, logical, and verbal assessments used by leading "
            "IT and consulting recruiters."
        ),
        "duration": "8 Weeks",
        "mode": "Live Online",
        "ideal_for": "Pre-final & Final Year Students, Freshers",
        "form_url": "",
        "icon_key": "graduation",
        "accent": "emerald",
        "modules": [
            {
                "title": "Quantitative Aptitude",
                "details": "Number systems, percentages, ratios, profit & loss, time & work, speed-distance, and probability shortcuts.",
            },
            {
                "title": "Logical & Analytical Reasoning",
                "details": "Seating arrangements, puzzles, blood relations, syllogisms, data sufficiency, and visual pattern decoding.",
            },
            {
                "title": "Verbal Ability & Reading Comprehension",
                "details": "Grammar precision, error spotting, para-jumbles, vocabulary building, and timed reading comprehension.",
            },
            {
                "title": "Company-Specific Mock Tests",
                "details": "Simulated test series modeled on Cognizant, Virtusa, TCS, Infosys, and fintech assessment portals.",
            },
        ],
        "outcomes": [
            "Solve timed aptitude sections 2x faster with structured shortcuts",
            "Weekly proctored mock tests with performance analytics",
            "Personalized weak-area drills before campus placement drives",
        ],
    },
    {
        "id": "technical-training",
        "department": "Department 2",
        "title": "Technical Training",
        "tagline": "Build job-ready engineering depth across coding, databases, AI/ML, and web.",
        "description": "Python, Java, SQL, AI/ML, Data Science, Web Development.",
        "overview": (
            "Bridge the gap between classroom theory and production engineering. Our hands-on "
            "technical curriculum covers core programming languages, database querying, "
            "full-stack web development, and modern AI/ML workflows through real-world mini-projects."
        ),
        "duration": "12 Weeks",
        "mode": "Live Online",
        "ideal_for": "CS/IT & Non-IT Graduates, Aspiring Developers & Analysts",
        "form_url": "",
        "icon_key": "code",
        "accent": "blue",
        "modules": [
            {
                "title": "Python & Java Programming",
                "details": "Core syntax, object-oriented programming (OOP), collections, exception handling, and coding problem solving.",
            },
            {
                "title": "SQL & Relational Databases",
                "details": "Schema design, joins, subqueries, window functions, normalization, and query optimization.",
            },
            {
                "title": "Full-Stack Web Development",
                "details": "Responsive UI with HTML, CSS, JavaScript, React fundamentals, REST APIs, and project deployment.",
            },
            {
                "title": "Data Science & AI/ML Foundations",
                "details": "Data cleaning, exploratory analysis, supervised/unsupervised ML models, and practical capstone case studies.",
            },
        ],
        "outcomes": [
            "Portfolio-ready GitHub projects across Web, SQL, and Python/ML",
            "Clean code habits and debugging confidence for technical rounds",
            "End-to-end project explanation practice for recruiter panels",
        ],
    },
    {
        "id": "career-development",
        "department": "Department 3",
        "title": "Career Development",
        "tagline": "Craft an unforgettable professional brand, resume, and corporate presence.",
        "description": "Resume, interviews, communication, LinkedIn and personality development.",
        "overview": (
            "Strong technical skills need strong positioning. This program transforms how "
            "recruiters perceive you—from writing ATS-friendly resumes and optimizing your "
            "LinkedIn profile to communicating with executive clarity and confidence."
        ),
        "duration": "6 Weeks",
        "mode": "Live Online",
        "ideal_for": "Fresh Graduates & Early-Career Professionals",
        "form_url": "",
        "icon_key": "briefcase",
        "accent": "purple",
        "modules": [
            {
                "title": "ATS-Optimized Resume Building",
                "details": "Structuring achievements, action verbs, project impact metrics, and tailoring resumes to job descriptions.",
            },
            {
                "title": "LinkedIn & Personal Branding",
                "details": "Headline optimization, recruiter keyword positioning, portfolio showcases, and professional networking outreach.",
            },
            {
                "title": "Corporate Communication Skills",
                "details": "Articulate speaking, active listening, professional email writing, and confident presentation skills.",
            },
            {
                "title": "Personality Development & Etiquette",
                "details": "Body language, growth mindset, time management, and transitioning smoothly into corporate culture.",
            },
        ],
        "outcomes": [
            "1-on-1 reviewed, recruiter-ready resume and LinkedIn profile",
            "Clearer, more persuasive storytelling about your background",
            "Stronger confidence in workplace and networking interactions",
        ],
    },
    {
        "id": "interview-preparation",
        "department": "Department 4",
        "title": "Interview Preparation Courses",
        "tagline": "Ace HR rounds, technical panels, group discussions, and realistic mocks.",
        "description": "HR interviews, technical interviews, GD, and mock interviews.",
        "overview": (
            "Turn interview anxiety into structured confidence. You will practice realistic HR, "
            "behavioral, group discussion, and technical interview simulations with actionable "
            "feedback so you walk into every hiring round fully prepared."
        ),
        "duration": "6 Weeks",
        "mode": "Live Online",
        "ideal_for": "Shortlisted Candidates & Active Job Seekers",
        "form_url": "",
        "icon_key": "comments",
        "accent": "amber",
        "modules": [
            {
                "title": "Technical Interview Deep-Dives",
                "details": "Live problem-solving communication, core CS/domain Q&A, and defending architecture & project choices.",
            },
            {
                "title": "HR & Behavioral Mastery",
                "details": "STAR framework storytelling, handling tricky situational questions, career gap explanations, and culture fit.",
            },
            {
                "title": "Group Discussion (GD) Clinics",
                "details": "Topic structuring, initiating or summarizing discussions respectfully, and standing out in group rounds.",
            },
            {
                "title": "Full-Length Mock Interviews",
                "details": "Scored interview simulations mirroring enterprise hiring rubrics with line-by-line improvement feedback.",
            },
        ],
        "outcomes": [
            "Eliminate hesitation with multiple realistic mock interview rounds",
            "Structured answers ready for common and unexpected HR questions",
            "Actionable scorecard highlighting strengths and quick wins",
        ],
    },
]

TESTIMONIALS = [
    # Cognizant
    {
        "name": "Silpa Dikhit",
        "role": "Placed at Cognizant",
        "company": "Cognizant",
        "text": "Honestly, this is a moment I'll always remember. Getting an opportunity at Cognizant feels rewarding after all the effort and preparation. I'm excited to begin this new chapter, learn from experienced colleagues, and discover what I can achieve in the years ahead.",
    },
    {
        "name": "Gayatri Rani Tripathy",
        "role": "Placed at Cognizant",
        "company": "Cognizant",
        "text": "It feels great to finally take this step towards my career. The preparation journey taught me to stay consistent, ask questions, and believe in my abilities. I'm happy about this opportunity at Cognizant and looking forward to learning on the job.",
    },
    {
        "name": "Subhadra Swain",
        "role": "Placed at Cognizant",
        "company": "Cognizant",
        "text": "Securing an opportunity at Cognizant marks an important milestone in my professional journey. The recruitment process encouraged me to strengthen my technical understanding and communication skills. I look forward to applying what I have learned and continuing to grow.",
    },
    {
        "name": "Ankita Pradhan",
        "role": "Placed at Cognizant",
        "company": "Cognizant",
        "text": "A goal I've been working towards has become a new beginning. I'm excited to start my professional journey with Cognizant, meet new people, and take on challenges that help me learn. Feeling grateful for this opportunity and ready for what comes next.",
    },
    {
        "name": "Ria Dash",
        "role": "Placed at Cognizant",
        "company": "Cognizant",
        "text": "The recruitment process gave me a useful chance to reflect on my strengths and areas for improvement. Preparing for technical questions and communicating my ideas helped build my confidence. I'm pleased to have this opportunity with Cognizant and eager to keep learning.",
    },
    {
        "name": "Biswajit Sahoo",
        "role": "Placed at Cognizant",
        "company": "Cognizant",
        "text": "What a feeling to reach this milestone! The preparation, practice, and small improvements along the way made the journey meaningful. I'm excited to begin at Cognizant, learn new things, and gradually build the skills needed for my career.",
    },
    {
        "name": "Abhisekh Badajena",
        "role": "Placed at Cognizant",
        "company": "Cognizant",
        "text": "Starting my career at Cognizant is an opportunity I want to make the most of. I'm looking forward to developing my technical abilities, collaborating with others, and understanding how classroom learning translates into real projects and professional responsibilities.",
    },
    # Virtusa
    {
        "name": "Niharika Gouda",
        "role": "Placed at Virtusa",
        "company": "Virtusa",
        "text": "There were moments when the journey felt challenging, but each step gave me something to learn. Receiving an opportunity at Virtusa makes this milestone especially meaningful. I'm grateful for the experience and excited to see how I grow from here.",
    },
    {
        "name": "Seema Patel",
        "role": "Placed at Virtusa",
        "company": "Virtusa",
        "text": "I'm genuinely happy about this achievement. Preparing for recruitment helped me understand my strengths and identify areas where I could improve. This opportunity at Virtusa feels like a positive start, and I'm looking forward to learning through new experiences.",
    },
    {
        "name": "Jayashree Jee",
        "role": "Placed at Virtusa",
        "company": "Virtusa",
        "text": "Finally, a new chapter begins! I'm excited about the opportunity to start my professional journey with Virtusa. I hope to explore new technologies, work with talented people, and keep learning something useful every day. It feels great to reach this milestone.",
    },
    {
        "name": "Amlan Mohanty",
        "role": "Placed at Virtusa",
        "company": "Virtusa",
        "text": "This opportunity with Virtusa is an important step towards my career goals. The selection process gave me useful exposure to technical assessments and problem-solving. I'm looking forward to building practical skills, learning from colleagues, and taking on professional responsibilities.",
    },
    {
        "name": "Bhagyalaxmi Patra",
        "role": "Placed at Virtusa",
        "company": "Virtusa",
        "text": "Some achievements are difficult to put into words. Getting an opportunity at Virtusa is one of those special moments for me. I'm feeling proud, thankful for the support I've received, and excited to begin this next chapter of my journey.",
    },
    {
        "name": "Avinash Burma",
        "role": "Placed at Virtusa",
        "company": "Virtusa",
        "text": "The best part of this journey was everything I learned along the way. Preparing and going through the recruitment process helped me become more confident and focused. I'm happy to begin at Virtusa and see what new experiences the role brings.",
    },
    {
        "name": "Deepak Sahoo",
        "role": "Placed at Virtusa",
        "company": "Virtusa",
        "text": "A new opportunity also brings new responsibilities and goals. I'm excited to join Virtusa, challenge myself, and keep developing the skills needed for a meaningful career. I hope to contribute with curiosity, commitment, and a willingness to learn.",
    },
    # Revolut
    {
        "name": "Nisha Mahadeo Sonewane",
        "role": "Placed at Revolut",
        "company": "Revolut",
        "text": "This achievement means a lot to me. The effort, learning, and patience that brought me here have made the moment even more special. I'm excited about the opportunity with Revolut and look forward to beginning this next stage of my professional journey.",
    },
    {
        "name": "Vivkananda Patnayak",
        "role": "Placed at Revolut",
        "company": "Revolut",
        "text": "Happy to share this milestone in my career! The opportunity with Revolut has encouraged me to aim higher and keep improving. I'm looking forward to meeting new people, learning from fresh experiences, and making the most of this next chapter.",
    },
    {
        "name": "Sahil Mahapatra",
        "role": "Placed at Revolut",
        "company": "Revolut",
        "text": "New company, new people, and new challenges! I'm genuinely excited about the possibility of starting this journey with Revolut. Reaching this milestone feels rewarding, and I'm looking forward to learning, contributing, and growing through the experiences ahead.",
    },
    {
        "name": "Bighnaraj Dalabehera",
        "role": "Placed at Revolut",
        "company": "Revolut",
        "text": "Looking back, this journey has been about more than reaching a selection milestone. It has reminded me to keep learning, build confidence, and treat setbacks as chances to improve. I'm grateful for this opportunity with Revolut and excited for what lies ahead.",
    },
    {
        "name": "Rajesh Patra",
        "role": "Placed at Revolut",
        "company": "Revolut",
        "text": "I'm pleased to take this step towards my professional career with Revolut. I see this opportunity as a foundation for developing my skills, gaining practical industry exposure, and learning how to contribute effectively in a collaborative work environment.",
    },
    {
        "name": "Ashis Deshmukh",
        "role": "Placed at Revolut",
        "company": "Revolut",
        "text": "And here comes a new beginning! I'm excited about this opportunity with Revolut and all the experiences that may come with it. Ready to learn, explore unfamiliar challenges, and make steady progress as I take my first steps into professional life.",
    },
]

FAQS = [
    {
        "question": "Who should join K Stone Consultant programs?",
        "answer": (
            "Our tracks are built for two groups: pre-final and final-year students or fresh "
            "graduates preparing for campus and off-campus drives, and early-career professionals "
            "looking to sharpen technical depth, communication, and interview performance."
        ),
    },
    {
        "question": "How do I register for a specific department?",
        "answer": (
            "Click any card under Courses Offered to open that department’s dedicated page, "
            "review its modules and outcomes, and click Register Now. You can also book a "
            "general 1-on-1 consultation if you are unsure which track fits best."
        ),
    },
    {
        "question": "How are the training sessions conducted?",
        "answer": (
            "All sessions across every department are conducted live online, featuring "
            "interactive cohorts, real-time doubt clearing, and flexible schedules for "
            "college students and working candidates."
        ),
    },
    {
        "question": "Do you include mock interviews and resume reviews?",
        "answer": (
            "Yes. Both Career Development (Department 3) and Interview Preparation Courses "
            "(Department 4) include 1-on-1 ATS resume reviews, LinkedIn feedback, group "
            "discussion clinics, and scored mock interviews."
        ),
    },
    {
        "question": "What happens after I submit the consultation form?",
        "answer": (
            "Our team reviews your academic background and target roles, then reaches out "
            "to schedule a short diagnostic discussion and recommend the right batch and "
            "department track."
        ),
    },
]

AUDIENCE_TRACKS = [
    {
        "title": "For Students & Fresh Graduates",
        "icon_key": "graduation",
        "accent": "emerald",
        "points": [
            "Company-pattern aptitude & reasoning drills",
            "Core coding foundations (Python, Java, SQL & Web)",
            "First-job resume crafting & GD confidence",
        ],
    },
    {
        "title": "For Working Professionals",
        "icon_key": "briefcase",
        "accent": "blue",
        "points": [
            "Targeted technical upskilling (AI/ML, Data Science, Full-Stack)",
            "Executive communication & LinkedIn positioning",
            "Panel mock interviews & role-transition strategy",
        ],
    },
]

LEGAL_DOCUMENTS = {
    "privacy": {
        "title": "Privacy Policy",
        "subtitle": "How K Stone Consultant collects, uses, and protects your information",
        "last_updated": "December 2026",
        "sections": [
            {
                "heading": "1. Information We Collect",
                "body": "When you book a consultation through our consultation form or contact us directly, we may collect personal details you voluntarily provide—such as your full name, email address, phone number, educational background, career experience, and training interests.",
            },
            {
                "heading": "2. How We Use Your Information",
                "body": "We use your details solely to schedule career consultations, recommend relevant tracks across Placement Training, Technical Training, Career Development, and Interview Preparation Courses, and respond to your inquiries.",
            },
            {
                "heading": "3. Candidate Success Stories",
                "body": "Placement stories and testimonials displayed on our website highlight real candidate milestones. If you are a featured candidate and wish to update or remove your testimonial, please reach out and we will honor your request promptly.",
            },
            {
                "heading": "4. Data Protection & Third-Party Links",
                "body": "We do not sell, rent, or trade your personal information. Consultation bookings are submitted via Google Forms, which is also subject to Google’s privacy practices. We restrict access to your contact details strictly to authorized team members.",
            },
            {
                "heading": "5. Your Rights & Contact",
                "body": "You may request access to, correction of, or deletion of your personal information at any time by emailing us at admin@kstoneconsultancy.com.",
            },
        ],
    },
    "terms": {
        "title": "Terms of Service",
        "subtitle": "Guidelines for using K Stone Consultant services and website",
        "last_updated": "December 2026",
        "sections": [
            {
                "heading": "1. Acceptance of Terms",
                "body": "By accessing the K Stone Consultant website, booking a consultation, or participating in any of our coaching programs, you agree to comply with these Terms of Service.",
            },
            {
                "heading": "2. Coaching & Training Programs",
                "body": "K Stone Consultant offers structured training and career mentorship across Placement Training, Technical Training, Career Development, and Interview Preparation Courses. Curriculum topics, schedules, and session formats may be updated from time to time to match industry standards.",
            },
            {
                "heading": "3. Career Outcomes",
                "body": "Our coaching, technical workshops, and mock interviews are designed to improve your readiness and confidence for corporate recruitment. Final hiring decisions rest solely with prospective employers, and specific job offers or salary packages are not guaranteed.",
            },
            {
                "heading": "4. Intellectual Property",
                "body": "All website content, training materials, study guides, and branding belong to K Stone Consultant. Enrolled candidates may use provided materials for personal learning only and may not copy, resell, or redistribute them without prior written permission.",
            },
            {
                "heading": "5. User Conduct",
                "body": "You agree to provide accurate details when booking consultations and to maintain professional, respectful conduct during one-on-one coaching, group discussions, and mock interview sessions.",
            },
            {
                "heading": "6. Contact Information",
                "body": "If you have questions about these Terms of Service, please contact us at admin@kstoneconsultancy.com.",
            },
        ],
    },
}
