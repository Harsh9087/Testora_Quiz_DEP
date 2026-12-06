"""CAT & MBA Entrance Study Notes (6 Complete Modules)."""

_REF = [
    "Official CAT Examination Portal (IIMs) - https://iimcat.ac.in (Verified 2026-12-05)",
    "Testora Quiz MBA Quantitative & Verbal Modules - https://testoraquiz.com",
]


NOTES = [
    {
        "slug": "cat_01_qa_arithmetic_algebra",
        "title": "CAT Quantitative Ability: Arithmetic, Inequalities, Logs & Quadratics",
        "category": "cat_mba",
        "category_display": "CAT & MBA Entrance",
        "subcategory": "CAT QA",
        "exam_name": "CAT, XAT, IIFT & SNAP",
        "subject": "Quantitative Ability",
        "topic": "Arithmetic & Algebra",
        "difficulty": "Hard",
        "description": "High-percentile CAT QA strategies covering weighted averages, AM >= GM optimization, wavy-curve polynomial inequalities, modulus equations, and logarithms.",
        "prerequisites": "High school algebra and percentages.",
        "syllabus_weightage": "~60-70% of CAT QA questions come directly from Arithmetic and Algebra.",
        "diagram_nodes": ["Classify TITA vs MCQ", "Check Arithmetic First", "AM >= GM Extremes", "Wavy-Curve Sign Chart", "Verify Boundary Equality"],
        "diagram_title": "CAT QA High-Yield Solver Workflow",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "CAT",
        "badge_color": "blue",
        "display_order": 58,
        "learning_objectives": [
            "Solve quadratic/cubic inequality intervals cleanly via Wavy-Curve critical points.",
            "Find exact min/max of positive sums via AM >= GM >= HM inequalities.",
            "Transform multi-base logarithms quickly with change-of-base identity."
        ],
        "concepts": [
            {
                "heading": "AM-GM Inequalities, Modulus & Logarithm Laws",
                "paragraphs": [
                    "For any n positive real numbers x1..xn, Arithmetic Mean >= Geometric Mean, with equality holding strictly when all terms are equal. Consequently, for fixed sum, product peaks when terms are equal; for fixed product, sum minimizes when terms are equal!",
                    "Logarithms satisfy log_b(a) = ln(a) / ln(b) and base-exponent power scaling: log_(b^k)(a^m) = (m/k)*log_b(a). Domain requires strictly positive argument (>0) and positive base != 1."
                ],
                "formulas": [
                    "AM >= GM: (x + y)/2 >= sqrt(x*y) for x, y > 0",
                    "|x - a| + |x - b| minimizes everywhere on closed segment [a, b] with value |b - a|",
                    "Vieta's Roots (ax^2 + bx + c = 0): Sum = -b/a, Product = c/a"
                ],
                "table": {
                    "headers": ["Algebraic Tool", "When to Apply", "Classic CAT Trap"],
                    "rows": [
                        ["AM >= GM", "Find min value of ax + b/x (x>0)", "Forgetting equality requires x > 0 strictly"],
                        ["Wavy Curve Method", "Factorized polynomial inequality (x-a)(x-b)^2 > 0", "Sign does NOT flip across even-power roots like (x-b)^2!"],
                        ["Logarithm Base Swap", "Equations like log_2(x) + log_x(8) = 4", "Dropping roots violating argument > 0 or base != 1"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Find minimum value of f(x) = 4x + 9/x for x > 0.", "solution": "By AM >= GM: (4x + 9/x)/2 >= sqrt(4x * 9/x) = sqrt(36) = 6 -> Min value = 12 (attained at 4x = 9/x -> x = 1.5).", "answer": "12"},
            {"problem": "Find minimum value of g(x) = |x - 2| + |x - 5| + |x - 9|.", "solution": "Sum of absolute distances minimizes at Median of {2, 5, 9} -> x = 5. Value = 3 + 0 + 4 = 7.", "answer": "7"}
        ],
        "common_mistakes": [
            "Flipping inequality sign across even-multiplicity factors `(x - 3)^2`.",
            "Cross-multiplying `(x+1)/(x-2) > 0` by `(x-2)` without knowing sign of `(x-2)`."
        ],
        "shortcuts_tips": [
            "Minimize Sum(|x - a_i|) across k points strictly at the Median coordinate!"
        ],
        "practice_questions": [
            {"question": "Minimum value of (a + 1/a) for real a > 0:", "options": ["1", "2", "4", "0"], "answer": "2", "explanation": "By AM >= GM, (a + 1/a)/2 >= sqrt(1) -> >= 2."},
            {"question": "Evaluate log_8(32):", "options": ["3/5", "5/3", "4", "8/5"], "answer": "5/3", "explanation": "log_(2^3)(2^5) = 5/3."},
            {"question": "Minimum value of |x - 1| + |x - 7| for all real x:", "options": ["0", "6", "8", "1"], "answer": "6", "explanation": "Distance sum minimizes across segment [1, 7] at length 7 - 1 = 6."}
        ],
        "revision_summary": [
            "AM >= GM solves positive extrema cleanly.",
            "Sum of |x - a_i| minimizes at the Median."
        ],
        "references": _REF
    },
    {
        "slug": "cat_02_qa_geometry_mensuration_modern",
        "title": "CAT Quantitative Ability: Geometry, Triangles, Circles, Mensuration & Functions",
        "category": "cat_mba",
        "category_display": "CAT & MBA Entrance",
        "subcategory": "CAT Geometry",
        "exam_name": "CAT, XAT & SNAP",
        "subject": "Geometry & Modern Math",
        "topic": "Triangles, Circles & Mensuration",
        "difficulty": "Hard",
        "description": "Synthesize similarity, Angle Bisector, Stewart/Apollonius median theorems, cyclic quadrilaterals, tangent-secant power of a point, 3D cones/frustums, and functional equations.",
        "prerequisites": "Euclidean postulates and coordinate slopes.",
        "syllabus_weightage": "20-25% of CAT QA test items involve Geometry/Coordinate/Modern Math.",
        "diagram_nodes": ["Mark Known Angles", "Check Similarity Ratios", "Apply Circle Power", "Check Inradius/Circumradius", "Compute Metric Exact"],
        "diagram_title": "CAT Geometry Theorem Selection Guide",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 59,
        "learning_objectives": [
            "Relate area, inradius (r = Delta/s), and circumradius (R = abc/(4*Delta)) cleanly.",
            "Apply Tangent-Secant Power (PT^2 = PA*PB) & Alternate Segment Theorem in circles.",
            "Handle 3D cut-cone frustums and melting-recasting volume conservation."
        ],
        "concepts": [
            {
                "heading": "High-Yield Triangle & Circle Identities",
                "paragraphs": [
                    "For similar triangles with side ratio k, Perimeters scale by k while Areas scale strictly by k^2. Triangle inequality constrains every side c strictly between |a - b| < c < a + b; checking obtuse angle triggers c^2 > a^2 + b^2.",
                    "In a cyclic quadrilateral, opposite angles sum to 180 deg and Ptolemy's theorem gives AC * BD = AB * CD + BC * AD."
                ],
                "formulas": [
                    "Triangle Area = r * s = abc / (4R) = 0.5 * a * b * sin(C)",
                    "Right Triangle: Inradius r = (a + b - c) / 2; Circumradius R = c / 2",
                    "Equilateral Triangle (side a): Height = (sqrt(3)/2)a; r = a/(2*sqrt(3)); R = a/sqrt(3)"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Find inradius and circumradius of a right triangle with legs 6 and 8.", "solution": "Hypotenuse = 10. R = 10/2 = 5; r = (6 + 8 - 10)/2 = 2.", "answer": "r = 2, R = 5"}
        ],
        "common_mistakes": [
            "Scaling volume/area linearly by k instead of k^2 (area) and k^3 (volume)."
        ],
        "shortcuts_tips": [
            "Joining midpoints of all 3 sides creates a medial triangle with 1/4th the area!"
        ],
        "practice_questions": [
            {"question": "Right triangle sides are 5, 12, 13. Its circumradius R is:", "options": ["2", "5", "6.5", "13"], "answer": "6.5", "explanation": "Circumcenter sits at midpoint of hypotenuse -> R = 13/2 = 6.5."},
            {"question": "Tangent length from external point P to circle with secant PA=4, PB=9:", "options": ["6", "5", "13", "36"], "answer": "6", "explanation": "PT^2 = PA * PB = 4 * 9 = 36 -> PT = 6."}
        ],
        "revision_summary": [
            "Right triangle: R = hyp/2; r = (a+b-c)/2.",
            "Power of external point: PT^2 = PA * PB."
        ],
        "references": _REF
    },
    {
        "slug": "cat_03_varc_reading_para_summary",
        "title": "CAT VARC: Inference-Heavy Reading Comprehension, Para Summary & Odd-One-Out",
        "category": "cat_mba",
        "category_display": "CAT & MBA Entrance",
        "subcategory": "CAT VARC",
        "exam_name": "CAT & XAT",
        "subject": "Verbal Ability & RC",
        "topic": "VARC Mastery",
        "difficulty": "Hard",
        "description": "Master CAT's philosophy, sociology, economics & science passages, EXCEPT/Author-Agree questions, concise Para Summary distillation, and TITA Odd-Sentence-Out elimination.",
        "prerequisites": "Reading stamina and strong critical inference.",
        "syllabus_weightage": "VARC constitutes 1/3rd of total CAT percentile score (24 questions in 40 mins).",
        "diagram_nodes": ["Paragraph Role Tag", "Track Author Claim", "Test Counterexamples", "Para Summary Essence", "Spot Out-of-Thread Sentence"],
        "diagram_title": "CAT VARC 40-Minute Accuracy Engine",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "CAT",
        "badge_color": "purple",
        "display_order": 60,
        "learning_objectives": [
            "Solve 'All of the following are true EXCEPT' by locating three verified statements quickly.",
            "Distill 120-word abstract paragraphs into exact 1-sentence summaries covering subject, contrast & scope.",
            "Spot Odd-Sentence-Out in 4-sentence groups cleanly without misreading thematic neighbors."
        ],
        "concepts": [
            {
                "heading": "CAT VARC Question Archetypes & TITA Precision",
                "paragraphs": [
                    "Unlike clerical grammar exams, CAT VARC tests dense argumentative comprehension. Always tag whether a view belongs to the AUTHOR or a CITED CRITIC—one classic CAT trap attributes the critic's discarded premise to the author!",
                    "In Para Summary, reject options that are too narrow (only an example), introduce a subtle distortion, or omit a key 'although/yet' qualification."
                ]
            }
        ],
        "solved_examples": [
            {"problem": "What separates Odd-Sentence-Out from other 3 sentences in CAT?", "solution": "Three sentences cohere sequentially into ONE unified 3-sentence micro-paragraph sharing subject & tense link; the odd sentence breaks logical continuity or shifts scope outside.", "answer": "Form the 3-sentence linked paragraph first; the leftover sentence is Odd-One-Out."}
        ],
        "common_mistakes": [
            "Picking an Odd Sentence merely because its keywords look different even though all 4 discuss the topic—check narrative sequencing!"
        ],
        "shortcuts_tips": [
            "Zero negative marking on TITA questions (Para Jumbles, Para Summary/In-Context Insert, Odd-One-Out) -> NEVER leave TITA blank!"
        ],
        "practice_questions": [
            {"question": "When an author writes 'Smith insists inflation drives wage growth; empirical history points the opposite way', Smith's claim serves as:", "options": ["Author's final conclusion", "Counter-position challenged by author", "Unrelated anecdote", "Definition"], "answer": "Counter-position challenged by author", "explanation": "'empirical history points the opposite way' refutes Smith."}
        ],
        "revision_summary": [
            "Form mandatory 3-sentence coherent cluster to isolate Odd Sentence.",
            "Track who holds each viewpoint inside dense multi-scholar passages."
        ],
        "references": _REF
    },
    {
        "slug": "cat_04_dilr_sets_games_scheduling",
        "title": "CAT DILR: Multi-Dimensional Grids, Games-Tournaments & Venn Optimization",
        "category": "cat_mba",
        "category_display": "CAT & MBA Entrance",
        "subcategory": "CAT DILR",
        "exam_name": "CAT, XAT & IIFT",
        "subject": "DI & Logical Reasoning",
        "topic": "DILR Strategy",
        "difficulty": "Hard",
        "description": "Learn CAT DILR set selection triage (first 4 minutes), knockout & round-robin tournament seeding tables, maxima/minima 3-4 set Venn puzzles, and network routing graphs.",
        "prerequisites": "Percentages and tabular casework.",
        "syllabus_weightage": "Selecting the right 2-3 solvable sets out of 4-5 delivers 99+ percentile in CAT DILR.",
        "diagram_nodes": ["4-Min Set Scan", "Rank Set Solvability", "Build Master Table", "Propagate Extreme Bounds", "Lock 100% Certainty"],
        "diagram_title": "CAT DILR Set Selection & Solve Workflow",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "PREMIUM",
        "badge_color": "purple",
        "display_order": 61,
        "learning_objectives": [
            "Evaluate DILR sets in 60 seconds each to avoid 15-minute sunk-cost trap sets.",
            "Solve knockout match rounds (`n - 1` matches to crown 1 champion) and upset tables cleanly.",
            "Maximize & minimize intersections in 3-set and 4-set Venn optimization questions."
        ],
        "concepts": [
            {
                "heading": "Knockout Brackets & Venn Maxima/Minima Identities",
                "paragraphs": [
                    "In a standard single-elimination tournament of N teams (e.g., 64 or 16 teams), Round 1 pairs (Seed 1 vs Seed N), (Seed 2 vs Seed N-1)... Always sum of paired seeds equals (N + 1) unless an upset happens! An upset occurs whenever a higher seed number defeats a lower seed number.",
                    "In 3-set Venn optimization given exact counts A, B, C out of Total T without 'none': `Sum(Exactly_1) + 2*Sum(Exactly_2) + 3*(All_3) = A + B + C`, and `Exactly_1 + Exactly_2 + All_3 <= T`."
                ],
                "formulas": [
                    "Elimination tournament of N teams requires strictly N - 1 matches to decide 1 winner",
                    "Round-Robin league among N teams requires N*(N-1)/2 matches"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "64 players play knockout tennis. Seed 1 vs 64 in R1. If NO upsets happen anywhere, whom does Seed 1 meet in Quarterfinals (R4)?", "solution": "Sum pairs: R1 (1+64=65), R2 (1+32=33), R3 (1+16=17), QF/R4 (1+8=9 -> Seed 8!).", "answer": "Seed 8"}
        ],
        "common_mistakes": [
            "Refusing to abandon a tangled DILR set after 10 minutes with zero progress."
        ],
        "shortcuts_tips": [
            "Every time a higher seed gets knocked out by lower seed U, substitute U straight into the loser's bracket slot!"
        ],
        "practice_questions": [
            {"question": "Total matches played in a single round-robin league of 10 teams:", "options": ["45", "90", "50", "40"], "answer": "45", "explanation": "10C2 = 10*9/2 = 45 matches."},
            {"question": "Minimum matches to crown a champion among 128 knockout players:", "options": ["127", "128", "64", "63"], "answer": "127", "explanation": "Each match eliminates exactly 1 player -> 128 - 1 = 127 eliminations needed."}
        ],
        "revision_summary": [
            "Knockout matches = N - 1; Round-Robin = N(N-1)/2.",
            "Write exact conservation equation A+B+C = x + 2y + 3z on 3-set Venn puzzles."
        ],
        "references": _REF
    },
    {
        "slug": "cat_05_xat_snap_nmat_strategy",
        "title": "XAT Decision Making, SNAP Speed Drills & NMAT Adaptive Strategy",
        "category": "cat_mba",
        "category_display": "CAT & MBA Entrance",
        "subcategory": "Non-CAT MBA Exams",
        "exam_name": "XAT (XLRI), SNAP (Symbiosis) & NMAT (NMIMS)",
        "subject": "MBA Strategy & Decision Making",
        "topic": "XAT, SNAP & NMAT",
        "difficulty": "Intermediate",
        "description": "Master XAT Decision Making ethics & stakeholder balancing, SNAP 60-minute ultra-fast attempt strategy, and NMAT section-adaptive pacing rules.",
        "prerequisites": "CAT foundational quant/verbal readiness.",
        "syllabus_weightage": "Direct score maker across XLRI XAT Decision Making (~21 questions) and Symbiosis/NMIMS.",
        "diagram_nodes": ["Identify Dilemma", "Check Ethical Compliance", "Protect Long-Term Trust", "Reject Extreme Bias", "Choose Practical Middle"],
        "diagram_title": "XAT Decision Making Ethical Matrix",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 62,
        "learning_objectives": [
            "Score consistently high on XAT Decision Making by eliminating unethical, illegal, evasive, or extreme choices.",
            "Adapt speed strategy for SNAP (60 questions / 60 mins, NO sectional cutoffs, 0.25 neg).",
            "Optimize NMAT adaptive question submission (mandatory forward-only lock, zero unattempted penalties)."
        ],
        "concepts": [
            {
                "heading": "XAT Decision Making Principles vs SNAP/NMAT Mechanics",
                "paragraphs": [
                    "XAT Decision Making tests managerial judgment across workplace ethics, business feasibility, and stakeholder empathy. Eliminate choices that: (a) bypass law/company policy, (b) sacrifice customer safety for short-term profit, (c) evade responsibility by firing/quitting blindly, or (d) introduce ungrounded emotional bias.",
                    "NMAT is adaptive and strictly forward-only without negative marking—answer accurately early cleanly and ensure every question in the section is submitted before timer expiry!"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "A loyal supplier delivers slightly delayed raw materials due to floods, risking your contract SLA. What best reflects XAT managerial balance?", "solution": "Communicate transparently with client proactively for timeline adjustment while arranging backup partial supply—balancing honesty, partnership, and business continuity.", "answer": "Proactive transparent communication + backup sourcing plan"}
        ],
        "common_mistakes": [
            "Leaving questions blank in NMAT despite heavy score penalties for unattempted questions."
        ],
        "shortcuts_tips": [
            "In XAT, leaving more than ~8 total unattempted questions triggers small -0.10 per extra unattempted question—check official yearly bulletin!"
        ],
        "practice_questions": [
            {"question": "In XAT Decision Making, which option is almost always WRONG?", "options": ["Balanced policy review", "Illegal cover-up to protect short-term quarterly profit", "Transparent stakeholder communication", "Pilot testing before rollout"], "answer": "Illegal cover-up to protect short-term quarterly profit", "explanation": "Ethical/legal non-compliance is systematically rejected by XAT keys."}
        ],
        "revision_summary": [
            "Ethical + Fair + Business-Sustainable wins XAT DM.",
            "Verify live NMAT/SNAP/XAT exam rules per cycle."
        ],
        "references": _REF
    },
    {
        "slug": "cat_06_cmat_mat_mba_gdpi",
        "title": "CMAT, MAT & MBA GD-PI (Group Discussion & Personal Interview) Playbook",
        "category": "cat_mba",
        "category_display": "CAT & MBA Entrance",
        "subcategory": "GD-PI & General Management",
        "exam_name": "CMAT, MAT, IIM/XLRI Interviews",
        "subject": "MBA Interviews & GA",
        "topic": "CMAT, MAT & GD-PI",
        "difficulty": "Beginner",
        "description": "Crack IIM/Tier-1 MBA WAT (Written Ability Test), Group Discussions (PESTEL framework), Why MBA & Academic/Work-Ex deep-dive interviews.",
        "prerequisites": "Clear self-reflection on career arc.",
        "syllabus_weightage": "Final PI/WAT carries 30-50% composite merit weightage at top B-schools!",
        "diagram_nodes": ["Why MBA Clarity", "PESTEL GD Structure", "20-Min WAT Essay", "Quant/Current Affairs", "Follow-Up Courtesy"],
        "diagram_title": "MBA Final Admission Conversion Funnel",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 63,
        "learning_objectives": [
            "Frame a coherent Career Story answering 'Why MBA, Why Now, Why This B-School?' cleanly.",
            "Structure abstract & current-affairs GD contributions using PESTEL (Political, Economic, Social, Tech, Environmental, Legal).",
            "Write focused 250-word WAT essays in 15-20 minutes cleanly."
        ],
        "concepts": [
            {
                "heading": "GD-PI Pillars: WAT, GD Etiquette & Hygiene Questions",
                "paragraphs": [
                    "In a Group Discussion, shouting over peers earns instant penalties; crisp 25-second entries synthesizing prior speakers' points and introducing fresh PESTEL dimensions score highest.",
                    "Personal interviews probe three areas relentlessly: (1) Your undergraduate subjects (even for work-ex engineers!), (2) Measurable impact at your job/internships, and (3) Genuine current business/economic awareness."
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Structure a 20-second opening when given GD topic 'AI Automation vs Employment'.", "solution": "Define scope objectively -> argue AI shifts tasks rather than strictly erasing net jobs when accompanied by reskilling -> invite concrete industry examples.", "answer": "Balanced multi-stakeholder framing"}
        ],
        "common_mistakes": [
            "Failing to revise 2 favorite undergraduate subjects before IIM interviews."
        ],
        "shortcuts_tips": [
            "Maintain a crisp 2-page current affairs log tracking Repo Rate, GDP trends, and 3 major industry shifts."
        ],
        "practice_questions": [
            {"question": "In PESTEL framework for MBA Group Discussions, 'E' stands for:", "options": ["Engineering & Ethics", "Economic & Environmental", "Executive & External", "Employment only"], "answer": "Economic & Environmental", "explanation": "Political, Economic, Social, Technological, Environmental, Legal."}
        ],
        "revision_summary": [
            "Revise 2 undergrad subjects thoroughly before PI.",
            "Use PESTEL to avoid blanking out on unfamiliar GD topics."
        ],
        "references": _REF
    }
]
