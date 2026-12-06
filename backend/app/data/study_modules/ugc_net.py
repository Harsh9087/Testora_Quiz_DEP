"""UGC NET & SET Paper 1 Preparation Study Notes (5 Complete Modules)."""

_NET_REF = [
    "NTA UGC NET Official Portal & Syllabus - https://ugcnet.nta.nic.in (Verified 2026-12-05)",
    "Testora Quiz UGC NET Paper 1 Curriculum - https://testoraquiz.com",
]

NOTES = [
    {
        "slug": "net_01_teaching_aptitude_pedagogy",
        "title": "UGC NET Paper 1: Teaching Aptitude, Bloom's Taxonomy & Evaluation",
        "category": "ugc_net",
        "category_display": "UGC NET & SET",
        "subcategory": "Unit I: Teaching Aptitude",
        "exam_name": "UGC NET / SET Paper 1",
        "subject": "Teaching Aptitude",
        "topic": "Teaching Levels & Evaluation",
        "difficulty": "Intermediate",
        "description": "Master Memory/Understanding/Reflective teaching levels, Pedagogy vs Andragogy vs Heutagogy, Bloom's Revised Cognitive domains, SWAYAM/MOOCs, and Formative vs Summative Assessment.",
        "prerequisites": "Graduate teaching orientation.",
        "syllabus_weightage": "Unit I contributes ~5 questions (10 marks) in mandatory Paper 1.",
        "diagram_nodes": ["Memory (Herbart)", "Understanding (Morrison)", "Reflective (Hunt)", "Formative Feedback", "Summative Grading"],
        "diagram_title": "Levels of Teaching & Assessment Loop",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "UGC NET",
        "badge_color": "purple",
        "display_order": 86,
        "learning_objectives": [
            "Classify teaching scenarios across Memory (rote), Understanding (relationship), and Reflective (critical inquiry) levels.",
            "Distinguish Formative Assessment (during instruction, improves learning) from Summative Assessment (end-term grading/certification).",
            "Recall SWAYAM 4 Quadrants & Evaluation models cleanly (CBCS, Criterion vs Norm-referenced)."
        ],
        "concepts": [
            {
                "heading": "Three Levels of Teaching & Evaluation Types",
                "paragraphs": [
                    "Memory Level (Herbart) builds factual recall; Understanding Level (Morrison) stresses conceptual mastery & principles; Reflective Level (Hunt) centers on independent problem-solving & critical inquiry by mature learners.",
                    "Criterion-Referenced Tests measure mastery against fixed benchmarks (e.g., passing 40% driving rubric), whereas Norm-Referenced Tests rank test-takers against cohort percentiles (e.g., GATE/CAT percentile)."
                ],
                "table": {
                    "headers": ["Concept", "Proponent / Platform", "Key Characteristic"],
                    "rows": [
                        ["Memory Level", "Herbart", "Stimulus-response recall & rote memory"],
                        ["Understanding Level", "Morrison", "Grasping generalization & examples"],
                        ["Reflective Level", "Hunt", "Learner-centered hypothesis & critical thinking"],
                        ["SWAYAM 4 Quadrants", "MoE India Initiative", "Video Lecture, E-Content, Self-Assessment, Discussion Forum"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "An instructor gives weekly ungraded quizzes solely to pinpoint topic misconceptions and adjust lectures. Which assessment type?", "solution": "Assessment performed DURING learning to diagnose and enhance instruction is Formative Evaluation.", "answer": "Formative Evaluation"}
        ],
        "common_mistakes": [
            "Mixing up Criterion-Referenced (absolute standards) vs Norm-Referenced (relative peer ranking)."
        ],
        "shortcuts_tips": [
            "Bloom's Revised Taxonomy order low-to-high: Remember -> Understand -> Apply -> Analyze -> Evaluate -> Create."
        ],
        "practice_questions": [
            {"question": "Highest cognitive teaching level encouraging original critical problem solving by students:", "options": ["Memory Level", "Autonomous Level", "Reflective Level", "Understanding Level"], "answer": "Reflective Level", "explanation": "Hunt's Reflective level pushes critical inquiry above memory/understanding."},
            {"question": "Which evaluation ranks students relative to peer group percentile rather than fixed rubric criteria?", "options": ["Diagnostic", "Formative", "Norm-Referenced", "Criterion-Referenced"], "answer": "Norm-Referenced", "explanation": "Norm-referenced grading compares test-taker against peer distribution norms."}
        ],
        "revision_summary": [
            "Herbart = Memory; Morrison = Understanding; Hunt = Reflective.",
            "Formative = for learning improvement; Summative = of learning certification."
        ],
        "references": _NET_REF
    },
    {
        "slug": "net_02_research_aptitude_ethics",
        "title": "UGC NET Paper 1: Research Aptitude, Hypothesis Testing & Ethics",
        "category": "ugc_net",
        "category_display": "UGC NET & SET",
        "subcategory": "Unit II: Research Aptitude",
        "exam_name": "UGC NET / SET Paper 1",
        "subject": "Research Aptitude",
        "topic": "Research Methods & Statistics",
        "difficulty": "Intermediate",
        "description": "Master Positivism vs Post-Positivism, Experimental vs Ex-post-facto vs Action Research, Probability vs Non-Probability sampling, Type I/II statistical errors, and APA/IEEE citation & plagiarism ethics.",
        "prerequisites": "Basic statistics intuition.",
        "syllabus_weightage": "Unit II contributes ~5 questions (10 marks) consistently.",
        "diagram_nodes": ["Problem & Gap", "Literature Review", "Hypothesis H0 / H1", "Sampling & Design", "Analysis & Ethics"],
        "diagram_title": "Scientific Research Methodology Cycle",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 87,
        "learning_objectives": [
            "Distinguish Action Research (Plan -> Act -> Observe -> Reflect for local immediate improvement) from Fundamental Research.",
            "Classify Probability Sampling (Random, Stratified, Cluster, Systematic) vs Non-Probability (Snowball, Purposive, Quota).",
            "Eliminate confusion between Type-I (alpha: false positive rejecting true H0) and Type-II (beta: false negative failing to reject false H0) errors."
        ],
        "concepts": [
            {
                "heading": "Sampling, Variables & Hypothesis Errors",
                "paragraphs": [
                    "In True Experimental design, the researcher actively manipulates the Independent Variable (IV) while observing Dependent Variable (DV) and controlling extraneous variables via randomization. In Ex-Post Facto research, the independent event already occurred so manipulation is impossible!",
                    "Rejecting a TRUE Null Hypothesis (H0) is a Type I Error (probability = significance level alpha); failing to reject a FALSE Null Hypothesis is a Type II Error (beta)."
                ]
            }
        ],
        "solved_examples": [
            {"problem": "A school teacher modifies her teaching worksheet weekly through Plan-Act-Observe-Reflect cycles to fix classroom math scores. Identify research type.", "solution": "Immediate practitioner cycle solving a local problem cleanly characterizes Action Research.", "answer": "Action Research"}
        ],
        "common_mistakes": [
            "Confusing Stratified Sampling (sample proportionally WITHIN every homogeneous stratum) with Cluster Sampling (pick entire naturally heterogeneous groups randomly)."
        ],
        "shortcuts_tips": [
            "Type I = Reject TRUE H0 (False Alarm); Type II = Accept FALSE H0 (Missed Effect)."
        ],
        "practice_questions": [
            {"question": "Snowball Sampling is a type of:", "options": ["Simple Random Sampling", "Non-Probability Sampling", "Stratified Sampling", "Cluster Sampling"], "answer": "Non-Probability Sampling", "explanation": "Referrals by early subjects do not grant known equal selection probability."},
            {"question": "Rejecting a True Null Hypothesis (H0) constitutes:", "options": ["Type I Error", "Type II Error", "Standard Deviation", "Sampling Bias"], "answer": "Type I Error", "explanation": "False positive rejection of true H0 is Type I error (alpha)."}
        ],
        "revision_summary": [
            "Action research cycle: Plan -> Act -> Observe -> Reflect.",
            "Probability sampling guarantees non-zero calculable selection odds."
        ],
        "references": _NET_REF
    },
    {
        "slug": "net_03_communication_comprehension_ict",
        "title": "UGC NET Paper 1: Communication Models, Reading & ICT Fundamentals",
        "category": "ugc_net",
        "category_display": "UGC NET & SET",
        "subcategory": "Units III, IV & VIII",
        "exam_name": "UGC NET / SET Paper 1",
        "subject": "Communication & ICT",
        "topic": "Communication & Digital ICT",
        "difficulty": "Beginner",
        "description": "Master Linear vs Interactive vs Transactional communication models, Semantic/Psychological barriers, Synchronous vs Asynchronous EdTech, Memory Hierarchy, Binary/Hex conversions, and Digital Initiatives.",
        "prerequisites": "Computer literacy.",
        "syllabus_weightage": "Covers 3 major Paper 1 units (~15 questions / 30 marks total).",
        "diagram_nodes": ["Sender Encode", "Channel / Medium", "Semantic Noise", "Receiver Decode", "Feedback Loop"],
        "diagram_title": "Shannon-Weaver & Transactional Communication",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 88,
        "learning_objectives": [
            "Classify Verbal, Non-verbal (Kinesics/Proxemics/Chronemics/Paralanguage), and Grapevine communication.",
            "Sort Memory speeds fast-to-slow (Registers -> Cache -> RAM -> SSD -> Magnetic Tape).",
            "Distinguish Phishing, Ransomware, Spyware, HTTP vs HTTPS, and URL/Domain structure."
        ],
        "concepts": [
            {
                "heading": "Communication Semiotics & ICT Speed-Storage Hierarchy",
                "paragraphs": [
                    "Proxemics studies physical spatial distance in communication; Kinesics covers body movement/gestures; Chronemics studies time punctuality; Paralanguage examines tone/pitch/volume.",
                    "In ICT, 1 Byte = 8 bits; 1 KB/KiB ~ 1024 B -> MB -> GB -> TB -> PB. Registers inside the CPU sit fastest at sub-nanosecond latency, followed by L1/L2/L3 SRAM Cache, DRAM main memory, NVMe SSD, and Optical/Magnetic tape."
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Convert binary `110101` to decimal.", "solution": "32 + 16 + 0 + 4 + 0 + 1 = 53.", "answer": "53"}
        ],
        "common_mistakes": [
            "Placing DRAM faster than CPU SRAM Cache—SRAM Cache is strictly faster and more expensive per bit than DRAM!"
        ],
        "shortcuts_tips": [
            "Semantic barriers stem from jargon, ambiguous homonyms, and poor translation; Psychological barriers stem from prejudice/inattention."
        ],
        "practice_questions": [
            {"question": "Study of body language, facial expressions, and gestures in non-verbal communication is:", "options": ["Proxemics", "Kinesics", "Chronemics", "Haptics"], "answer": "Kinesics", "explanation": "Kinesics covers bodily gestures and facial posture."},
            {"question": "Which computer memory has the LOWEST access latency?", "options": ["CPU Registers", "DRAM Main Memory", "L3 Cache", "NVMe SSD"], "answer": "CPU Registers", "explanation": "CPU internal registers execute within single clock cycle."}
        ],
        "revision_summary": [
            "Proxemics=space, Kinesics=body, Chronemics=time, Paralanguage=voice quality.",
            "Memory speed: Registers > Cache > RAM > SSD > HDD."
        ],
        "references": _NET_REF
    },
    {
        "slug": "net_04_logical_indian_logic_pramanas",
        "title": "UGC NET Paper 1: Mathematical Reasoning, Square of Opposition & Indian Logic",
        "category": "ugc_net",
        "category_display": "UGC NET & SET",
        "subcategory": "Units V & VI: Logic",
        "exam_name": "UGC NET / SET Paper 1",
        "subject": "Logical & Indian Logic",
        "topic": "Square of Opposition & Pramanas",
        "difficulty": "Hard",
        "description": "Master Classical Aristotelian Square of Opposition (Contradictory, Contrary, Subcontrary, Subalternation), Mood/Figure Syllogisms, and Nyaya Pramanas (Pratyaksha, Anumana, Upamana, Shabda, Arthapatti, Anupalabdhi) & Hetvabhasa fallacies.",
        "prerequisites": "Categorical propositions (A, E, I, O).",
        "syllabus_weightage": "10+ questions across Units V & VI; Indian Logic appears in every single shift!",
        "diagram_nodes": ["A (All) <-> E (No): Contrary", "I <-> O: Subcontrary", "A<->O / E<->I: Contradictory", "Vyapti Relation", "Hetvabhasa Check"],
        "diagram_title": "Aristotelian Square & Nyaya Inference Pillars",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 89,
        "learning_objectives": [
            "Solve 'If All S are P is False, what follows?' immediately via the Square of Opposition.",
            "Distinguish all 6 Nyaya/Mimamsa Pramanas (including Arthapatti postulation & Anupalabdhi non-perception).",
            "Identify Hetu (middle term/reason), Paksha (minor term), Sadhya (major term) & Hetvabhasa fallacies."
        ],
        "concepts": [
            {
                "heading": "Aristotelian Square of Opposition & Six Pramanas",
                "paragraphs": [
                    "Across A ('All S are P'), E ('No S are P'), I ('Some S are P'), and O ('Some S are not P'): Contrary (A-E) cannot BOTH be True (can both be False). Subcontrary (I-O) cannot BOTH be False (can both be True). Contradictories (A-O and E-I) ALWAYS hold strictly opposite truth values. Subalternation flows Truth DOWN (A->I, E->O) and Falsity UP (I->A, O->E)!",
                    "In Nyaya philosophy ('Hill has fire because it has smoke'), Hill = Paksha (Subject), Fire = Sadhya (Predicate to prove), Smoke = Hetu (Reason), and 'Wherever smoke, there fire' = Vyapti (invariable concomitance)."
                ],
                "table": {
                    "headers": ["Pramana", "Source of Valid Knowledge", "Classic UGC NET Example"],
                    "rows": [
                        ["Pratyaksha", "Direct sensory perception", "Seeing smoke directly with eyes"],
                        ["Anumana", "Inference via invariable Vyapti", "Inferring fire on hill upon seeing smoke"],
                        ["Upamana", "Comparison / Analogy", "Recognizing a wild cow (gavaya) resembles domestic cow"],
                        ["Shabda", "Verbal testimony of reliable authority", "Expert / authoritative text"],
                        ["Arthapatti", "Postulation / Presumption", "'Fat Devadatta never eats by day' -> must eat at night"],
                        ["Anupalabdhi", "Non-apprehension", "'There is no jar on the table because none is perceived'"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "If 'All tigers are mammals' (A) is TRUE, find truth values of E, I, and O.", "solution": "By Contrary, E ('No tigers are mammals') = FALSE; by Contradictory, O ('Some tigers are not mammals') = FALSE; by Subalternation downward, I ('Some tigers are mammals') = TRUE.", "answer": "E=False, I=True, O=False"}
        ],
        "common_mistakes": [
            "Moving Falsity downward in Subalternation (If A is False, I is UNDETERMINED—NOT necessarily false!)."
        ],
        "shortcuts_tips": [
            "Square of Opposition golden law: Truth goes DOWN (Universal->Particular); Falsity goes UP (Particular->Universal)."
        ],
        "practice_questions": [
            {"question": "'Devadatta is gaining weight despite fasting all day; therefore he eats at night' exemplifies which Pramana?", "options": ["Upamana", "Arthapatti", "Anupalabdhi", "Pratyaksha"], "answer": "Arthapatti", "explanation": "Postulation/Implication (Arthapatti) resolves apparent contradiction by assuming unseen nocturnal eating."},
            {"question": "Which proposition is the Contradictory of 'No birds are reptiles' (E)?", "options": ["All birds are reptiles (A)", "Some birds are reptiles (I)", "Some birds are not reptiles (O)", "All reptiles are birds"], "answer": "Some birds are reptiles (I)", "explanation": "E and I sit diagonally opposite as Contradictories."}
        ],
        "revision_summary": [
            "Square truth goes down; falsity goes up; diagonals (A-O, E-I) strictly flip truth.",
            "6 Pramanas: Pratyaksha, Anumana, Upamana, Shabda, Arthapatti, Anupalabdhi."
        ],
        "references": _NET_REF
    },
    {
        "slug": "net_05_higher_education_people_di",
        "title": "UGC NET Paper 1: Higher Education System, NEP 2020, Environment & DI",
        "category": "ugc_net",
        "category_display": "UGC NET & SET",
        "subcategory": "Units VII, IX & X",
        "exam_name": "UGC NET / SET Paper 1",
        "subject": "Higher Ed, Environment & DI",
        "topic": "Higher Education & Sustainability",
        "difficulty": "Intermediate",
        "description": "Master NEP 2020 5+3+3+4 & GER 50% by 2035, Ancient Indian Universities (Takshashila, Nalanda, Vikramashila), Environmental Protocols (Montreal/Kyoto/Paris/SDG 17), and DI percentage ratios.",
        "prerequisites": "Basic current policy & DI percentage arithmetic.",
        "syllabus_weightage": "Units VII, IX, and X total ~15 questions (30 marks) in Paper 1.",
        "diagram_nodes": ["Ancient Gurukul/Viharas", "NEP 2020 HECI/ABC", "Paris & Montreal Treaties", "17 UN SDGs (2030)", "DI Table Growth %"],
        "diagram_title": "Higher Education, Sustainability & DI Compendium",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 90,
        "learning_objectives": [
            "Distinguish international environmental treaties (Montreal Ozone vs Kyoto/Paris Climate vs Ramsar Wetlands vs ISA Solar).",
            "Summarize key NEP 2020 targets cleanly (Academic Bank of Credits, MERU, 50% Higher Ed GER by 2035).",
            "Extract percentage growth & CAGR shifts rapidly in Paper 1 Data Interpretation tables."
        ],
        "concepts": [
            {
                "heading": "NEP 2020 Highlights & Global Environmental Treaties",
                "paragraphs": [
                    "National Education Policy (NEP) 2020 restructures school education from 10+2 to 5+3+3+4 (Foundational, Preparatory, Middle, Secondary) and targets 50% Gross Enrolment Ratio (GER) in Higher Education by 2035 supported by flexible multi-entry/exit via Academic Bank of Credits (ABC).",
                    "Global environmental treaties pair cleanly: Montreal Protocol (1987 -> CFC ozone depletion), Kyoto Protocol (1997 -> binding GHG caps), Paris Agreement (2015 -> well below 2C warming / NDCs), and UN 17 Sustainable Development Goals (2015–2030)."
                ],
                "table": {
                    "headers": ["Treaty / Body", "Primary Focus", "Key Fact"],
                    "rows": [
                        ["Montreal Protocol", "Ozone-depleting substances (CFC/Halons)", "Expanded via Kigali Amendment (HFCs)"],
                        ["Paris Agreement", "Climate Change mitigation & NDCs", "Limit warming < 2 deg C (aim 1.5 deg C)"],
                        ["ISA (Intl Solar Alliance)", "Solar deployment (HQ: Gurugram, India)", "Co-launched India & France (COP21)"],
                        ["Nalanda / Takshashila", "Ancient Indian Centers of Higher Learning", "UNESCO Heritage / Historic monastic & secular scholarship"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Enrollment rose from 400 in 2024 to 520 in 2025. Find percentage increase.", "solution": "(520 - 400) / 400 * 100 = 120 / 400 * 100 = 30%.", "answer": "30%"}
        ],
        "common_mistakes": [
            "Linking Montreal Protocol to CO2 Global Warming instead of Stratospheric Ozone (CFCs)!"
        ],
        "shortcuts_tips": [
            "Remember 8 MDGs (2000-2015) evolved into 17 SDGs (2015-2030)."
        ],
        "practice_questions": [
            {"question": "Montreal Protocol primarily targets phasing out:", "options": ["Sulfur Dioxide", "Ozone-depleting CFCs", "Plastic microfibers", "Thermal plant ash"], "answer": "Ozone-depleting CFCs", "explanation": "Signed in 1987 to protect the stratospheric ozone layer."},
            {"question": "NEP 2020 targets raising Higher Education Gross Enrolment Ratio (GER) to 50% by year:", "options": ["2028", "2030", "2035", "2047"], "answer": "2035", "explanation": "NEP 2020 sets 50% GER target by 2035 (100% school GER by 2030)."}
        ],
        "revision_summary": [
            "Montreal = Ozone; Kyoto/Paris = Greenhouse Climate; Ramsar = Wetlands.",
            "NEP 2020: 5+3+3+4 school structure + ABC multi-entry/exit."
        ],
        "references": _NET_REF
    }
]
