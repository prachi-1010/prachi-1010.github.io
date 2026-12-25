"""Structured portfolio data for Prachi Tataria (Research-focused, Official Logos)."""

PROFILE = {
    "name": "Prachi Tataria",
    "first_name": "Prachi",
    "last_name": "Tataria",
    "greeting": "Hi, I'm Prachi 👋",
    "tagline": "ICT Engineering Student & Applied ML Researcher at PDEU. Investigating 6G wireless intelligence, data systems, and human-centered technology.",
    "role": "ICT Engineering Student & Applied ML Researcher",
    "location": "Gandhinagar, Gujarat, India",
    "phone": "+91 7984114618",
    "phone_href": "tel:+917984114618",
    "email": "tatariaprachi10@gmail.com",
    "linkedin": "https://www.linkedin.com/in/prachi-tataria-890a2b28a/",
    "linkedin_handle": "linkedin.com/in/prachi-tataria-890a2b28a",
    "university": "Pandit Deendayal Energy University, Gandhinagar",
    "degree": "B.Tech in Information & Communication Technology",
    "duration": "2023 – 2027",
    "cgpa": "8.83 / 10",
    "coursework": [
        "Machine Learning",
        "NLP",
        "Big Data Analytics",
        "Data Structures",
        "DBMS",
        "Embedded Systems",
        "Web Development",
        "IoT",
        "Operating Systems",
        "Theory of Computation",
    ],
    "summary": (
        "Motivated ICT engineering student with a strong foundation in machine learning, "
        "statistical modeling, and full-stack systems. Co-authoring 6G federated learning research "
        "for IEEE TENCON 2026 while building practical, reliable technology with care."
    ),
}

EXPERIENCE = [
    {
        "company": "BrainyBeam Infotech Pvt. Ltd.",
        "logo": "images/logos/brainybeam.png",
        "location": "Ahmedabad",
        "role": "Machine Learning & Data Science Intern",
        "period": "May – Jun 2026",
        "default_open": False,
        "points": [
            "Conducted data preprocessing, exploratory analysis, feature engineering, stratified sampling, hyperparameter tuning, and comparative model evaluation.",
            "Tree-Based Regression Study: Benchmarked Linear Regression, Decision Tree, Random Forest, Gradient Boosting, XGBoost, LightGBM, and CatBoost pipelines.",
            "California Housing Prediction: Developed and deployed an interactive predictive web application using Streamlit.",
            "Election Forecasting: Formulated supervised predictive models for voter turnout and election outcomes.",
        ],
    },
    {
        "company": "Forensic Knight",
        "logo": "images/logos/forensicknight.svg",
        "location": "Remote",
        "role": "Digital Marketing Intern",
        "period": "Jan – Feb 2025",
        "default_open": False,
        "points": [
            "Supported digital content strategy, audience engagement, and promotional outreach campaigns.",
            "Collaborated across remote teams to communicate technical and cybersecurity topics clearly.",
        ],
    },
]

EDUCATION = [
    {
        "school": "Pandit Deendayal Energy University, Gandhinagar",
        "logo": "images/logos/pdeu.png",
        "degree": "B.Tech in Information & Communication Technology · CGPA: 8.83 / 10",
        "details": "Coursework in Machine Learning, NLP, Big Data Analytics, Embedded Systems, IoT, DBMS, Operating Systems, and Theory of Computation.",
        "period": "2023 – 2027",
        "url": "https://pdeu.ac.in",
        "url_label": "pdeu.ac.in",
    },
    {
        "school": "Harvard — Project Management",
        "logo": "images/logos/harvard.svg",
        "degree": "Certification · Project Planning, Execution & Delivery",
        "details": "Structured project scoping, milestone tracking, stakeholder communication, and collaborative delivery.",
        "period": "Certified",
        "url": "",
        "url_label": "",
    },
    {
        "school": "NPTEL · IIT Bombay",
        "logo": "images/logos/nptel.png",
        "degree": "Certification · Incubation and Entrepreneurship",
        "details": "Problem-solution validation, venture incubation fundamentals, and translating technical ideas into real-world impact.",
        "period": "Certified",
        "url": "https://nptel.ac.in",
        "url_label": "nptel.ac.in",
    },
]

SKILLS_PILLS = [
    {"name": "Python", "icon": "devicon-python-plain colored"},
    {"name": "C", "icon": "devicon-c-plain colored"},
    {"name": "C++", "icon": "devicon-cplusplus-plain colored"},
    {"name": "SQL", "icon": "devicon-azuresqldatabase-plain colored"},
    {"name": "MATLAB", "icon": "devicon-matlab-plain colored"},
    {"name": "Scikit-learn", "icon": "devicon-scikitlearn-plain colored"},
    {"name": "PySpark", "icon": "devicon-apachespark-original colored"},
    {"name": "NumPy", "icon": "devicon-numpy-plain colored"},
    {"name": "Pandas", "icon": "devicon-pandas-plain colored"},
    {"name": "Matplotlib", "icon": "devicon-matplotlib-plain colored"},
    {"name": "Federated Learning", "icon": "fa-solid fa-network-wired"},
    {"name": "LSTM & NLP", "icon": "fa-solid fa-brain"},
    {"name": "Next.js", "icon": "devicon-nextjs-plain"},
    {"name": "React", "icon": "devicon-react-original colored"},
    {"name": "Node.js", "icon": "devicon-nodejs-plain colored"},
    {"name": "FastAPI", "icon": "devicon-fastapi-plain colored"},
    {"name": "Flask", "icon": "devicon-flask-original"},
    {"name": "Streamlit", "icon": "devicon-streamlit-plain colored"},
    {"name": "PostgreSQL", "icon": "devicon-postgresql-plain colored"},
    {"name": "MySQL", "icon": "devicon-mysql-plain colored"},
    {"name": "Prisma ORM", "icon": "devicon-prisma-original"},
    {"name": "SQLite", "icon": "devicon-sqlite-plain colored"},
    {"name": "ESP32 & MQTT", "icon": "fa-solid fa-microchip"},
    {"name": "Arduino", "icon": "devicon-arduino-plain colored"},
    {"name": "Vercel", "icon": "devicon-vercel-original"},
]

PROJECTS = [
    {
        "index": "01",
        "slug": "indiarail-insight",
        "title": "IndiaRail Insight: Delay Propagation Study",
        "subtitle": "Big Data & Temporal Modeling",
        "category": "PySpark · FastAPI · React",
        "period": "Data Systems Investigation",
        "flowchart": "images/flow-indiarail.svg",
        "flowchart_alt": "IndiaRail Insight PySpark ETL to FastAPI and React methodology flow",
        "short_desc": (
            "Investigated station-wise bottlenecks and cascading railway delays using distributed "
            "PySpark ETL pipelines for schema validation, cleaning, and temporal aggregation."
        ),
        "overview": (
            "An analytical investigation into large-scale railway operational delays. Built reproducible "
            "PySpark ETL pipelines to enforce schema integrity, sanitize noisy delay records, and model "
            "station-wise, temporal, and cascading delay propagation served through FastAPI to React."
        ),
        "highlights": [
            "Formulated distributed PySpark ETL stages for schema validation, anomaly cleaning, and Parquet aggregation.",
            "Quantified station-level bottlenecks, temporal peak patterns, and downstream delay propagation.",
            "Exposed structured analytical endpoints via FastAPI for interactive exploration in React.",
        ],
        "architecture": [
            {"step": "01", "title": "Data Integrity", "detail": "Validate raw schedule schemas and filter corrupted delay entries."},
            {"step": "02", "title": "PySpark ETL", "detail": "Compute station-wise and temporal aggregations at scale."},
            {"step": "03", "title": "FastAPI Layer", "detail": "Serve normalized delay propagation metrics over REST."},
            {"step": "04", "title": "Visual Analysis", "detail": "Inspect cascading delays across corridors and stations."},
        ],
        "tech": ["Python", "PySpark", "FastAPI", "React", "ETL", "Parquet"],
    },
    {
        "index": "02",
        "slug": "smart-home-security",
        "title": "Edge Telemetry & Intrusion Monitoring",
        "subtitle": "Smart Home Security & Energy Study",
        "category": "ESP32-S3 · MQTT · Node.js",
        "period": "Embedded IoT Investigation",
        "flowchart": "images/flow-smarthome.svg",
        "flowchart_alt": "Smart Home Security ESP32-S3 MQTT Node.js SQLite telemetry flow",
        "short_desc": (
            "Designed a bi-directional ESP32-S3 and MQTT telemetry architecture with Node.js/SQLite "
            "logging to evaluate real-time intrusion detection and automated energy relay control."
        ),
        "overview": (
            "An empirical embedded systems study linking ESP32-S3 edge nodes with a Node.js and SQLite "
            "service layer. Investigated low-latency MQTT telemetry for real-time intrusion alerts, "
            "historical sensor logging, and remote relay control."
        ),
        "highlights": [
            "Evaluated sub-second ESP32-S3 sensor acquisition and command dispatch over MQTT.",
            "Implemented Node.js REST APIs and SQLite time-series event logging for intrusion tracking.",
            "Built a real-time web interface to monitor telemetry anomalies and actuate energy relays.",
        ],
        "architecture": [
            {"step": "01", "title": "Edge Sensing", "detail": "ESP32-S3 samples intrusion sensors and controls hardware relays."},
            {"step": "02", "title": "MQTT Pub/Sub", "detail": "Bi-directional telemetry stream between edge and server."},
            {"step": "03", "title": "State & Logging", "detail": "Node.js REST services persist events in SQLite."},
            {"step": "04", "title": "Live Telemetry", "detail": "Real-time dashboard for anomaly monitoring and actuation."},
        ],
        "tech": ["ESP32-S3", "MQTT", "Node.js", "SQLite", "REST APIs"],
    },
    {
        "index": "03",
        "slug": "fullstack-quiz-website",
        "title": "Timed Assessment & Learner Analytics",
        "subtitle": "Full-Stack Evaluation Platform",
        "category": "Next.js · PostgreSQL · Prisma",
        "period": "EdTech Systems Study",
        "flowchart": "images/flow-quiz.svg",
        "flowchart_alt": "Full-Stack Quiz Website NextAuth Prisma PostgreSQL methodology flow",
        "short_desc": (
            "Built and deployed an authenticated assessment platform using AI-assisted workflows "
            "to study timed evaluations, automated scoring, performance tracking, and gamification."
        ),
        "overview": (
            "A deployed full-stack assessment system built with Next.js, PostgreSQL, Prisma ORM, and "
            "NextAuth—combining identity-verified sessions and timed assessment constraints with "
            "longitudinal performance tracking and gamified feedback."
        ),
        "highlights": [
            "Integrated secure session authentication via NextAuth backed by PostgreSQL and Prisma ORM.",
            "Designed timed assessment state machines with automated grading and attempt history.",
            "Incorporated performance analytics and gamification loops to encourage consistent practice.",
        ],
        "architecture": [
            {"step": "01", "title": "Authentication", "detail": "Verified learner sessions managed with NextAuth."},
            {"step": "02", "title": "Timed Evaluation", "detail": "Deterministic countdown flow and instant scoring."},
            {"step": "03", "title": "Relational Model", "detail": "Prisma + PostgreSQL storing attempts and metrics."},
            {"step": "04", "title": "Analytics & Streaks", "detail": "Performance tracking and gamified progression."},
        ],
        "tech": ["Next.js", "PostgreSQL", "Prisma", "NextAuth"],
    },
    {
        "index": "04",
        "slug": "systems-and-nlp-builds",
        "title": "Systems Architecture, NLP & Cryptography Lab",
        "subtitle": "Foundational Experiments",
        "category": "Logisim · ESP32 · MATLAB",
        "period": "Academic Research & Lab",
        "flowchart": "images/flow-systems.svg",
        "flowchart_alt": "16-bit CPU, ESP32 RFID Attendance, and NLP/MATLAB lab flow",
        "short_desc": (
            "Experimental coursework spanning 16-bit CPU datapath simulation (Logisim), ESP32-RFID "
            "attendance telemetry, TF-IDF & N-gram perplexity evaluation, PCA/LDA, and MATLAB ciphers."
        ),
        "overview": (
            "A collection of foundational hardware, statistical NLP, and applied mathematics investigations "
            "conducted during B.Tech ICT coursework at PDEU."
        ),
        "highlights": [
            "Simulated a complete 16-bit CPU architecture (ALU, control unit, instruction cycle) in Logisim.",
            "Built an ESP32 contactless RFID attendance logger for automated campus telemetry.",
            "Evaluated TF-IDF, N-gram perplexity, PCA/LDA feature projection, and classical MATLAB encryption.",
        ],
        "architecture": [
            {"step": "01", "title": "16-Bit CPU", "detail": "Custom ALU, registers, and instruction datapath in Logisim."},
            {"step": "02", "title": "RFID Telemetry", "detail": "ESP32 + RFID hardware node for contactless logging."},
            {"step": "03", "title": "Language Models", "detail": "TF-IDF, Bag of Words, N-grams, and perplexity analysis."},
            {"step": "04", "title": "PCA/LDA & Crypto", "detail": "Feature reduction and classical ciphers in MATLAB."},
        ],
        "tech": ["Logisim", "ESP32", "RFID", "Python", "MATLAB"],
    },
]

TIMELINE = [
    {
        "date": "Oct 2026",
        "title": "IEEE TENCON 2026 · Bali, Indonesia",
        "location": "Research Co-author & Presenter · Publication Pending",
        "description": (
            "Optimization and Performance Analysis of Federated Learning Based Active User Detection for "
            "CF-mMIMO Network for 6G Communication System. Built an LSTM federated framework with K-Means, "
            "Voronoi AP assignment, and differential privacy achieving 84–90% accuracy (1.5–2.5 pp gap vs centralized)."
        ),
        "image": "images/research-fl-mimo.svg",
        "image_alt": "6G CF-mMIMO Federated Learning Diagram",
        "icon": "fa-solid fa-satellite-dish",
        "badge": "6G Research",
    },
    {
        "date": "Ongoing",
        "title": "Low-Complexity Signal Detection in XL-MIMO",
        "location": "Wireless Communications Research",
        "description": (
            "Exploring MMSE, Zero Forcing, Gauss-Seidel, Jacobi, Neumann Series, Chebyshev, and "
            "LCRID-based signal detection methods for extra-large MIMO antenna arrays."
        ),
        "image": "images/research-xl-mimo.jpg",
        "image_alt": "XL-MIMO Antenna Array Diagram",
        "icon": "fa-solid fa-wave-square",
        "badge": "XL-MIMO",
    },
    {
        "date": "2024 – 2025",
        "title": "SPIC MACAY · Publicity Head",
        "location": "PDEU Chapter",
        "description": (
            "Led campus publicity and student outreach to celebrate and promote Indian classical music, "
            "arts, and heritage culture amongst youth."
        ),
        "icon": "fa-solid fa-feather-pointed",
        "badge": "Leadership",
    },
    {
        "date": "2023 – 2025",
        "title": "Science & Technical Committee, PDEU",
        "location": "Event Management & Publicity Subcommittee",
        "description": (
            "Organized and promoted campus technical workshops, events, and student community initiatives "
            "across two academic years."
        ),
        "icon": "fa-solid fa-people-group",
        "badge": "Campus Tech",
    },
    {
        "date": "Community · 2024",
        "title": "Leo Club Gandhidham & IMD Educational Visit",
        "location": "Gandhidham · Recognized in Sandesh & Divya Bhaskar",
        "description": (
            "Active community service recognized in regional newspapers Sandesh and Divya Bhaskar, "
            "alongside an educational visit to the India Meteorological Department (IMD, 2024)."
        ),
        "icon": "fa-solid fa-hand-holding-heart",
        "badge": "Community Service",
    },
]
