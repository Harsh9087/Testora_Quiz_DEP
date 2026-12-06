"""Deep Textbook Expansions for Company Placement Prep (12) and Interview & Career (10)."""

DEEP_COMP_CAREER = {
    "comp_01_tcs_nqt_digital_guide": {
        "concepts": [
            {
                "heading": "TCS NQT Adaptive Track Upgrades (Ninja → Digital → Prime Quantitative Blueprint)",
                "paragraphs": [
                    "TCS NQT separates Foundation sections (Numerical, Verbal, Reasoning under strict non-revisitable question timers) from Advanced sections (Advanced Quant/Reasoning + 2 Coding problems: Easy-Medium Array/String Simulation + Medium-Hard DP/Greedy/Sliding-Window). Advancing to Digital/Prime interviews depends heavily on clean pass rates across BOTH Foundation accuracy (>80%) AND passing all hidden boundary test cases on Coding Question #2!",
                    "Crucial TCS trap: Advanced Quant frequently embeds multi-step DI tables, Quadratic/Log inequalities, Base-N arithmetic, and Clocks/Calendars that require avoiding silly sign slips when navigating forward-only timers.",
                ],
                "table": {
                    "headers": ["Track Tier", "Typical Academic Bar", "Deciding Exam Signal"],
                    "rows": [
                        ["TCS Ninja", "Clean Foundation + 1 Coding Partial/Full", "Zero negative-style wild guessing; fast basic Quant"],
                        ["TCS Digital", "Strong Advanced Aptitude + 1.5–2 Coding", "Edge-case clean code + DBMS/SQL/OOP clarity in Tech PI"],
                        ["TCS Prime", "Both Coding 100% Optimal + System Design / Core CS", "Time/space complexity proof + live debugging depth"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "TCS Pattern Coding: Given N stations with fuel & cost arrays, return starting index completing circular route or -1.", "solution": "Track `total_surplus` and `tank`. Whenever `tank < 0`, reset `start = i + 1` and `tank = 0`! If `total_surplus >= 0` at end, return `start` in O(N) time and O(1) space.", "answer": "O(N) Greedy single-pass reset algorithm"},
        ],
    },
    "comp_02_infosys_sp_dse_se_guide": {
        "concepts": [
            {
                "heading": "Infosys Cryptarithmetic, Logical Puzzles & SP/DSE Dynamic Programming Rounds",
                "paragraphs": [
                    "Infosys Systems Engineer assessments weight Syllogisms, Cryptarithmetic (`SEND + MORE = MONEY`), Data Sufficiency, and Pseudo-code pointer/recursion traces heavily alongside Verbal RC. Specialist Programmer (SP) and DSE tests escalate abruptly to 3 LeetCode Medium-Hard problems covering Graph BFS/Bitmask DP, Monotonic Stacks, and Modulo Arithmetic Combinatorics (`10^9 + 7`).",
                    "Master Cryptarithmetic rapidly using carry bounds (`M = 1` automatically whenever two n-digit words sum to an `(n+1)`-digit result!), parity checks, and trailing units-digit uniqueness.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Solve `BASE + BALL = GAMES` leading-digit deduction.", "solution": "Two 4-digit numbers sum to a 5-digit result GAMES → Leading digit G MUST equal 1! And B >= 5 with carry.", "answer": "Leading digit G = 1 guaranteed by carry bound"},
        ],
    },
    "comp_03_wipro_nlth_elite_guide": {
        "concepts": [
            {
                "heading": "Wipro Essay Mechanics, Technical MCQs & Automata Simulation Coding",
                "paragraphs": [
                    "Wipro NLTH pairs Aptitude + Logical + Verbal with an automated Essay Writing evaluation scoring spelling hygiene, paragraph coherence (Intro + 2 Body Arguments + Conclusion), active-voice transitions, and >= 200-word completeness, followed by 2 Automata Coding challenges emphasizing array rotations, string frequency histograms, and pattern simulations.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Rotate an integer array right by K steps in-place in O(1) extra space.", "solution": "Normalize `k %= n`. Reverse `[0..n-1]`, reverse `[0..k-1]`, reverse `[k..n-1]`.", "answer": "Three-reversal in-place O(N) algorithm"},
        ],
    },
    "comp_04_accenture_ase_fullstack_guide": {
        "concepts": [
            {
                "heading": "Accenture Cognitive Eliminator, Common Applications (MS Office/Cloud/Pseudocode) & Communication Round",
                "paragraphs": [
                    "Accenture's Stage-1 Cognitive & Technical Assessment is an immediate eliminator: Pseudocode bitwise/loop traces, MS Word/Excel shortcuts & VLOOKUP/Pivot concepts, Network Security (DNS, TLS, Firewalls), and Cloud fundamentals decide progression BEFORE the coding stage unlocks! Never overlook Common Applications & Network Security MCQs—they contribute ~25% of Stage-1 weightage.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Trace pseudocode: `a=5; b=3; for c=1 to 3: a=(a^c)+b; print a`", "solution": "c=1: (5^1)+3 = 4+3=7. c=2: (7^2)+3 = 5+3=8. c=3: (8^3)+3 = 11+3=14.", "answer": "14"},
        ],
    },
    "comp_05_cognizant_genc_pro_next_guide": {
        "concepts": [
            {
                "heading": "Cognizant SQL Clusters, GenC Pro Cloud/API Tracks & Behavioral Rubric",
                "paragraphs": [
                    "Cognizant differentiates GenC (Aptitude + Communication), GenC Pro (Java/Python/Cloud + SQL query evaluation), and GenC Next (full DS/Algo + clean OOP schema/API refactoring). In SQL hands-on clusters, expect Multi-Table `LEFT JOIN` + `GROUP BY` + `HAVING` + Date arithmetic (`TIMESTAMPDIFF`) with strict NULL-handling (`COALESCE`).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Write SQL returning customers who placed ZERO orders.", "solution": "Use `LEFT JOIN orders o ON c.id = o.cust_id WHERE o.id IS NULL` (safer than `NOT IN` when subquery may contain NULLs!).", "answer": "LEFT JOIN ... WHERE o.id IS NULL"},
        ],
    },
    "comp_06_capgemini_exceller_guide": {
        "concepts": [
            {
                "heading": "Capgemini Pseudocode Elimination, Behavioral Psychometrics & Game-Based Spatial Logic",
                "paragraphs": [
                    "Capgemini Exceller places Game-Based Cognitive puzzles (Deductive Geo-Sudo, Grid Lock, Motion Switch, Inductive Pattern rules) alongside tough C/Pseudocode elimination (bitwise shifts, static storage persistence, short-circuit `&&` / `||` side-effects). Stay calm under game speed pressure—accuracy counts heavier than erratic fast guessing!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Evaluate C short-circuit: `int x=0, y=5; if (x && ++y) {} printf(\"%d\", y);`", "solution": "Since left operand `x` is 0 (false), `&&` short-circuits immediately; `++y` NEVER executes!", "answer": "y stays 5"},
        ],
    },
    "comp_07_hcltech_campus_hiring": {
        "concepts": [
            {
                "heading": "HCLTech GET Engineering Core, Networking Protocols & Core CS Fluency",
                "paragraphs": [
                    "HCLTech campus drives probe foundational IT infrastructure mastery alongside standard aptitude: OSI layer protocols (ARP vs RARP vs ICMP vs DNS), Linux file permissions (`chmod 755` = `rwxr-xr-x`), DBMS keys/joins, and reliable Object-Oriented fundamentals.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Interpret `chmod 750 deploy.sh`.", "solution": "7=rwx (owner), 5=r-x (group), 0=--- (others).", "answer": "Owner: rwx, Group: r-x, Others: none"},
        ],
    },
    "comp_08_tech_mahindra_prep": {
        "concepts": [
            {
                "heading": "Tech Mahindra Multi-Round Funnel, Psychometric Consistency & Conversational AI Round",
                "paragraphs": [
                    "Tech Mahindra assesses English Essay Coherence, Technical CS MCQs, Psychometric behavioral consistency (answer truthfully without self-contradictory extremes across mirrored items), and Automated Spoken Versant/Conversational clarity.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "How do psychometric evaluations detect random answering?", "solution": "Mirrored/inverted trait pairs (`Enjoys leading teams` vs `Prefers solitary solo tasks always`) flag erratic contradictions.", "answer": "Maintain consistent, honest workplace alignment"},
        ],
    },
    "comp_09_ibm_ase_prep_guide": {
        "concepts": [
            {
                "heading": "IBM HackerRank Coding Standards, Number-Series Reasoning & English Grammar Audit",
                "paragraphs": [
                    "IBM campus coding screens run strictly on HackerRank stdin/stdout harnesses where slow O(N²) loops or unparsed trailing whitespace fail hidden tests—always choose HashMaps/Sliding Windows, parse input lines robustly, and test empty/single-element boundary inputs.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Group Anagrams from N strings of average length L efficiently.", "solution": "Encode each word as a 26-char frequency tuple key `(c_a,...,c_z)` inside a HashMap in O(N·L) rather than sorting each word in O(N·L log L).", "answer": "O(N·L) frequency-signature HashMap"},
        ],
    },
    "comp_10_deloitte_consulting_analyst_guide": {
        "concepts": [
            {
                "heading": "Deloitte USI Versant, NLA Business Case Guesstimates & Data-Analytics Interviews",
                "paragraphs": [
                    "Deloitte USI & India Technical Analyst interviews blend SQL/Python querying with MECE Business Guesstimates ('Estimate daily UPI transactions in Bengaluru'): define explicit segmentation assumptions, compute top-down/bottom-up sanity bounds, and highlight commercial levers cleanly.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Apply MECE structuring to estimate Bengaluru daily Metro ridership.", "solution": "Segment Population (~13M) → Working/Student commuters (~45%) → Metro corridor coverage share (~18%) × trips/day (2) → cross-check against published fleet train capacity!", "answer": "Explicit segmented tree + capacity sanity cross-check"},
        ],
    },
    "comp_11_faang_sde_product_prep": {
        "concepts": [
            {
                "heading": "FAANG/Product SDE Bar: Pattern-First Problem Solving, Trade-Off Justification & HLD/LLD",
                "paragraphs": [
                    "Top product companies (Amazon, Microsoft, Google, Atlassian) score four axes simultaneously: Problem Clarification & Edge-Case Discovery BEFORE coding, Optimal Time/Space Asymptotics, Clean Production-Ready Decomposition, and Behavioral Leadership Principles (Ownership, Disagree & Commit, Dive Deep). Explain invariants aloud continuously as you code!",
                ],
                "table": {
                    "headers": ["Pattern Family", "Trigger Signal", "Canonical Examples"],
                    "rows": [
                        ["Monotonic Deque / Heap", "Sliding max or Kth top stream", "Sliding Window Max, Merge K Sorted Lists"],
                        ["Union-Find / Topo Sort", "Connectivity or prerequisite ordering", "Course Schedule II, Accounts Merge"],
                        ["Tries / Prefix Trees", "Word dictionary / prefix autocomplete", "Word Search II, Implement Trie"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Challenge", "problem": "Design an O(1) `get` and `put` LRU Cache.", "solution": "Combine a HashMap (`key -> DoublyLinkedList Node`) for O(1) lookup with a Sentinel-headed Doubly Linked List for O(1) move-to-front and tail eviction.", "answer": "HashMap + Doubly Linked List → O(1) get & put"},
        ],
    },
    "comp_12_zoho_ltimindtree_guide": {
        "concepts": [
            {
                "heading": "Zoho Round-by-Round Pure C/Java Dry Coding & LLD Systems (Taxi Booking, Maze, Invoice Engine)",
                "paragraphs": [
                    "Zoho's hallmark campus process tests raw logical fluency in C/Java WITHOUT heavy library crutches (Round 2: string/matrix recursion without built-in regex shortcuts; Round 3: full multi-entity Console Application design in 2–3 hours such as Call Taxi Booking, Train Ticket Reservation with Waitlist/RAC state transitions, or Brick-Breaker simulation!). LTIMindtree pairs standard Coding with Core Java/SQL/Testing deep dives.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "What state queues should a Railway Reservation LLD manage cleanly?", "solution": "Maintain Confirmed Berths, RAC slots (2 passengers/side-lower), and FIFO Waitlist queue (`Queue<Passenger>`)—on cancellation, promote RAC#1 -> Confirmed and Waitlist#1 -> RAC automatically!", "answer": "Confirmed Pool + RAC Queue + Waitlist FIFO Queue"},
        ],
    },
    "car_01_hr_behavioral_star_stories": {
        "concepts": [
            {
                "heading": "Situation–Task–Action–Result (STAR) Story Matrix & Conflict/Failure Calibration",
                "paragraphs": [
                    "Prepare 6 reusable STAR stories covering: Ownership Beyond Scope, Technical Disagreement Resolved with Data, Hard Production Bug/Deadline Crunch, Cross-Team Collaboration, Learning From a Mistake, and Mentoring/Leadership. Keep Situation + Task under 25% of your speaking time—spend 60%+ on the specific Actions YOU drove (`I designed...`, not `we fixed...`) and close with quantified Results!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "How should you frame a genuine past weakness or failure in HR?", "solution": "Pick a real technical/process gap (not fake 'I work too hard'), describe the concrete correction system you instituted (automated pre-commit tests / checklists), and show zero recurrence since.", "answer": "Honest root cause + systemic guardrail + verified outcome"},
        ],
    },
    "car_02_technical_project_walkthrough": {
        "concepts": [
            {
                "heading": "Architectural Narrative, Bottleneck Defense & Schema Trade-Off Mastery",
                "paragraphs": [
                    "Senior engineers evaluate resume projects by probing decisions YOU made rather than framework buzzwords: WHY PostgreSQL vs MongoDB? HOW did you index hot queries? WHAT happens when Redis goes down or a webhook fires twice? Draw a clean 4-box Request→API→Worker→Storage flow before zooming into one tough bug you diagnosed with metrics.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Defend database pagination choice for a 10M-row feed: Offset vs Cursor pagination.", "solution": "`OFFSET 100000` forces scanning/discarding 100k rows causing O(N) slowdown and duplicate drift on writes; Cursor pagination (`WHERE id < last_id LIMIT 20`) stays O(log N) forever using indexed B+ Tree seeks.", "answer": "Cursor/Keyset pagination avoids O(N) offset degradation"},
        ],
    },
    "car_03_group_discussion_frameworks": {
        "concepts": [
            {
                "heading": "PESTEL & Stakeholder Decomposition Frameworks for High-Signal GD Entries",
                "paragraphs": [
                    "Winning Group Discussions reward clarity, active synthesis, and calm consensus building over shouting volume. Structure opening or mid-round pivots via PESTEL (Political, Economic, Social, Technological, Environmental, Legal) or Stakeholder Mapping (`Customers vs Engineers vs Regulators`)—and always credit previous speakers by point before adding fresh evidence.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Enter a noisy GD cleanly after minute 4 without interrupting rudely.", "solution": "Use a crisp bridge: 'Building on Speaker #3's cost point, if we inspect the regulatory compliance layer under PESTEL...' ", "answer": "Synthesize prior point + pivot to uncovered framework dimension"},
        ],
    },
    "car_04_ats_resume_engineering": {
        "concepts": [
            {
                "heading": "Google XYZ Impact Formula, ATS Parser Safety & 1-Page Signal Density",
                "paragraphs": [
                    "Write every resume bullet using Google's XYZ template: `Accomplished [X] as measured by [Y], by doing [Z]` (e.g., 'Reduced batch CSV import latency by 62% (8.4s -> 3.2s) for 5,000+ rows by streaming chunked bulk inserts in SQLAlchemy'). Keep 1-column reverse-chronological layout, selectable standard fonts, and zero decorative skill progress bars.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Upgrade weak bullet: 'Worked on backend APIs in FastAPI.'", "solution": "Quantify scale, engineering mechanism, and concrete performance impact.", "answer": "'Built 14 FastAPI REST endpoints with RBAC & indexed pagination serving <120ms p95 response times across 1,500+ test records.'"},
        ],
    },
    "car_05_linkedin_github_portfolio": {
        "concepts": [
            {
                "heading": "Pinned Repository Standards, Architecture READMEs & Recruiter Discovery Signals",
                "paragraphs": [
                    "Recruiters and hiring managers scan GitHub for 30 seconds: ensure top 3 pinned repos contain clean README architecture diagrams, environment setup instructions, screenshots/GIFs, passing unit tests, and meaningful commit messages (`Add idempotent classroom seeder` instead of `fix2`).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Craft a crisp LinkedIn headline beyond 'Final Year B.Tech Student'.", "solution": "Combine target role, verified core stack, and proof artifact.", "answer": "'Software Engineer (Full-Stack & Python/React) | Built Scalable Assessment & Real-Time Classroom Systems'"},
        ],
    },
    "car_06_workplace_etiquette_communication": {
        "concepts": [
            {
                "heading": "Scrum Standups, Constructive PR Code Reviews & Blameless Incident Escalation",
                "paragraphs": [
                    "Keep daily standups under 60 seconds: Yesterday's verified outcome, Today's single priority, and Explicit Blockers needing help. In Pull Request reviews, critique code behavior objectively ('Calling `db.commit()` inside loop adds 500 round-trips; let's batch outside') rather than personal phrasing.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Escalate a production outage cleanly on team Slack.", "solution": "Share Symptom + Impact Scope + Mitigation Underway + ETA for next update.", "answer": "'[SEV-2] Checkout webhook returning 502 since 14:10 IST (~12% requests). Rolling back commit abc123 now; next update in 10 mins.'"},
        ],
    },
    "car_07_internship_offcampus_playbook": {
        "concepts": [
            {
                "heading": "Cold Outreach Architecture, Warm Referral Timing & Open-Source Proof Loops",
                "paragraphs": [
                    "Off-campus responses climb 4x when cold emails attach a 3-sentence value hook referencing a specific bug/feature of the target company's engineering blog or product alongside a live 60-second demo URL, instead of generic 'Please find my attached resume'. Apply within the first 48 hours of role posting.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Draft a high-signal referral DM under 75 words.", "solution": "Greeting + Job ID + 2 strongest quantified metrics matching JD + public resume/GitHub link + graceful opt-out.", "answer": "Concise, specific Job ID + quantified match proof + zero pressure"},
        ],
    },
    "car_08_campus_placement_90day_roadmap": {
        "concepts": [
            {
                "heading": "12-Week Periodized Placement Sprint (Weeks 1-4 Core, 5-8 Patterns, 9-12 Full Mocks)",
                "paragraphs": [
                    "Execute placement prep like athletic periodization: Weeks 1–4 lock Quantitative foundations + Array/String/HashMap DSA + DBMS/SQL; Weeks 5–8 master Trees/Graphs/DP + OS/CN + 2 polished projects; Weeks 9–12 simulate full 90-minute company mocks weekly followed by strict error-log re-testing within 48 hours.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Allocate daily 3.5 hours effectively during Semester 7.", "solution": "60m Timed Aptitude/Core CS MCQs + 90m Coding (2 problems + dry run) + 60m Project/Mock Review.", "answer": "Daily balanced 60/90/60 split with Sunday error-log audit"},
        ],
    },
    "car_09_salary_negotiation_offer_eval": {
        "concepts": [
            {
                "heading": "CTC vs In-Hand Take-Home Math, Variable/ESOP Haircuts & Anchoring Etiquette",
                "paragraphs": [
                    "Never confuse Cost-to-Company (CTC) headline numbers with monthly Cash In-Hand! CTC frequently bundles 4-year vested ESOPs, joining bonuses with clawbacks, Employer PF + Gratuity, and performance-linked Variable pay (10–25%). Compute exact Monthly Net = (Fixed Basic + Allowances - Employee PF - Prof Tax - Income Tax) / 12 before comparing offers.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Compare Offer A (12 LPA Fixed, 0 Var) vs Offer B (14 LPA: 10L Fixed + 2L Var + 2L Joining Bonus).", "solution": "Year-1 cash favors Offer B marginally on joining bonus, while Year-2 base fixed cash is Rs 2L higher on Offer A (compounding future appraisals/switches!).", "answer": "Compare Year-1 & Year-2 Base Fixed cash explicitly"},
        ],
    },
    "car_10_cuet_clat_nda_global_orientation": {
        "concepts": [
            {
                "heading": "Negative-Marking Cutoff Strategy Across CUET, CLAT, NDA & MHT-CET / GRE",
                "paragraphs": [
                    "Exams with asymmetric negative marking (+4/-1 in JEE/NEET/NDA, +5/-1 in CUET, +1/-0.25 in CLAT) obey Expected Value `EV = p·Gain - (1-p)·Penalty`: eliminating EVEN 2 of 4 choices lifts random `p` from 0.25 to 0.50, raising EV from `+0.25` (+4/-1) to positive `+1.50`! Pure blind 1-of-4 guesses should still be skipped on high-penalty papers.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Compute Expected Marks under +5/-1 if 2 of 4 options are eliminated cleanly.", "solution": "p = 0.50. EV = 0.5(5) - 0.5(1) = +2.0 marks/question (strongly profitable to attempt!).", "answer": "EV = +2.0 marks/question"},
        ],
    },
}
