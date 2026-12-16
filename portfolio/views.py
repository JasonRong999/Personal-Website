from django.http import Http404
from django.shortcuts import render
from django.urls import reverse


PROJECTS = [
    {
        "name": "Full-Stack Learning Management System",
        "kind": "Next.js · React · Django",
        "description": "Built a learning dashboard for UC Irvine’s ICS 31, 32, and 33 courses with lesson navigation, quizzes, and study activity tracking.",
        "image": "portfolio/img/projects/lms.jpg",
        "image_alt": "ICS Learning Hub dashboard showing course progress, recent sections, study activity, and quiz overview",
        "url": "https://github.com/zhiyuanrong/LMS-Learning-Management-System",
        "action": "View on GitHub",
    },
    {
        "name": "45 nm CMOS NAND Gate Design and Simulation",
        "kind": "Cadence Virtuoso · Spectre · Python",
        "description": "Designed a two-input CMOS NAND gate and swept transistor widths to tune its switching behavior. Measured a simulated average propagation delay of 9.88 ps at 1.0 V and 27 °C.",
        "image": "portfolio/img/projects/nand-schematic.png",
        "image_alt": "Cadence Virtuoso schematic of the two-input CMOS NAND gate",
        "image_caption": "The baseline Cadence schematic uses four 90 nm-wide transistors and a 1.0 V supply.",
        "slug": "cmos-nand-gate",
        "action": "View project",
        "sections": [
            {
                "title": "Circuit design and truth-table verification",
                "description": "I built the gate in Cadence Virtuoso and simulated it in Spectre using FreePDK45 VTG models. Two parallel PMOS transistors pull the output high when either input is low. Two series NMOS transistors pull it low when both inputs are high. I drove A and B with 0–1 V pulses with 4 ns and 2 ns periods, respectively. The 12 ns run showed three repetitions of all four input combinations and verified the expected NAND output in each case.",
                "figures": [
                    {
                        "image": "portfolio/img/projects/nand-transient.png",
                        "alt": "Input A, input B, and output waveforms over twelve nanoseconds",
                        "caption": "The output settles low only when both inputs are high, during 3–4 ns, 7–8 ns, and 11–12 ns.",
                    },
                ],
            },
            {
                "title": "PMOS and NMOS width sweeps",
                "description": "I held B at 1.0 V, swept A in 10 mV steps, and interpolated the input voltage where the output crossed 0.50 V. Increasing PMOS width shifted the crossing upward. The 135 nm PMOS and 90 nm NMOS pair crossed at 0.5064 V, just 6.4 mV above half supply. In a separate sweep, increasing NMOS width from 90 to 110 nm shifted the crossing down from 0.4803 to 0.4679 V. The fixed PMOS width of 90 nm in that sweep was inferred from the matching baseline trace.",
                "figures": [
                    {
                        "image": "portfolio/img/projects/nand-pmos-sweep.png",
                        "alt": "Voltage transfer curves for five PMOS widths with NMOS width fixed",
                        "caption": "PMOS sweep with both NMOS devices fixed at 90 nm.",
                    },
                    {
                        "image": "portfolio/img/projects/nand-nmos-sweep.png",
                        "alt": "Voltage transfer curves for NMOS widths from 90 to 110 nanometers",
                        "caption": "NMOS sweep with fixed PMOS width inferred from the baseline.",
                    },
                ],
            },
            {
                "title": "Propagation delay across supply voltage and temperature",
                "description": "I held B high, pulsed A, and used Python to interpolate the input and output crossings at half supply from Cadence ViVA exports. At 1.0 V and 27 °C, the high-to-low and low-to-high delays were 11.96 ps and 7.80 ps, averaging 9.88 ps. At 27 °C, raising the supply from 0.80 V to 1.20 V reduced average delay from 12.90 ps to 8.33 ps. At 1.0 V, raising the temperature from 0 °C to 90 °C increased average delay from 8.63 ps to 13.62 ps.",
                "figures": [
                    {
                        "image": "portfolio/img/projects/nand-supply-delay.png",
                        "alt": "Average propagation delay decreases as supply voltage rises",
                        "caption": "Supply sweep from 0.80 V to 1.20 V at 27 °C.",
                    },
                    {
                        "image": "portfolio/img/projects/nand-temperature-delay.png",
                        "alt": "Average propagation delay increases as temperature rises",
                        "caption": "Temperature sweep from 0 °C to 90 °C at 1.0 V.",
                    },
                ],
            },
        ],
    },
    {
        "name": "Low-Frequency Band-Pass Filter Design",
        "kind": "LTspice · Python",
        "description": "Designed a tunable six-stage RC band-pass filter to isolate different bass ranges. Added buffers to reduce loading between the filter sections and at the output.",
        "image": "portfolio/img/projects/band-pass-schematic.png",
        "image_alt": "LTspice schematic of the buffered six-stage RC band-pass filter",
        "image_caption": "EBUF separates the low-pass and high-pass ladders. EOUT drives the 10 kΩ load.",
        "slug": "low-frequency-band-pass-filter",
        "action": "View project",
        "sections": [
            {
                "title": "Six-stage RC circuit and tuning",
                "description": "I cascaded three low-pass RC stages with three high-pass RC stages. Directly connecting the ladders allows the first high-pass stage to load the last low-pass stage. I inserted an ideal unity-gain buffer between the sections and a second buffer before the 10 kΩ load. The BAND parameter scales all six capacitors as C/BAND. Setting BAND to 0.5, 1, or 2 shifts each stage’s nominal corner to about 50.37, 100.73, or 201.46 Hz.",
            },
            {
                "title": "LTspice AC sweep",
                "description": "I swept a 1 V AC input from 1 Hz to 20 kHz at 100 points per decade. The gain peaks occurred at 50.1, 100.0, and 199.5 Hz, with a peak magnitude of about −19.76 dB at each setting. Doubling BAND moved the response up approximately one octave.",
                "figures": [
                    {
                        "image": "portfolio/img/projects/band-pass-ltspice-sweep.jpg",
                        "alt": "LTspice output magnitude and phase traces for three BAND settings",
                        "caption": "The LTspice viewer shows magnitude as solid lines and phase as dotted lines.",
                    },
                ],
            },
            {
                "title": "Python analysis of gain, phase, and bandwidth",
                "description": "My Python script reads complex output voltages directly from the LTspice raw file, converts magnitude to decibels, unwraps phase, and exports the results to CSV. By interpolating the points 3 dB below each peak, I calculated bandwidths of about 54.6 Hz, 109.2 Hz, and 218.5 Hz for the three settings. The simulation uses ideal buffers and a stepped parameter. A physical implementation would also need an op-amp and switched-capacitor design.",
                "figures": [
                    {
                        "image": "portfolio/img/projects/band-pass.png",
                        "alt": "Python Bode plot of magnitude and unwrapped phase for all three filter settings",
                        "caption": "Gain and phase from the LTspice AC sweep, replotted in Python.",
                    },
                ],
            },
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
        {
            "date": "Aug 2025 – Present",
            "title": "Undeclared / Undecided Major Mentor",
            "place": "UC Irvine",
            "logo": "portfolio/img/uci-logo.png",
            "logo_alt": "UC Irvine Anteaters logo",
            "details": [
                "Organized educational, social, and academic activities to help mentees connect with the UCI community.",
                "Met regularly with mentees and helped three students explore their interests and enroll in their target majors.",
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
        "skills": [
            "Python", "JavaScript", "Java", "TypeScript", "C++", "SQL", "MongoDB",
            "React", "Next.js", "Django", "Spring Boot", "Node.js", "CSS3", "Tailwind CSS", "HTML5",
            "Git", "GitHub", "Linux", "MySQL", "REST APIs", "AWS", "JWT Authentication", "Vercel",
        ],
    }
    return render(request, "portfolio/home.html", context)


def project_detail(request, slug):
    for project in PROJECTS:
        if project.get("slug") == slug:
            return render(request, "portfolio/project_detail.html", {"project": project})
    raise Http404("Project not found")
