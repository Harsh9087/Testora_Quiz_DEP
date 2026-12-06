"""Government & Competitive Examinations Study Notes (10 Complete Modules)."""

_GOV_NOTE = (
    "Verification Notice: Exam patterns & statutory basics reflect public information on official portals "
    "(upsc.gov.in, mpsc.gov.in, ssc.gov.in, ibps.in) verified on 2026-12-05. Always confirm current-year "
    "official notifications before applying."
)


def _gov_module(
    slug: str,
    order: int,
    exam: str,
    title: str,
    subcat: str,
    url: str,
    desc: str,
    concepts: list,
    solved: list,
    questions: list,
    difficulty: str = "Intermediate",
):
    return {
        "slug": slug,
        "title": title,
        "category": "govt_exams",
        "category_display": "Government & Competitive Exams",
        "subcategory": subcat,
        "exam_name": exam,
        "subject": subcat,
        "topic": title,
        "difficulty": difficulty,
        "description": desc,
        "prerequisites": "General awareness, basic numeracy, and reading stamina.",
        "syllabus_weightage": f"Aligned with {exam} Tier/Stage syllabus frameworks (Verified 2026-12-05).",
        "diagram_nodes": ["Official Notification", "Prelims Screening", "Core Mains / Tier II", "Accuracy Over Guessing", "Final Merit / DV"],
        "diagram_title": f"{exam} Structured Selection & Study Architecture",
        "editorial_note": _GOV_NOTE,
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "VERIFIED 2026",
        "badge_color": "blue",
        "display_order": order,
        "learning_objectives": [
            f"Align preparation directly with official {exam} syllabi and marking schemes.",
            "Eliminate common negative-marking traps across GS, Aptitude, Reasoning, and English.",
            "Apply factual anchor tables and worked speed examples during exam practice."
        ],
        "concepts": concepts,
        "solved_examples": solved,
        "common_mistakes": [
            f"Using outdated unofficial exam pattern rumors instead of verifying {url}.",
            "Wild guessing across -0.25 or -0.33 negative marking sections."
        ],
        "shortcuts_tips": [
            "Maintain concise one-page revision sheets paired with timed previous-year practice."
        ],
        "practice_questions": questions,
        "revision_summary": [
            f"Primary Official Authority Portal: {url} (Verified 2026-12-05).",
            "Accuracy + selective skipping beats blind speed under negative marking."
        ],
        "references": [
            f"{exam} Official Portal - {url} (Verified 2026-12-05)",
            "Testora Quiz Public Service & Competitive Track - https://testoraquiz.com"
        ],
    }


NOTES = [
    _gov_module(
        slug="gov_01_upsc_cse_prelims_csat",
        order=91,
        exam="UPSC Civil Services (CSE)",
        title="UPSC CSE Prelims Strategy: GS Paper I, CSAT Qualifying Plan & Answer Elimination",
        subcat="UPSC Prelims & CSAT",
        url="https://www.upsc.gov.in",
        desc="Complete roadmap for UPSC Prelims Paper I (200 marks, 1/3 neg) and CSAT Paper II (33% qualifying = 66/200) covering reading comprehension, numeracy, and multi-statement elimination.",
        concepts=[
            {
                "heading": "UPSC Prelims Twin-Paper Architecture & CSAT Qualification",
                "paragraphs": [
                    "UPSC CSE Prelims comprises two 2-hour objective papers: General Studies Paper I (100 Qs, 200 Marks, -1/3 negative marking — determines Mains cutoff!) and CSAT Paper II (80 Qs, 200 Marks, strictly 33% = 66+ marks qualifying).",
                    "Modern UPSC Prelims incorporates 'Only 1 pair / Only 2 pairs / All 3' formats demanding deeper conceptual elimination rather than single-option pair elimination."
                ],
                "table": {
                    "headers": ["Subject Pillar", "Core NCERT / Primary Anchor", "Focus Strategy"],
                    "rows": [
                        ["Polity & Constitution", "Laxmikanth + NCERT Polity + Bare Articles", "Parliament, Rights, Federalism, Bodies"],
                        ["Economy", "NCERT Macroeconomics + Budget/Economic Survey", "Monetary policy (RBI), Fiscal deficits, BoP"],
                        ["Environment & Geography", "NCERT 11-12 Geog + Protected Areas", "Maps, Species, Treaties, Monsoon"],
                        ["CSAT Numeracy & RC", "Number System, P&C, Percentages, Logical Inference", "Secure 90+ comfortable buffer above 66 cutoff"]
                    ]
                }
            }
        ],
        solved=[
            {"problem": "CSAT Question: Find remainder when 2^100 is divided by 7.", "solution": "2^3 = 8 equiv 1 (mod 7). 2^100 = (2^3)^33 * 2 equiv 1 * 2 = 2 (mod 7).", "answer": "2"}
        ],
        questions=[
            {"question": "Minimum qualifying percentage required in UPSC CSE Prelims Paper II (CSAT):", "options": ["25%", "33% (66/200)", "40%", "50%"], "answer": "33% (66/200)", "explanation": "CSAT is strictly qualifying at 33% marks; Paper I decides merit cutoff."},
            {"question": "Negative marking deduction per wrong answer in UPSC Prelims GS Paper I:", "options": ["1/4th (0.25)", "1/3rd (0.66 marks)", "1/2", "No negative"], "answer": "1/3rd (0.66 marks)", "explanation": "Each 2-mark question penalizes one-third (-0.66) for incorrect choices."}
        ],
        difficulty="Hard"
    ),
    _gov_module(
        slug="gov_02_upsc_mpsc_indian_polity",
        order=92,
        exam="UPSC & MPSC",
        title="Indian Polity & Constitution: Fundamental Rights, Parliament, Judiciary & Amendments",
        subcat="Polity & Governance",
        url="https://www.upsc.gov.in",
        desc="Master Preamble keywords, Fundamental Rights (Articles 12-35) vs DPSP vs Fundamental Duties, 5 Judicial Writs, Money Bill (Art 110) vs Financial Bill, Emergency Provisions, and 73rd/74th Amendments.",
        concepts=[
            {
                "heading": "Constitutional Architecture: Rights, Writs & Federalism",
                "paragraphs": [
                    "Under Article 32 (Supreme Court — 'Heart and Soul of Constitution') and Article 226 (High Courts), citizens enforce Fundamental Rights through five Writs: Habeas Corpus (produce body), Mandamus (public duty command), Prohibition (stay lower court), Certiorari (quash lower order), and Quo Warranto (verify public office authority).",
                    "Money Bills (Article 110) require prior Presidential recommendation, introduce strictly in Lok Sabha, Rajya Sabha can hold for max 14 days without amending power, and Joint Sitting does NOT apply."
                ],
                "table": {
                    "headers": ["Constitutional Feature", "Article / Amendment", "Verified Key Fact"],
                    "rows": [
                        ["Right to Constitutional Remedies", "Article 32 (SC) / Art 226 (HC)", "Art 226 covers Legal Rights too (wider than Art 32)"],
                        ["Fundamental Duties (11)", "Part IV-A, Art 51A", "42nd Amendment (1976, Swaran Singh) + 86th (2002)"],
                        ["Right to Education (6-14 yrs)", "Article 21A", "Added via 86th Constitutional Amendment Act, 2002"],
                        ["Panchayati Raj / Municipalities", "73rd & 74th Amendments (1992)", "11th & 12th Schedules respectively"]
                    ]
                }
            }
        ],
        solved=[
            {"problem": "Which Constitutional Amendment lowered India's voting age from 21 to 18?", "solution": "61st Constitutional Amendment Act (1988/enforced 1989) amended Article 326.", "answer": "61st Constitutional Amendment"}
        ],
        questions=[
            {"question": "Which Writ is issued directly to check unauthorized holding of a public office?", "options": ["Habeas Corpus", "Mandamus", "Quo Warranto", "Prohibition"], "answer": "Quo Warranto", "explanation": "Quo Warranto literally asks 'By what authority/warrant?' against usurpation of public office."},
            {"question": "Rajya Sabha can detain a Money Bill (Article 110) passed by Lok Sabha for a maximum period of:", "options": ["14 days", "30 days", "6 months", "3 months"], "answer": "14 days", "explanation": "Deemed passed after 14 days if not returned with recommendations."}
        ],
        difficulty="Intermediate"
    ),
    _gov_module(
        slug="gov_03_upsc_mpsc_indian_economy",
        order=93,
        exam="UPSC, MPSC & RBI/Banking",
        title="Indian Economy & Fiscal Policy: GDP Metrics, Monetary Policy, Inflation & Budget",
        subcat="Economy & Finance",
        url="https://www.upsc.gov.in",
        desc="Master GDP (Factor Cost vs Market Price, Real vs Nominal), RBI Monetary Policy tools (Repo, Reverse Repo, SDF, CRR, SLR, OMO), CPI vs WPI inflation, Fiscal Deficit, and Balance of Payments.",
        concepts=[
            {
                "heading": "RBI Monetary Instruments & Fiscal Deficit Equations",
                "paragraphs": [
                    "Repo Rate is the rate at which the RBI lends short-term liquidity to commercial banks against government securities; raising Repo makes borrowing costlier, curbing demand-pull inflation. Cash Reserve Ratio (CRR) holds zero-interest cash strictly with RBI, whereas Statutory Liquidity Ratio (SLR) holds liquid assets (Cash/Gold/G-Secs) with banks themselves.",
                    "Revenue Deficit excludes capital creation (`Revenue Exp - Revenue Receipts`); Fiscal Deficit captures total net borrowing requirement excluding borrowings (`Total Exp - Total Non-Debt Receipts`); Primary Deficit equals `Fiscal Deficit - Interest Payments`."
                ],
                "table": {
                    "headers": ["Metric / Tool", "Tightening (Anti-Inflation) Action", "Effect on Liquidity"],
                    "rows": [
                        ["Repo / SDF Rate", "Increase rate", "Drains liquidity; slows credit growth"],
                        ["CRR / SLR", "Raise reserve %", "Locks away bank lendable funds"],
                        ["Open Market Ops (OMO)", "RBI SELLS G-Secs to market", "Absorbs rupee liquidity cleanly"],
                        ["GDP Market Price", "GVA at Basic Prices + Net Product Taxes", "Real GDP adjusts for Base-Year inflation"]
                    ]
                }
            }
        ],
        solved=[
            {"problem": "Given Fiscal Deficit = Rs 15 Lakh Cr and Interest Payments = Rs 9 Lakh Cr, find Primary Deficit.", "solution": "Primary Deficit = Fiscal Deficit - Interest Payments = 15 - 9 = Rs 6 Lakh Cr.", "answer": "Rs 6 Lakh Crore"}
        ],
        questions=[
            {"question": "Primary Deficit equals Fiscal Deficit minus:", "options": ["Capital Expenditure", "Interest Payments", "Tax Revenue", "Subsidies"], "answer": "Interest Payments", "explanation": "Primary Deficit reflects current-year fiscal borrowing excluding legacy debt servicing."},
            {"question": "To absorb excess liquidity from Indian banking markets, RBI performs Open Market Operations (OMO) by:", "options": ["Buying Government Securities", "Selling Government Securities", "Cutting CRR to zero", "Printing currency"], "answer": "Selling Government Securities", "explanation": "Selling G-Secs pulls cash from banks back into RBI."}
        ]
    ),
    _gov_module(
        slug="gov_04_mpsc_rajyaseva_combined",
        order=94,
        exam="MPSC (Maharashtra PSC)",
        title="MPSC Rajyaseva & Group B/C (PSI-STI-ASO) Exam Strategy & Maharashtra Core",
        subcat="MPSC State Services",
        url="https://mpsc.gov.in",
        desc="Focused MPSC guide covering updated Rajyaseva UPSC-aligned structure, Combined Group B/C Prelims & Mains syllabi, Maharashtra Geography/Social Reformers, and Panchayat Raj.",
        concepts=[
            {
                "heading": "MPSC Examination Structure & Maharashtra Core Pillars",
                "paragraphs": [
                    "MPSC conducts both State Services (Rajyaseva — adopting descriptive UPSC-aligned Mains scheme per official MPSC announcements at mpsc.gov.in) and Maharashtra Non-Gazetted Group B & C Combined Exams (PSI, STI, ASO, Clerk-Typist).",
                    "Anchor preparation deeply in Balbharti Maharashtra State Board textbooks (Geography rivers Sahyadri/Godavari/Krishna/Tapi, Social Reformers Phule/Ambedkar/Shahu Maharaj/Karve) alongside central NCERT Polity & Economy."
                ]
            }
        ],
        solved=[
            {"problem": "Which river system originates near Trimbakeshwar in Nashik District, Maharashtra?", "solution": "The Godavari River ('Dakshin Ganga') rises at Brahmagiri Hills, Trimbakeshwar, flowing eastward across Maharashtra into Telangana & Andhra Pradesh.", "answer": "Godavari River"}
        ],
        questions=[
            {"question": "Who founded the Satyashodhak Samaj in Pune in 1873?", "options": ["Mahatma Jyotirao Phule", "Gopal Krishna Gokhale", "Maharshi Dhondo Keshav Karve", "Rajarshi Shahu Maharaj"], "answer": "Mahatma Jyotirao Phule", "explanation": "Jyotirao Phule founded Satyashodhak Samaj (1873) championing social equality & education."}
        ]
    ),
    _gov_module(
        slug="gov_05_ssc_cgl_chsl_quant_reasoning",
        order=95,
        exam="SSC CGL & SSC CHSL",
        title="SSC CGL & CHSL Tier I/II: Advanced Math (Trigo, Geometry, Mensuration) & Reasoning",
        subcat="SSC Quantitative & Reasoning",
        url="https://ssc.gov.in",
        desc="Master high-speed SSC Trigonometry identities (`sec^2 - tan^2 = 1`), Algebraic reciprocals (`x + 1/x`), Circle/Triangle theorem shortcuts, and Non-verbal Mirror/Dice reasoning.",
        concepts=[
            {
                "heading": "SSC Reciprocal Algebra & Trigonometry Rapid Identities",
                "paragraphs": [
                    "SSC Tier I & II heavily reward algebraic value-putting (choosing simple theta = 0/45 deg avoiding 0/0 division!) and instant reciprocal power jumps: if `x + 1/x = k`, then `x^2 + 1/x^2 = k^2 - 2` and `x^3 + 1/x^3 = k^3 - 3k`!",
                    "Standard opposite faces on an unfolded 6-face dice skip one square in straight lines; two opposite faces NEVER share an edge on a folded 3D view."
                ],
                "formulas": [
                    "If x + 1/x = k => x^2 + 1/x^2 = k^2 - 2;  x^3 + 1/x^3 = k^3 - 3k",
                    "If a*sin(theta) + b*cos(theta) = c => a*cos(theta) - b*sin(theta) = +/-sqrt(a^2 + b^2 - c^2)"
                ]
            }
        ],
        solved=[
            {"problem": "If x + 1/x = 5, compute x^3 + 1/x^3.", "solution": "k^3 - 3k = 5^3 - 3*5 = 125 - 15 = 110.", "answer": "110"}
        ],
        questions=[
            {"question": "If x + 1/x = 4, find x^2 + 1/x^2:", "options": ["14", "16", "18", "12"], "answer": "14", "explanation": "4^2 - 2 = 16 - 2 = 14."},
            {"question": "Exact value of (sin^2 35 deg + sin^2 55 deg):", "options": ["0", "1", "2", "0.5"], "answer": "1", "explanation": "sin(55) = cos(35) -> sin^2(35) + cos^2(35) = 1."}
        ]
    ),
    _gov_module(
        slug="gov_06_ssc_english_static_gk",
        order=96,
        exam="SSC CGL & SSC CHSL",
        title="SSC CGL & CHSL English: Cloze Test, One-Word Substitution, Idioms & Static GK",
        subcat="SSC English & GK",
        url="https://ssc.gov.in",
        desc="Master SSC Cloze-Test contextual elimination, Direct-Indirect & Active-Passive voice mechanics (Tier II heavy weightage), One-Word Substitutions, and High-Yield History/Dance/River Static GK.",
        concepts=[
            {
                "heading": "Active-Passive, Narration & Cloze Precision",
                "paragraphs": [
                    "Active-to-Passive conversion NEVER alters tense! Simple Past (`wrote`) strictly maps to `was/were + written`; Present Continuous (`is writing`) strictly maps to `is/are being written`. Scan options for the exact auxiliary verb first to reject 3 choices in 4 seconds!",
                    "For Cloze Tests, read the entire passage once WITHOUT filling blanks to lock tense, tone, and logical collocation before testing options."
                ]
            }
        ],
        solved=[
            {"problem": "Convert to Passive: 'Someone has stolen my bicycle.'", "solution": "Present Perfect (`has stolen`) -> `has been stolen` (drop vague 'by someone'): 'My bicycle has been stolen.'", "answer": "My bicycle has been stolen."}
        ],
        questions=[
            {"question": "Passive voice of 'They are building a bridge':", "options": ["A bridge was built by them.", "A bridge is being built by them.", "A bridge has been built.", "A bridge builds by them."], "answer": "A bridge is being built by them.", "explanation": "Present continuous `are building` -> `is being built`."}
        ]
    ),
    _gov_module(
        slug="gov_07_ibps_sbi_po_strategy_di",
        order=97,
        exam="IBPS PO & SBI PO",
        title="IBPS PO & SBI PO: Quadratic Roots Comparison, Wrong/Missing Series & Caselet DI",
        subcat="Banking PO Quant",
        url="https://www.ibps.in",
        desc="Master 2-minute Quadratic Sign Shortcut tables (`x vs y` comparison), Caselet percentage/ratio grids, Quantity I vs II comparisons, and Sectional Timing discipline for PO Prelims & Mains.",
        concepts=[
            {
                "heading": "Banking PO Quadratic Sign Shortcuts & Quantity Comparison",
                "paragraphs": [
                    "In `ax^2 + bx + c = 0`, reverse the sign pattern immediately to read root signs BEFORE factoring! Whenever BOTH equations yield `(+, +)` vs `(-, -)`, `x > y` holds instantly without even factoring numbers; if BOTH yield `(+, -)` alternating signs, one positive root exceeds negative and vice versa, giving `'No relation (x = y or cannot be established)'` in 2 seconds flat!"
                ],
                "table": {
                    "headers": ["Equation Signs (bx, c)", "Root Signs", "Instant Shortcut Check"],
                    "rows": [
                        ["+, +", "-, -", "Both roots strictly negative"],
                        ["-, +", "+, +", "Both roots strictly positive"],
                        ["+, - or -, -", "Opposite signs (+ and -)", "Two equations BOTH having opposite-sign roots ALWAYS yield 'No relation'!"]
                    ]
                }
            }
        ],
        solved=[
            {"problem": "Compare roots without full solving if possible: x^2 - 7x + 12 = 0 vs y^2 + 5y + 6 = 0.", "solution": "Eq 1 has (-, +) -> roots strictly (+, +). Eq 2 has (+, +) -> roots strictly (-, -). Strictly x > y in 3 seconds!", "answer": "x > y"}
        ],
        questions=[
            {"question": "Solve x^2 + 5x - 14 = 0 vs y^2 - y - 12 = 0: relationship between x and y:", "options": ["x > y", "x < y", "x >= y", "Relationship cannot be established"], "answer": "Relationship cannot be established", "explanation": "Both equations have constant c < 0 (meaning opposite-signed roots each: x in {-7, +2}, y in {-3, +4}) -> No relation!"}
        ]
    ),
    _gov_module(
        slug="gov_08_ibps_sbi_clerk_puzzles",
        order=98,
        exam="IBPS Clerk & SBI Clerk",
        title="IBPS & SBI Clerk Reasoning: Alphanumeric Strings, Inequalities & Fast Floor Puzzles",
        subcat="Banking Clerk Reasoning",
        url="https://www.ibps.in",
        desc="Hit 35/35 speed accuracy in Clerk Prelims Reasoning using Coded Inequality Gate Bridges, Left/Right End Alphanumeric counting, Direction Grids, and Flat-Floor Puzzle matrices.",
        concepts=[
            {
                "heading": "Inequalities Gate Priority & Alphanumeric Counting",
                "paragraphs": [
                    "For Inequalities (`A > B >= C = D < E`): Strict priority runs `>` beats `>=` beats `=`. Opposing arrows (`>` vs `<`) between two variables immediately block any single definite `<` or `>` relation! Check Either-Or (`A >= C` splits into `A > C OR A = C`; blocked pairs need ALL THREE `<, >, =` symbols present).",
                    "In '5th to the left of 14th from left end': SAME direction -> Subtract (`14 - 5 = 9th from left`); OPPOSITE directions ('5th left of 10th from right') -> Add (`10 + 5 = 15th from right`)."
                ]
            }
        ],
        solved=[
            {"problem": "Given P > Q >= R = S <= T, is P > S Definitely True?", "solution": "Operators along P->S are {>, >=, =} -> same direction with strict `>` present -> P > S is Definitely True!", "answer": "Definitely True"}
        ],
        questions=[
            {"question": "If K <= L < M = N, which conclusion definitely follows?", "options": ["K >= M", "N > K", "L = N", "K > L"], "answer": "N > K", "explanation": "K <= L < M = N guarantees strictly K < N, i.e., N > K."}
        ]
    ),
    _gov_module(
        slug="gov_09_banking_awareness_rbi_markets",
        order=99,
        exam="IBPS/SBI PO Mains & RRB Scale I",
        title="Banking & Financial Awareness: RBI Functions, NEFT/RTGS/UPI, Basel III & NPAs",
        subcat="Banking Awareness",
        url="https://www.ibps.in",
        desc="Core Banking Mains GA: RBI Act 1934 & Banking Regulation Act 1949, Payment systems (NEFT 24x7, RTGS Rs 2L min, IMPS, UPI), Priority Sector Lending (40% PSL), Cheque truncation & NPA 90-day classification.",
        concepts=[
            {
                "heading": "Payment Settlement Systems, Negotiable Instruments & NPAs",
                "paragraphs": [
                    "An asset becomes a Non-Performing Asset (NPA) when interest or principal remains overdue beyond 90 days (Sub-standard <= 12m NPA -> Doubtful > 12m -> Loss Asset). Negotiable Instruments Act 1881 defines Promissory Note (Sec 4), Bill of Exchange (Sec 5), and Cheque (Sec 6).",
                    "RTGS operates in real-time gross settlement for high-value transfers starting at Rs 2 Lakh minimum (24x7x365 availability per RBI guidelines)."
                ],
                "table": {
                    "headers": ["Instrument / System", "Minimum / Limit Rule", "Settlement Mechanism"],
                    "rows": [
                        ["RTGS", "Min Rs 2,00,000; no RBI upper cap", "Real-Time Gross Settlement (24x7)"],
                        ["NEFT", "No minimum value (Rs 1+)", "Half-hourly batch Deferred Net Settlement (24x7)"],
                        ["Commercial Paper / CD", "Money market >= 7 days up to 1 year", "Short-term unsecured promissory / deposit instrument"]
                    ]
                }
            }
        ],
        solved=[
            {"problem": "After how many continuous days overdue is a term loan installment classified as Non-Performing Asset (NPA)?", "solution": "Standard RBI prudential norm classifies term loans overdue > 90 days as NPA.", "answer": "90 days"}
        ],
        questions=[
            {"question": "Minimum transfer amount allowed via RTGS in India:", "options": ["Rs 1", "Rs 50,000", "Rs 2,00,000 (2 Lakh)", "Rs 5,00,000"], "answer": "Rs 2,00,000 (2 Lakh)", "explanation": "RTGS targets high-value clearing starting at Rs 2 Lakh minimum."}
        ]
    ),
    _gov_module(
        slug="gov_10_rrb_ntpc_group_d_science",
        order=100,
        exam="RRB NTPC & Railway Recruitment",
        title="RRB NTPC & Group D Master Guide: NCERT General Science, Quant & CBT Strategy",
        subcat="Railway Recruitment",
        url="https://www.rrbcdg.gov.in",
        desc="Cover high-yield Railway General Science (Physics SI units/Mirrors, Chemistry Periodic table/Alloys/Acids, Biology Diseases/Vitamins), Arithmetic speed drills, and CBT-1/CBT-2 strategy.",
        concepts=[
            {
                "heading": "High-Frequency RRB General Science Essentials",
                "paragraphs": [
                    "Railway CBT papers heavily anchor General Awareness inside Class 9-10 NCERT Science: SI units (Power=Watt, Pressure=Pascal, Charge=Coulomb, Magnetic Flux=Weber), common alloys (Brass = Cu + Zn; Bronze = Cu + Sn; Solder = Pb + Sn), Vitamins & deficiency diseases, and Blood/Plant Hormones."
                ],
                "table": {
                    "headers": ["Vitamin / Mineral", "Chemical Name", "Deficiency Condition"],
                    "rows": [
                        ["Vitamin A", "Retinol", "Night Blindness (Nyctalopia)"],
                        ["Vitamin B1", "Thiamine", "Beriberi"],
                        ["Vitamin C", "Ascorbic Acid", "Scurvy (bleeding gums)"],
                        ["Vitamin D", "Calciferol", "Rickets (children) / Osteomalacia"]
                    ]
                }
            }
        ],
        solved=[
            {"problem": "Identify metal composition of Brass vs Bronze.", "solution": "Brass = Copper (Cu) + Zinc (Zn); Bronze = Copper (Cu) + Tin (Sn).", "answer": "Brass: Cu+Zn; Bronze: Cu+Sn"}
        ],
        questions=[
            {"question": "Deficiency of Vitamin C (Ascorbic Acid) causes:", "options": ["Rickets", "Scurvy", "Beriberi", "Goitre"], "answer": "Scurvy", "explanation": "Vitamin C deficiency impairs collagen synthesis resulting in Scurvy."}
        ]
    )
]
