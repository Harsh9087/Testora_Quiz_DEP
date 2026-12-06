"""Interview, Resume & Career Readiness Study Notes (10 Complete Modules)."""

_CAR_REF = [
    "Testora Quiz Career & Placement Readiness Program - https://testoraquiz.com",
]


def _career_note(
    slug: str,
    order: int,
    subcat: str,
    title: str,
    topic: str,
    desc: str,
    concepts: list,
    solved: list,
    questions: list,
    exam_name: str = "Campus Placements & Career Growth",
    difficulty: str = "Beginner",
):
    return {
        "slug": slug,
        "title": title,
        "category": "interview_career",
        "category_display": "Interview & Career Development",
        "subcategory": subcat,
        "exam_name": exam_name,
        "subject": "Career & Interview Readiness",
        "topic": topic,
        "difficulty": difficulty,
        "description": desc,
        "prerequisites": "Active final/pre-final year student or job seeker.",
        "syllabus_weightage": "Directly impacts resume shortlisting, technical rounds, HR closure, and starting compensation.",
        "diagram_nodes": ["Audit Baseline", "Apply STAR / XYZ", "Mock Rehearsal", "Quantify Metrics", "Offer Conversion"],
        "diagram_title": f"{topic} Execution Framework",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "CAREER",
        "badge_color": "blue",
        "display_order": order,
        "learning_objectives": [
            f"Master actionable frameworks for {topic}.",
            "Replace generic vague claims with measurable outcome-driven statements.",
            "Identify and eliminate common fresher rejection mistakes cleanly."
        ],
        "concepts": concepts,
        "solved_examples": solved,
        "common_mistakes": [
            "Memorizing robotic scripted paragraphs word-for-word instead of structuring 3 clean bullet talking points.",
            "Failing to tailor bullets and stories toward the target job description."
        ],
        "shortcuts_tips": [
            "Record 2-minute practice responses on video to spot filler phrases and stiff body posture immediately."
        ],
        "practice_questions": questions,
        "revision_summary": [
            "Lead with measurable outcomes, ownership, and calm structured articulation."
        ],
        "references": _CAR_REF,
    }


NOTES = [
    _career_note(
        slug="car_01_hr_behavioral_star_stories",
        order=101,
        subcat="HR & Behavioral Prep",
        title="HR & Behavioral Interviews: STAR Method, 'Tell Me About Yourself' & Tough Q&A",
        topic="HR & Behavioral STAR Strategy",
        desc="Master the Present-Past-Future intro formula, build a 5-story STAR bank covering leadership/failure/conflict, and handle relocation, weakness & 'Why join us?' cleanly.",
        concepts=[
            {
                "heading": "The STAR Matrix & Core HR Intent Decoding",
                "paragraphs": [
                    "Behavioral interviewers use past actions to predict future reliability: Structure answers via STAR — Situation (15% brief context), Task (10% your exact goal), Action (55% specific technical/interpersonal steps YOU drove using 'I', not vague 'we'), and Result (20% quantified outcome + key lesson).",
                    "Open 'Tell Me About Yourself' cleanly in 60-75 seconds using Present (degree/primary stack + strongest project metric) -> Past (relevant internship/certification) -> Future (why this engineering role excites you)."
                ],
                "table": {
                    "headers": ["HR Prompt", "Real Intent Being Tested", "Winning Strategy"],
                    "rows": [
                        ["What is your biggest weakness?", "Self-awareness + active growth", "State real non-fatal skill + concrete action currently fixing it"],
                        ["Tell me about a failure / bug", "Accountability & learning speed", "Own root cause zero blame; show safeguard added afterward"],
                        ["Team conflict scenario", "Empathy + data-driven compromise", "Focus on shared project goal, objective pros/cons, respectful resolution"]
                    ]
                }
            }
        ],
        solved=[
            {"problem": "Reframe weak answer 'My weakness is I am a perfectionist / work too hard.'", "solution": "Replace cliche with authentic growth: 'Early in college projects I spent too long polishing UI details before locking backend API contracts; I now enforce strict milestone timeboxing using Kanban tasks so core functionality ships first.'", "answer": "Specific authentic area + active mitigation habit"}
        ],
        questions=[
            {"question": "In the STAR behavioral interview framework, which component should receive the LARGEST share (~55%) of your answer?", "options": ["Situation background", "Your specific Action", "Salary expectation", "Teammates' bios"], "answer": "Your specific Action", "explanation": "Interviewers want clear visibility into what YOU personally executed and decided."}
        ]
    ),
    _career_note(
        slug="car_02_technical_project_walkthrough",
        order=102,
        subcat="Technical Interview Prep",
        title="Technical Interviews: Project Deep-Dives, Debugging Strategy & Whiteboard Etiquette",
        topic="Technical Interview Mastery",
        desc="Present capstone software projects persuasively, handle unfamiliar interview questions gracefully without bluffing, and explain architecture, trade-offs, and debugging.",
        concepts=[
            {
                "heading": "4-Minute Project Pitch Blueprint",
                "paragraphs": [
                    "Present any project concisely in four layers: (1) Problem & Users, (2) Tech Architecture & Data Schema (why SQLite/Postgres vs NoSQL, why REST endpoints), (3) Hardest Technical Bottleneck you personally fixed, and (4) Verification/Metrics (latency, accuracy, tests).",
                    "When stuck on an unfamiliar conceptual question, NEVER guess arrogantly or bluff! State what you DO know clearly, reason aloud from first principles, and confirm politely."
                ]
            }
        ],
        solved=[
            {"problem": "How to respond when interviewer asks 'Why did you use PostgreSQL/SQLite instead of MongoDB?'", "solution": "Explain relational ACID guarantees, foreign-key integrity across users/exams/payments, strict schema validation, and indexed joins over ad-hoc JSON documents.", "answer": "Connect DB choice directly to ACID & relational integrity needs"}
        ],
        questions=[
            {"question": "Best response if an interviewer catches a genuine flaw or edge case in your whiteboard code:", "options": ["Argue the case won't happen", "Stay silent and erase everything", "Acknowledge constructively, trace the failing input, and patch cleanly", "Blame the language compiler"], "answer": "Acknowledge constructively, trace the failing input, and patch cleanly", "explanation": "Coachability & calm collaborative debugging signal senior engineering potential."}
        ]
    ),
    _career_note(
        slug="car_03_group_discussion_frameworks",
        order=103,
        subcat="Group Discussion Prep",
        title="Group Discussion (GD) & Case Study Frameworks: Opening, Rebuttal & Summary",
        topic="Group Discussion Mastery",
        desc="Stand out calmly in crowded campus Group Discussions using SPELIT/PESTEL structured points, polite assertive entry cues, data grounding, and summarizing leadership.",
        concepts=[
            {
                "heading": "Structured GD Roles & Assertive Etiquette",
                "paragraphs": [
                    "Assessors score four GD dimensions: Content Depth, Communication Clarity, Listening & Team Etiquette, and Leadership Direction. Dominating via shouting scores ZERO in teamwork; 2-to-3 crisp 25-second high-signal interventions outperform continuous noise.",
                    "Whenever a discussion derails into repetition, steer calmly: 'Building on Speaker 3's economic point, let's also weigh the regulatory and long-term upskilling lens...'."
                ]
            }
        ],
        solved=[
            {"problem": "Draft a strong 20-second GD conclusion.", "solution": "Synthesize both majority consensus and valid dissent fairly without sneaking in brand-new arguments: 'To conclude, while rapid adoption raises transitional risk, phased regulation paired with continuous workforce reskilling offers sustainable value.'", "answer": "Balanced 2-sentence synthesis honoring key viewpoints"}
        ],
        questions=[
            {"question": "In a Group Discussion, disagreeing professionally sounds best as:", "options": ["You are completely wrong.", "I respect that perspective on cost, however field scalability suggests...", "Listen to me first!", "Ignore their point completely."], "answer": "I respect that perspective on cost, however field scalability suggests...", "explanation": "Acknowledge peer point politely before contrasting with reason/evidence."}
        ]
    ),
    _career_note(
        slug="car_04_ats_resume_engineering",
        order=104,
        subcat="Resume Writing",
        title="ATS-Friendly Resume Engineering: Google XYZ Bullets & Zero-Fluff Formatting",
        topic="ATS Resume Development",
        desc="Build a crisp 1-page single-column ATS-parseable technical resume using the 'Accomplished X as measured by Y by doing Z' bullet formula cleanly.",
        concepts=[
            {
                "heading": "ATS Parsing Rules & XYZ Impact Bullets",
                "paragraphs": [
                    "Applicant Tracking Systems (ATS) struggle with multi-column tables, decorative progress bars ('Python 85%'), text boxes inside header/footer regions, and image-based PDFs. Stick to single-column selectable text PDFs with standard headers: Education, Experience/Internships, Projects, Technical Skills, Achievements.",
                    "Convert passive responsibility bullets ('Worked on backend APIs') into active Google XYZ impact bullets: 'Reduced API p95 latency by 38% (420ms -> 260ms) across 15 endpoints by introducing Redis caching and composite DB indexing in FastAPI.'"
                ]
            }
        ],
        solved=[
            {"problem": "Upgrade weak bullet: 'Made a quiz website in React and Python.'", "solution": "'Engineered a full-stack proctored assessment platform (Next.js, FastAPI, SQLite) supporting 39 timed mock tests, role-based dashboards, and automated PDF evaluation.'", "answer": "Action Verb + Specific Stack + Measurable Scale"}
        ],
        questions=[
            {"question": "Why should candidates avoid skill percentage bars (e.g., 'Java: 4/5 stars') on resumes?", "options": ["Uses too much black ink", "Subjective, uncalibrated self-rating & breaks ATS text extraction", "Too brief", "Recruiters only accept JPEG resumes"], "answer": "Subjective, uncalibrated self-rating & breaks ATS text extraction", "explanation": "Group tools plainly as Proficient vs Familiar and prove mastery via project outcomes."}
        ]
    ),
    _career_note(
        slug="car_05_linkedin_github_portfolio",
        order=105,
        subcat="Personal Branding",
        title="LinkedIn Optimization, GitHub Hygiene & Developer Portfolio Guide",
        topic="LinkedIn & GitHub Branding",
        desc="Optimize LinkedIn Headline/About/Featured sections for recruiter boolean search, clean up GitHub READMEs with architecture diagrams & screenshots, and launch a fast portfolio.",
        concepts=[
            {
                "heading": "Recruiter Boolean Discovery & Repository Proof",
                "paragraphs": [
                    "Recruiters search LinkedIn using keyword booleans (`Python AND FastAPI AND React`). Craft a keyword-rich Headline ('Final-Year CS | Full-Stack Developer (Next.js, FastAPI, SQL) | Problem Solver') rather than vague 'Aspiring Techie | Looking for Opportunities'.",
                    "Pin top 4 GitHub repositories each featuring a concise README with problem statement, live demo link/GIF, local setup commands, API summary, and test pass proof."
                ]
            }
        ],
        solved=[
            {"problem": "What single section turns casual GitHub visitors into interview callbacks?", "solution": "A crisp visual README showing architecture overview, key technical decisions, live working URL/screenshots, and automated test verification.", "answer": "Clear architecture-backed README with screenshots/demo"}
        ],
        questions=[
            {"question": "Most effective LinkedIn Headline style for campus recruiters:", "options": ["Student at XYZ College", "CS Grad | Full-Stack & Cloud (React, Python, AWS) | Open to SDE Roles", "Unemployed Seeking Any Job", "Motivational Quote"], "answer": "CS Grad | Full-Stack & Cloud (React, Python, AWS) | Open to SDE Roles", "explanation": "Combines target role + concrete searchable technical skills."}
        ]
    ),
    _career_note(
        slug="car_06_workplace_etiquette_communication",
        order=106,
        subcat="Workplace Readiness",
        title="Workplace Etiquette, Scrum Standups, Code Reviews & Professional Communication",
        topic="Workplace Professionalism",
        desc="Transition smoothly from college to corporate engineering: asynchronous Slack/Teams etiquette, constructive PR reviews, 60-second standup updates, and early blocker escalation.",
        concepts=[
            {
                "heading": "High-Trust Asynchronous & Standup Habits",
                "paragraphs": [
                    "Never send bare 'Hi' / 'Are you there?' messages on Slack/Teams—bundle context cleanly in one polite message so teammates respond asynchronously without context-switching loss.",
                    "In Code Reviews, critique code behavior objectively ('Can we handle null user_id here to avoid KeyError?') never the author personally."
                ]
            }
        ],
        solved=[
            {"problem": "Deliver a sharp 30-second Daily Standup update.", "solution": "Yesterday: Completed study PDF endpoint & 4 unit tests. Today: Integrating pagination UI and running TypeScript checks. Blockers: Need staging env API URL confirmation before 3 PM.", "answer": "Yesterday / Today / Explicit Blockers"}
        ],
        questions=[
            {"question": "When blocked on an unfamiliar codebase bug for >2 hours as a junior/intern, best practice is:", "options": ["Wait silently for 3 days", "Document what you tested, logs observed & two hypotheses, then ask concisely", "Ping 10 random channels with 'Help urgent'", "Rewrite unrelated files"], "answer": "Document what you tested, logs observed & two hypotheses, then ask concisely", "explanation": "Shows ownership and lets mentors unblock you in 2 minutes."}
        ]
    ),
    _career_note(
        slug="car_07_internship_offcampus_playbook",
        order=107,
        subcat="Job Search Strategy",
        title="Internship Acquisition & Off-Campus Cold Outreach Playbook",
        topic="Off-Campus Strategy",
        desc="Multiply off-campus interview calls using official career portals, warm referral requests, 100-word proof-of-work cold emails, and open-source/hackathon pipelines.",
        concepts=[
            {
                "heading": "Targeted Referrals & Proof-of-Work Outreach",
                "paragraphs": [
                    "Mass-DMing 'Plz refer me sir' without sharing Job ID and resume rarely receives replies. Effective referral requests supply: (1) Exact Job Link/ID, (2) 2-line skills match summary, (3) 1 notable deployed project link, and (4) Clean PDF resume attached."
                ]
            }
        ],
        solved=[
            {"problem": "Write a concise referral request under 90 words.", "solution": "Greeting -> Express specific interest in Backend Intern (Job ID #4821) -> Mention building a production FastAPI/Next.js system serving timed exams + SQL optimization -> Attach 1-page resume -> Respect their time cleanly.", "answer": "Job ID + Specific Fit + Attached Resume + Polite Close"}
        ],
        questions=[
            {"question": "Which details MUST accompany a polite referral message?", "options": ["Personal home address", "Exact Job ID/URL, concise fit match & 1-page PDF resume", "Salary demand first", "All high school mark sheets"], "answer": "Exact Job ID/URL, concise fit match & 1-page PDF resume", "explanation": "Makes submitting the portal referral effortless for the employee."}
        ]
    ),
    _career_note(
        slug="car_08_campus_placement_90day_roadmap",
        order=108,
        subcat="Placement Strategy",
        title="Campus Placement 90-Day Sprint Plan: Daily Aptitude, DSA & CS Timetable",
        topic="90-Day Placement Roadmap",
        desc="Balance college semesters with a realistic 12-week execution plan covering Quant/LR fluency, 150 curated DSA patterns, Core CS (DBMS/OS/CN/OOP), 2 flagship projects, and weekly mock tests.",
        concepts=[
            {
                "heading": "Three-Phase 12-Week Execution Rhythm",
                "paragraphs": [
                    "Weeks 1-4 (Foundation): Finish Core Quant + LR formulas, complete Array/String/HashMap/Stack fundamentals, finalize 1-page ATS resume. Weeks 5-8 (Depth): Trees/Graphs/DP basics, DBMS/SQL/OS/CN, build & deploy 1 clean full-stack or ML project. Weeks 9-12 (Simulation): Take 2-3 timed Company Mock Tests/week, conduct mock HR/Technical interviews, and review every error log."
                ]
            }
        ],
        solved=[
            {"problem": "Why does keeping an 'Error Notebook' boost mock test scores faster than attempting 500 unreviewed questions?", "solution": "Reviewing why you missed each question (concept gap, speed trap, misread base) prevents repeating identical mistakes across future drives.", "answer": "Error log closes recurring conceptual & pacing leaks"}
        ],
        questions=[
            {"question": "Most effective weekly cadence during the final month before campus placements:", "options": ["Only reading theory passively", "Taking timed company mocks + maintaining an Error Analysis Log + mock interviews", "Ignoring aptitude until day before", "Starting 5 brand new unfinished apps"], "answer": "Taking timed company mocks + maintaining an Error Analysis Log + mock interviews", "explanation": "Timed feedback + targeted remediation rapidly builds test stamina."}
        ]
    ),
    _career_note(
        slug="car_09_salary_negotiation_offer_eval",
        order=109,
        subcat="Offers & Compensation",
        title="Salary Negotiation, CTC Breakdown (Fixed vs Variable/ESOPs) & Offer Evaluation",
        topic="Offer Evaluation & Negotiation",
        desc="Decode Indian & global tech offer letters cleanly: Base Fixed Pay vs Performance Variable, Joining Bonus clawbacks, PF/Gratuity deductions, and polite evidence-based negotiation scripts.",
        concepts=[
            {
                "heading": "Deconstructing CTC vs Real Monthly In-Hand Salary",
                "paragraphs": [
                    "Headlines quoting '12 LPA CTC' frequently bundle 1-year retention bonuses, 4-year vested RSUs/ESOPs, employer PF contributions, and variable bonus caps. Always compute Annual Fixed Gross = Base + Fixed Allowances minus PF/Tax to compare competing offers apples-to-apples.",
                    "Wait until you hold a formal written/verbal selection signal before negotiating diplomatically, anchoring on market benchmarks, competing offers, or specialized skills—never personal living expenses."
                ]
            }
        ],
        solved=[
            {"problem": "Compare Offer A (Rs 10L Fixed + Rs 1L Variable) vs Offer B (Rs 8.5L Fixed + Rs 3L 4-Yr ESOPs).", "solution": "Annual cash certainty strongly favors Offer A (`10L` predictable monthly liquidity vs `8.5L` base; unvested illiquid ESOPs only realize value upon exit events).", "answer": "Compare guaranteed annual Base Cash & liquidity timelines carefully"}
        ],
        questions=[
            {"question": "Which component reflects guaranteed monthly pre-tax earnings regardless of annual company bonus cycles?", "options": ["Joining Bonus clawback", "Base Fixed Salary", "4-Year Unvested RSUs", "Variable Performance Cap"], "answer": "Base Fixed Salary", "explanation": "Base Fixed pay forms reliable recurring take-home & future increment baseline."}
        ]
    ),
    _career_note(
        slug="car_10_cuet_clat_nda_global_orientation",
        order=110,
        subcat="Broader Entrance Guide",
        title="Additional Exams Orientation: CUET, CLAT, NDA, MHT-CET & IELTS/GRE Strategy",
        topic="Multi-Exam Syllabus Orientation",
        desc="Structured orientation guide covering official patterns & preparation anchors for CUET UG/PG, CLAT Legal Reasoning, UPSC NDA/CDS, Maharashtra CET, and IELTS/GRE/GMAT.",
        concepts=[
            {
                "heading": "Key Structure Across Major National & Global Admissions",
                "paragraphs": [
                    "Verify live yearly rules at respective official authorities (`exams.nta.ac.in/CUET-UG`, `consortiumofnlus.ac.in`, `upsc.gov.in`, `cetcell.mahacet.org`, `ets.org`). Focus core effort on NCERT conceptual domains (CUET/NDA/MHT-CET), passage-driven Legal/Logical principles (CLAT), and timed analytical writing + adaptive Quant/Verbal (GRE/GMAT/IELTS)."
                ],
                "table": {
                    "headers": ["Exam", "Core Testing Focus", "Official Portal Check"],
                    "rows": [
                        ["CUET UG", "Language + NCERT Class 12 Domain Subjects + General Test", "nta.ac.in"],
                        ["CLAT", "Passage-based Legal Reasoning, English, Logical, Current Affairs, QT", "consortiumofnlus.ac.in"],
                        ["NDA / CDS", "UPSCs Math + General Ability Test (GAT) + SSB Interview", "upsc.gov.in"],
                        ["IELTS / GRE", "Academic Reading/Listening/Speaking/Writing / Quant & Verbal Reasoning", "ielts.org / ets.org"]
                    ]
                }
            }
        ],
        solved=[
            {"problem": "In CLAT Legal Reasoning passages, if the stated passage principle contradicts a real-world Supreme Court rule you remember, which MUST you apply?", "solution": "CLAT instructs candidates strictly to apply the PRINCIPLE stated inside the passage to the given facts, never external legal overrides!", "answer": "Apply the stated passage principle strictly"}
        ],
        questions=[
            {"question": "In passage-based Legal Reasoning (CLAT style), conclusions must derive strictly from:", "options": ["Outside statutory hearsay", "Principles & facts explicitly provided in the passage", "Personal moral preference", "Wikipedia definitions"], "answer": "Principles & facts explicitly provided in the passage", "explanation": "Passage principles govern every inference regardless of outside memorization."}
        ],
        exam_name="CUET, CLAT, NDA, MHT-CET, IELTS & GRE"
    )
]
