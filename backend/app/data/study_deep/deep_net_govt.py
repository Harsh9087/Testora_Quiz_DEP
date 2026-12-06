"""Deep Textbook Expansions for UGC NET Paper 1 (5) and Govt Exams UPSC/MPSC/SSC/Banking (10)."""

DEEP_NET_GOVT = {
    "net_01_teaching_aptitude_pedagogy": {
        "concepts": [
            {
                "heading": "Bloom's Revised Cognitive Taxonomy, Gagne's 9 Events & Formative vs Summative Evaluation",
                "paragraphs": [
                    "UGC NET Teaching Aptitude maps instructional behavior across Three Domains (Bloom): Cognitive (Knowledge/Mental skills ascending Remember -> Understand -> Apply -> Analyze -> Evaluate -> Create), Affective (Attitudes/Values), and Psychomotor (Kinesthetic execution). Notice Evaluation vs Assessment: **Formative Evaluation** occurs DURING instruction solely for diagnostic improvement (quizzes, feedback), whereas **Summative Evaluation** certifies end-of-term grades!",
                    "Compare Pedagogy (Teacher-centered child instruction), Andragogy (Knowles: Self-directed adult learning anchored on immediate problem relevance), and Heutagogy (Self-determined double-loop learner autonomy).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Which assessment evaluates ongoing misconceptions mid-semester without grading penalty?", "solution": "Formative assessment provides real-time feedback to adjust teaching methods before final Summative exams.", "answer": "Formative Evaluation"},
        ],
    },
    "net_02_research_aptitude_ethics": {
        "concepts": [
            {
                "heading": "Positivism vs Post-Positivism, Sampling Taxonomy & Type-I vs Type-II Error Calculus",
                "paragraphs": [
                    "Probability Sampling (Simple Random, Stratified, Systematic, Cluster) gives every population unit a non-zero known selection chance, eliminating selection bias for statistical generalization; Non-Probability Sampling (Purposive, Quota, Snowball, Convenience) serves exploratory or hard-to-reach groups.",
                    "In Hypothesis Testing: **Type-I Error (alpha, False Positive)** wrongly rejects a TRUE Null Hypothesis (`H₀`); **Type-II Error (beta, False Negative)** fails to reject a FALSE Null Hypothesis! Statistical Power equals `1 - beta`. UGC Plagiarism Level-0 (<10% similarity) incurs zero penalty; Level-3 (>60%) cancels thesis registration.",
                ],
                "table": {
                    "headers": ["Decision vs Reality", "H₀ is Actually TRUE", "H₀ is Actually FALSE"],
                    "rows": [
                        ["Reject H₀", "Type-I Error (alpha, False Positive)", "Correct Power (1 - beta)"],
                        ["Fail to Reject H₀", "Correct Retention (1 - alpha)", "Type-II Error (beta, False Negative)"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Which sampling divides heterogeneous population into homogeneous subgroups (e.g., age brackets) and samples randomly from EVERY bracket?", "solution": "Stratified Random Sampling divides into homogeneous strata and samples proportionately from all strata (vs Cluster sampling which picks whole clusters).", "answer": "Stratified Random Sampling"},
        ],
    },
    "net_03_communication_comprehension_ict": {
        "concepts": [
            {
                "heading": "Shannon–Weaver Noise Model, Classroom Semiotics & Digital Initiatives (SWAYAM, DIKSHA, NAD)",
                "paragraphs": [
                    "Communication models classify cleanly: Linear (Shannon–Weaver, Lasswell — one-way sender to receiver + channel noise), Interactive (Schramm — adds feedback loop), and Transactional (Barnlund — simultaneous mutual meaning construction). Semantic Barriers arise from ambiguous jargon/denotation-connotation gaps, while Psychological Barriers stem from premature evaluation and status bias.",
                    "MOOCs under India's **SWAYAM** platform organize learning via Four Quadrants: (1) Video Lectures, (2) Printable Reading E-Content, (3) Self-Assessment Tests/Quizzes, and (4) Online Discussion Forums for doubt clearing.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Which digital repository holds verified academic degrees/marksheets permanently online?", "solution": "National Academic Depository (NAD), hosted via DigiLocker, stores verifiable digital certificates.", "answer": "National Academic Depository (NAD / DigiLocker)"},
        ],
    },
    "net_04_logical_indian_logic_pramanas": {
        "concepts": [
            {
                "heading": "Classical Square of Opposition (AEIO) & Nyaya Pramanas + Hetvabhasa Fallacies",
                "paragraphs": [
                    "The Aristotelian Square maps Four Categorical Propositions: **A** (All S are P — Universal Affirmative), **E** (No S is P — Universal Negative), **I** (Some S are P — Particular Affirmative), **O** (Some S are not P — Particular Negative). **Contradictories** (`A↔O` and `E↔I`) NEVER share identical truth value; **Contraries** (`A↔E`) cannot BOTH be true (can both be false); **Subcontraries** (`I↔O`) cannot BOTH be false!",
                    "Nyaya Indian Logic recognizes 4/6 Pramanas (Valid Knowledge Sources): **Pratyaksha** (Perception), **Anumana** (Inference via Vyapti invariable concomitance `Hetu -> Sadhya`), **Upamana** (Comparison/Analogy), and **Shabda** (Verbal Testimony), plus Mimamsa/Advaita **Arthapatti** (Postulation: Devadatta is fat yet doesn't eat by day ⇒ eats at night!) and **Anupalabdhi** (Non-perception of absent jar).",
                ],
                "table": {
                    "headers": ["Hetvabhasa (Fallacy of Middle Term)", "Exact Defect", "Classic Nyaya Illustration"],
                    "rows": [
                        ["Savyabhichara", "Irregular / Non-uniform Hetu", "Hill has fire because it is knowable (water is also knowable)"],
                        ["Viruddha", "Hetu proves exact OPPOSITE of Sadhya", "Sound is eternal because it is produced (produced = non-eternal!)"],
                        ["Asiddha", "Unestablished Hetu absent in Paksha", "Sky-lotus is fragrant because it is a lotus"],
                        ["Badhita", "Sublated / contradicted by stronger Pramana", "Fire is cold because it is a substance (Perception proves fire hot!)"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "In Classical Square: If 'No politicians are honest (E)' is TRUE, what is the truth value of 'Some politicians are honest (I)' and 'All politicians are honest (A)'?", "solution": "E and I are Contradictories → I is FALSE. E and A are Contraries → A is FALSE (cannot both be true).", "answer": "I = False, A = False"},
        ],
    },
    "net_05_higher_education_people_di": {
        "concepts": [
            {
                "heading": "NEP 2020 (5+3+3+4, GER 50%), Kyoto/Paris Accords & International Solar Alliance",
                "paragraphs": [
                    "NEP 2020 restructures school education from 10+2 into **5+3+3+4** (Foundational 5: Ages 3–8, Preparatory 3: 8–11, Middle 3: 11–14, Secondary 4: 14–18), targets **50% Higher-Ed Gross Enrolment Ratio (GER) by 2035**, establishes **MERUs** and **HECI** (with 4 verticals: NHERC, NAC, HEGC, GEC — excluding Medical & Legal education), and introduces Academic Bank of Credits (ABC) supporting multi-entry/exit.",
                    "Environmental Accords matrix: **Montreal Protocol (1987)** phases out Ozone-Depleting CFCs/HCFCs (**Kigali Amendment** adds HFCs!); **Kyoto Protocol (1997)** set legally binding Annex-I GHG cuts; **Paris Agreement (2015 COP-21)** drives Voluntary NDCs targeting <2°C / 1.5°C warming.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Distinguish Montreal Protocol vs Kyoto Protocol target gases.", "solution": "Montreal regulates Ozone-depleting substances (CFCs/halons + Kigali HFCs); Kyoto targets Greenhouse gases (CO₂, CH₄, N₂O, SF₆, HFCs, PFCs).", "answer": "Montreal = Ozone (CFCs); Kyoto = Climate GHGs"},
        ],
    },
    "gov_01_upsc_cse_prelims_csat": {
        "concepts": [
            {
                "heading": "UPSC Elimination Precision Mechanics & CSAT 33% Qualifying Threshold Protection",
                "paragraphs": [
                    "UPSC CSE Prelims shifted from direct binary option elimination (`1 only / Both 1 and 2`) toward pair-counting (`Only one pair / Only two pairs / All three`)—demanding deep factual + conceptual clarity across Constitutional Bodies, Environment Biodiversity, and Economy basics rather than surface tricks! Extreme universal statements (`all`, `none`, `exclusively`, `drastically eliminated`) still merit skepticism against NCERT/Statutory texts.",
                    "In Paper II (CSAT — 80 Qs, 200 Marks, qualifying >= 66.67 Marks): lock 22–25 high-probability Reading Comprehension inference items + 18–22 guaranteed Quant/Number-System/Reasoning problems rather than wasting 8 minutes on a single thorny permutation item!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "With +2.5 / -0.833 marking in CSAT, how many net clean attempts hit 85+ safe marks?", "solution": "Attempt ~48 high-confidence items: even 40 correct + 8 wrong scores 40(2.5) - 8(0.833) = 93.3 marks (well above 66.7 threshold!).", "answer": "45–50 confident attempts at >=80% accuracy"},
        ],
    },
    "gov_02_upsc_mpsc_indian_polity": {
        "concepts": [
            {
                "heading": "Fundamental Rights (Art 12–35) vs DPSP, Parliamentary Majorities & Constitutional Amendments",
                "paragraphs": [
                    "Constitution Amendment Bills under **Article 368** CANNOT be introduced in Joint Sitting (`Art 108` applies ONLY to Ordinary & Financial Bills!), require NO prior Presidential permission, and compel Presidential assent (`24th Amendment Act 1971`). Money Bills (`Art 110`) require Speaker certification + President prior nod, originate ONLY in Lok Sabha, and cannot be detained by Rajya Sabha beyond 14 days!",
                ],
                "table": {
                    "headers": ["Amendment / Majority Type", "Threshold Rule", "Key Constitutional Applications"],
                    "rows": [
                        ["Simple Majority", ">50% of Present & Voting", "New States (Art 2–3), Money/Ordinary Bills, President's Rule"],
                        ["Special Majority (Art 368)", ">50% Total Membership AND >=2/3 Present & Voting", "Fundamental Rights, DPSP, Constitutional Amendments"],
                        ["Special + State Ratification", "Art 368 Special + >=50% State Legislatures (Simple)", "President Election, SC/HC powers, GST Council, 7th Schedule lists"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "During National Emergency (Art 352), which Fundamental Rights can NEVER be suspended?", "solution": "Under the 44th Constitutional Amendment Act (1978), Article 20 (Protection in respect of conviction for offences) and Article 21 (Life & Personal Liberty) CANNOT be suspended even during Emergency!", "answer": "Articles 20 and 21"},
        ],
    },
    "gov_03_upsc_mpsc_indian_economy": {
        "concepts": [
            {
                "heading": "RBI Monetary Transmission (Repo/SDF/CRR/SLR), Fiscal Deficits & Balance of Payments",
                "paragraphs": [
                    "GDP (`Domestic` = within geographical territory) transforms to GNP (`National` = owned by residents) via **Net Factor Income from Abroad (NFIA)**: `GNP = GDP + NFIA`. Nominal GDP at current prices adjusts by GDP Deflator to Real GDP at constant base-year prices (`2011-12` base). Fiscal Deficit = `Total Expenditure - (Revenue Receipts + Non-Debt Capital Receipts)` — equals net government borrowing requirement!",
                    "Notice Monetary Contraction vs Expansion: raising **Repo Rate / CRR / OMO Bond Sales** absorbs banking liquidity, curbing demand-pull inflation while cooling credit growth; cutting **Repo / SLR** expands money supply (`Money Multiplier m = 1 / Reserve Ratio`).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "How do Standing Deposit Facility (SDF) vs Reverse Repo differ in RBI Liquidity Adjustment?", "solution": "Reverse Repo requires government securities collateral from RBI to absorb bank cash; SDF absorbs overnight bank liquidity WITHOUT requiring RBI collateral!", "answer": "SDF absorbs bank liquidity without G-Sec collateral"},
        ],
    },
    "gov_04_mpsc_rajyaseva_combined": {
        "concepts": [
            {
                "heading": "Maharashtra Socio-Economic Survey, Geography (Sahyadri/Godavari-Krishna) & PSI-STI-ASO Focus",
                "paragraphs": [
                    "MPSC Rajyaseva & Combined Group B/C heavily weight Maharashtra-specific Geography (Sahyadri Western Ghats rain-shadow gradient: Konkan >3000mm vs Vidarbha/Marathwada drainage across Godavari, Bhima, Krishna, Tapi-Purna), Social Reformers (Mahatma Jyotirao Phule, Savitribai Phule, Rajarshi Shahu Maharaj, Dr. B.R. Ambedkar), and 73rd/74th Constitutional Amendments (Balwantrai Mehta 3-tier Panchayati Raj).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Which river drains westward through Maharashtra Rift Valley rather than eastward into Bay of Bengal?", "solution": "The Tapi (with tributary Purna) and Narmada flow westward into the Arabian Sea; Godavari, Bhima, and Krishna drain eastward.", "answer": "Tapi–Purna River System"},
        ],
    },
    "gov_05_ssc_cgl_chsl_quant_reasoning": {
        "concepts": [
            {
                "heading": "Algebraic Symmetric Shortcuts, Trigonometric Identities & Geometry Circle Theorems",
                "paragraphs": [
                    "SSC CGL Tier-I & II Quant relies on instant formula recall & symmetric value substitution (whenever symmetric `a + b + c = 0` or variable counts exceed equations, plug valid simple numbers ensuring ZERO denominator becomes `0`!): `sec²θ - tan²θ = 1` produces `secθ + tanθ = k => secθ - tanθ = 1/k` cleanly, and `a + 1/a = √3 => a^6 = -1`!",
                ],
                "formulas": [
                    "sin θ + cos θ = x → sin θ - cos θ = ±√(2 - x²);  sin⁴θ + cos⁴θ = 1 - 2sin²θ cos²θ",
                    "Incenter Angle BIC = 90° + A/2; Excenter Angle BEC = 90° - A/2; Orthocenter BHC = 180° - A",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "If sec θ + tan θ = 5, find sin θ.", "solution": "sec θ - tan θ = 1/5. Adding gives 2 sec θ = 26/5 → sec θ = 13/5 → cos θ = 5/13 → sin θ = 12/13 (5-12-13 triple).", "answer": "12 / 13"},
        ],
    },
    "gov_06_ssc_english_static_gk": {
        "concepts": [
            {
                "heading": "Active–Passive Voice Transformations, Direct–Indirect Speech Narration & Cloze Precision",
                "paragraphs": [
                    "Passive Voice transformations NEVER alter tense (`Simple Past V2 -> was/were + V3`; `Present Continuous -> is/are + being + V3`; `Modals -> modal + be + V3`). Direct-to-Indirect Narration shifts reporting tense one step back (`Simple Present -> Simple Past`, `Present Perfect -> Past Perfect`, `will -> would`, `now -> then`, `yesterday -> the previous day`) UNLESS the reported statement expresses a Universal Truth!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Convert to Passive: 'Who taught you algebra?'", "solution": "'Who' becomes 'By whom' + auxiliary 'were/was' + subject + V3!", "answer": "By whom were you taught algebra?"},
        ],
    },
    "gov_07_ibps_sbi_po_strategy_di": {
        "concepts": [
            {
                "heading": "Quadratic Root Sign–Comparison Rules, Wrong-Number Diagnostics & Caselet Conversion",
                "paragraphs": [
                    "Compare two quadratics `ax² + bx + c = 0` and `py² + qy + r = 0` mentally via Sign Table FIRST: if BOTH equations have `(-, +)` signs (`x² - 7x + 12 = 0` -> roots BOTH positive, `x² + 7x + 12 = 0` -> roots BOTH negative), you determine `x > y` instantly without factoring! Notice if BOTH quadratics have negative constant terms `(-, -)` or `(+, -)`, each yields 1 positive and 1 negative root → almost ALWAYS 'No Relation / Cannot Be Determined (CND)'!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Compare roots: I. `x² + 11x + 30 = 0`, II. `y² - 9y + 20 = 0`.", "solution": "Equation I `(+, +)` → both roots strictly negative (`-5, -6`). Equation II `(-, +)` → both roots strictly positive (`4, 5`). Instant comparison: `x < y`!", "answer": "x < y"},
        ],
    },
    "gov_08_ibps_sbi_clerk_puzzles": {
        "concepts": [
            {
                "heading": "Alphanumeric Scan Rules & Inequality 'Door-Open' Path Method",
                "paragraphs": [
                    "Coded/Direct Inequalities (`A >= B > C = D <= E`) solve visually in 5 seconds via the Open/Closed Gate analogy: `>` and `>=` open left→right ONLY; `=` keeps bidirectional traffic open! To confirm strict `A > D`, at least ONE strict gate `>` must lie on the path from A to D with zero opposing gates; to confirm `A >= D`, ALL gates along A→D must be `>=` or `=`!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Check `M > Q` in `M >= N = P > Q <= R`.", "solution": "Path M→Q traverses `>=`, `=`, `>` — all open rightward with at least one strict `>` → Definitely True!", "answer": "M > Q is Definitely True"},
        ],
    },
    "gov_09_banking_awareness_rbi_markets": {
        "concepts": [
            {
                "heading": "Payment Rails (NEFT/RTGS/IMPS/UPI), Basel III Capital Ratios & Priority Sector Lending",
                "paragraphs": [
                    "RTGS settles high-value transfers (`>= Rs 2 Lakh`, no upper ceiling) individually in real-time 24×7; NEFT settles in half-hourly batches (`Rs 1` minimum, no RBI cap) 24×7; IMPS & UPI clear instant retail transfers up to Rs 5L / Rs 1L (5L for tax/hospitals/IPO). Under **Basel III**, Indian commercial banks maintain minimum Total CRAR = 9% + 2.5% Capital Conservation Buffer = **11.5%**, alongside **40% Priority Sector Lending (PSL)** (18% Agriculture, 7.5% Micro Enterprises, 12% Weaker Sections).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "What is the minimum transaction size for RTGS vs NEFT?", "solution": "RTGS requires minimum Rs 2,00,000; NEFT has no minimum threshold (`Re 1`).", "answer": "RTGS min = Rs 2 Lakh; NEFT = No minimum"},
        ],
    },
    "gov_10_rrb_ntpc_group_d_science": {
        "concepts": [
            {
                "heading": "NCERT Class 9–10 General Science Core: Acids/Bases, Alloys, Vitamins, SI Units & Optics",
                "paragraphs": [
                    "RRB NTPC & Group D pull 25–30% directly from Class 9–10 NCERT Science facts: Brass = `Cu + Zn` vs Bronze = `Cu + Sn` vs Solder = `Pb + Sn`; pH < 5.6 marks Acid Rain (`SO₂/NOₓ`); Concave mirrors give magnified erect virtual images inside Focus (dentist/shaving mirrors), whereas Convex mirrors strictly give diminished erect wide-field virtual views (vehicle rear-view mirrors).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Identify water-soluble vs fat-soluble vitamins.", "solution": "Water-soluble: Vitamin B-complex & C (excreted daily). Fat-soluble stored in liver/adipose: Vitamins A, D, E, K ('KEDA').", "answer": "Water: B, C; Fat: A, D, E, K"},
        ],
    },
}
