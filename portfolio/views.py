from django.http import Http404
from django.shortcuts import render
from django.urls import reverse


PROJECTS = [
    {
        "name": "Full-Stack Learning Management System",
        "kind": "Next.js · React · Django",
        "description": "Built a learning dashboard for UC Irvine’s ICS 31, 32, and 33 courses with lesson navigation, quizzes, and study activity tracking.",
        "image": "portfolio/img/projects/lms.jpg",
        "image_alt": "ICS Learning Hub overview with ICS 31, ICS 32, ICS 33, lessons, quizzes, and study activity",
        "url": "https://github.com/zhiyuanrong/LMS-Learning-Management-System",
        "action": "View on GitHub",
    },
    {
        "name": "45 nm CMOS NAND Gate Design and Simulation",
        "kind": "Cadence Virtuoso · Spectre · Python",
        "description": "Designed a two-input CMOS NAND gate and swept transistor widths to tune its switching behavior. Measured a simulated average propagation delay of 9.88 ps at 1.0 V and 27 °C.",
        "image": "portfolio/img/projects/nand-gate.jpg",
        "image_alt": "Spectre transient waveforms showing NAND gate inputs and output",
        "slug": "cmos-nand-gate",
        "action": "View project",
        "details": [
            "I built the two-input NAND gate in Cadence Virtuoso with FreePDK45 transistor models and verified all four input combinations using Spectre transient simulation.",
            "I swept both PMOS and NMOS widths. With 135 nm PMOS and 90 nm NMOS devices, the swept input was 0.5064 V when the output crossed 0.50 V, close to the half-supply target.",
            "I exported Cadence ViVA data to Python to calculate propagation delay and plot the results. Across the tested conditions, delay decreased with higher supply voltage and increased with higher temperature.",
        ],
    },
    {
        "name": "Low-Frequency Band-Pass Filter Design",
        "kind": "LTspice · Python",
        "description": "Compared buffered and unbuffered RC filter designs under a 10 kΩ load to measure the effect of interstage loading on gain and bandwidth.",
        "image": "portfolio/img/projects/band-pass.png",
        "image_alt": "Bode plot showing the simulated filter gain and phase across frequencies",
        "slug": "low-frequency-band-pass-filter",
        "action": "View project",
        "details": [
            "I designed a low-frequency RC band-pass filter and added voltage buffers to isolate its stages. I compared both designs under the same 10 kΩ load, looking at peak gain, peak frequency, and −3 dB bandwidth.",
            "I ran stepped AC sweeps in LTspice for three filter settings. I wrote a Python script that reads the complex voltage from LTspice raw files, converts magnitude to decibels, unwraps phase, and exports frequency, gain, and phase data to CSV.",
        ],
    },
    {
        "name": "UCI Aero Design Website",
        "kind": "Next.js · React · Tailwind CSS",
        "description": "Built a responsive site for UCI’s aircraft design team with team and subteam profiles, news, sponsor pages, and a contact form.",
        "image": "portfolio/img/projects/aero-design.jpg",
        "image_alt": "Overview of the UCI Aero Design team website",
        "url": "https://www.aerodesignuci.com",
        "action": "Visit website",
    },
    {
        "name": "Art12C Final Project Website",
        "kind": "Web development · Digital art",
        "description": "Explored the web as a medium for digital art in UC Irvine’s ART 12C course, using custom layouts and animated elements on the homepage.",
        "image": "portfolio/img/projects/art12c.jpg",
        "image_alt": "Homepage of the ART 12C digital art project",
        "url": "https://art12-c-final-project-website.vercel.app",
        "action": "Visit website",
    },
    {
        "name": "Personal Introduction Website",
        "kind": "Django · HTML · CSS",
        "description": "Built this responsive portfolio to share my work and experience, with optimized media for the video-led homepage.",
        "image": "portfolio/img/projects/personal-website.jpg",
        "image_alt": "Overview of Jason Rong’s personal introduction website",
        "url": "https://github.com/JasonRong999/Personal-Website",
        "action": "View on GitHub",
    },
]


def home(request):
    projects = [
        {**project, "url": reverse("project_detail", args=[project["slug"]])}
        if "slug" in project else project
        for project in PROJECTS
    ]
    resume_entries = [
        {
            "date": "Jun 2026 – Present",
            "title": "Web Developer",
            "place": "Aero Design UCI",
            "logo": "portfolio/img/aero-design-logo.jpg",
            "logo_alt": "Aero Design UCI logo",
            "details": [
                "Built a full-stack website for a 100+ member engineering organization using React, Next.js, and Django.",
                "Designed Django REST endpoints for team members, aircraft projects, and announcements so the team could update content dynamically.",
                "Raised the Lighthouse performance score from 72 to 96 through image optimization, lazy loading, code splitting, and server-side rendering.",
                "Reduced team image payloads by 90% through resizing and compression and measured warm-request response times under 0.1 seconds.",
            ],
        },
        {
            "date": "Jan 2026 – May 2026",
            "title": "Software Developer",
            "place": "Inspur",
            "logo": "portfolio/img/inspur-logo.png",
            "logo_alt": "Inspur logo",
            "details": [
                "Developed and maintained enterprise web applications using React, HTML5, Java, and Spring Boot.",
                "Improved API latency by 10–16% by restructuring REST endpoints and removing redundant database queries.",
                "Used JPA fetch joins to reduce N+1 queries in the Spring Boot backend.",
                "Contributed to production releases and cloud solutions for 10+ enterprise clients using PaaS and SaaS.",
            ],
        },
        {
            "date": "May 2025 – Oct 2025",
            "title": "Software Engineer",
            "place": "Yoster Electrical Devices LLM",
            "details": [
                "Built a commercial product website with React, TypeScript, Next.js, and Django to improve product visibility.",
                "Reduced duplicated UI code by 40% with reusable React components and refined navigation and layouts based on user feedback.",
                "Redesigned the backend and migrated services to Django, increasing request handling capacity by 2–3×.",
            ],
        },
    ]

    context = {
        "name": "Jason Rong",
        "role": "Software Engineer",
        "phone": "9496565800",
        "email": "rongzhiyuan0905@outlook.com",
        "instagram": "rongzhiyuan999",
        "projects": projects,
        "resume_entries": resume_entries,
        "skills": ["Django", "Python", "Java", "JavaScript", "React", "CSS", "UI/UX improvement", "C++", "HTML", "ClaudeCode", "CodeX", "RESTframework", "JSX", "JavaScript", "Node.js", "Spring Boot", "SQL", "MySQL", "Frontend craft", "Backend development", "Agile methodologies", "Team collaboration"],
    }
    return render(request, "portfolio/home.html", context)


def project_detail(request, slug):
    for project in PROJECTS:
        if project.get("slug") == slug:
            return render(request, "portfolio/project_detail.html", {"project": project})
    raise Http404("Project not found")
