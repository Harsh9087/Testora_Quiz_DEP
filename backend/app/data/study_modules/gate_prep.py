"""GATE Preparation Study Notes (6 Complete Modules)."""

_GATE_REF = [
    "GATE 2026 Official Website (IIT Guwahati) - https://gate2026.iitg.ac.in (Verified 2026-12-05)",
    "Testora Quiz GATE Engineering Modules - https://testoraquiz.com",
]

NOTES = [
    {
        "slug": "gate_01_general_aptitude_mastery",
        "title": "GATE General Aptitude: Spatial, Quantitative & Analytical Problem Solving",
        "category": "gate_prep",
        "category_display": "GATE Preparation",
        "subcategory": "All Branches (15 Marks)",
        "exam_name": "GATE (All Papers)",
        "subject": "General Aptitude",
        "topic": "GATE GA Mastery",
        "difficulty": "Intermediate",
        "description": "Maximize your 15/15 score in mandatory GATE General Aptitude covering spatial paper-folding/symmetry, log-exponential graphs, combinatorics, and verbal inference.",
        "prerequisites": "Basic quantitative & English comprehension.",
        "syllabus_weightage": "15% of EVERY GATE paper (5 questions x 1 mark + 5 questions x 2 marks).",
        "diagram_nodes": ["Verbal 5 Marks", "Quant & Log Graphs", "Spatial Symmetry", "NAT Boundary Check", "15/15 Accuracy"],
        "diagram_title": "GATE 15-Mark General Aptitude Scoring Map",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 64,
        "learning_objectives": [
            "Solve spatial reflection/rotation and paper-cut unfolding problems visually cleanly.",
            "Interpret exponential/logarithmic/piecewise GATE GA graphs rapidly.",
            "Eliminate Verbal grammar/inference traps without wasting precious technical minutes."
        ],
        "concepts": [
            {
                "heading": "Spatial Aptitude, Function Graphs & NAT Precision",
                "paragraphs": [
                    "Since 2021, GATE explicitly includes Spatial Aptitude (2D paper folding, mirror flips across oblique axes, 3D cube net assembly, and rotated assembly shadows). Always trace one asymmetric vertex/corner under each fold line backward to eliminate 3 choices instantaneously.",
                    "Note MCQ carries -1/3 negative marking, whereas MSQ and NAT carry ZERO negative marking!"
                ],
                "table": {
                    "headers": ["Question Type", "Marks", "Negative Marking", "Strategy"],
                    "rows": [
                        ["MCQ (GA)", "1 or 2", "-1/3 or -2/3", "Eliminate cleanly; avoid blind guesses"],
                        ["NAT (Numeric)", "1 or 2", "0 (None!)", "Double-check decimal rounding instructions strictly"],
                        ["Spatial Origami", "2", "-2/3", "Unfold symmetrically across LAST fold line first"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "A square sheet is folded in half vertically, then horizontally, and a corner hole is punched near the folded center. How many holes appear unfolded?", "solution": "Unfolding 2 perpendicular folds mirrors 1 center corner hole to 4 quadrants merging into 1 larger central diamond/square hole (or 4 separate holes if punched away from fold line!).", "answer": "Depends on corner: folded corner punch -> 1 central hole; outer corner -> 4 holes"}
        ],
        "common_mistakes": [
            "Misreading NAT rounding instructions ('rounded to 2 decimal places' vs 'nearest integer')."
        ],
        "shortcuts_tips": [
            "Reserve 20-25 disciplined minutes for GA—12+ marks out of 15 gives an immediate +1000 AIR rank cushion!"
        ],
        "practice_questions": [
            {"question": "Negative marking for a 2-mark MCQ in GATE is:", "options": ["-1/3 mark", "-2/3 mark", "-1 mark", "0 mark"], "answer": "-2/3 mark", "explanation": "One-third of question weightage is deducted on wrong MCQs; NAT/MSQ have 0 penalty."},
            {"question": "Function f(x) = |x| + |x - 2| has minimum value:", "options": ["0", "1", "2", "4"], "answer": "2", "explanation": "Between [0, 2], sum of distances equals fixed length 2."}
        ],
        "revision_summary": [
            "Zero negative marking in NAT and MSQ; -1/3 weight in MCQ.",
            "Reverse-mirror across last fold first in spatial folding."
        ],
        "references": _GATE_REF
    },
    {
        "slug": "gate_02_engineering_mathematics",
        "title": "GATE Engineering Mathematics: Linear Algebra, Calculus, Probability & Discrete Math",
        "category": "gate_prep",
        "category_display": "GATE Preparation",
        "subcategory": "Engineering Mathematics",
        "exam_name": "GATE (CS, EC, EE, ME, DA)",
        "subject": "Engineering Mathematics",
        "topic": "Linear Algebra, Calculus & Probability",
        "difficulty": "Hard",
        "description": "Master eigenvalues/eigenvectors, matrix rank & linear systems consistency, limits/L'Hopital, maxima/minima, Bayes/Poisson/Normal distributions, and Graph Theory / Posets.",
        "prerequisites": "Undergraduate calculus and matrices.",
        "syllabus_weightage": "13-15 marks across all major GATE engineering streams.",
        "diagram_nodes": ["Rank(A) vs Rank([A|b])", "Eigen Sum = Trace", "Eigen Prod = Det", "L'Hopital 0/0", "Probability Distributions"],
        "diagram_title": "GATE Engineering Math Formula Engine",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "PREMIUM",
        "badge_color": "purple",
        "display_order": 65,
        "learning_objectives": [
            "Verify eigenvalues instantly via Trace(A) = Sum(lambda_i) and Det(A) = Prod(lambda_i).",
            "Diagnose Unique, Infinite, vs Zero solutions via Rouché-Capelli rank test.",
            "Apply Cayley-Hamilton, Bayes' Theorem, Mean/Variance linearity, and Euler Graph formula."
        ],
        "concepts": [
            {
                "heading": "Linear Algebra Core Identities",
                "paragraphs": [
                    "Every matrix A satisfies its own characteristic equation det(A - lambda*I) = 0 (Cayley-Hamilton Theorem). Symmetric real matrices guarantee real eigenvalues and orthogonal eigenvectors across distinct eigenvalues.",
                    "A linear system Ax = b is consistent iff Rank(A) == Rank([A|b]). Unique solution requires Rank == number of unknowns n; Rank < n yields infinitely many solutions."
                ],
                "formulas": [
                    "Sum of eigenvalues = Trace(A); Product of eigenvalues = det(A)",
                    "Eigenvalues of A^k = (lambda_i)^k; of A^-1 = 1/lambda_i",
                    "Planar Connected Graph (Euler): V - E + F = 2"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Matrix M = [[3, 1], [1, 3]] has eigenvalues:", "solution": "Trace = 6, Det = 9 - 1 = 8 -> lambda^2 - 6*lambda + 8 = 0 -> (4, 2).", "answer": "4 and 2"},
            {"problem": "Evaluate lim(x->0) (sin(3x) / x).", "solution": "Standard limit or L'Hopital -> 3 * cos(0) / 1 = 3.", "answer": "3"}
        ],
        "common_mistakes": [
            "Computing Var(2X) = 2 * Var(X) instead of 2^2 * Var(X) = 4 * Var(X)!"
        ],
        "shortcuts_tips": [
            "For any 2x2 matrix with identical row sums equal to K, K is immediately one eigenvalue (with vector [1, 1]^T), and the second is Trace - K!"
        ],
        "practice_questions": [
            {"question": "If Var(X) = 5, find Var(3X + 7):", "options": ["15", "22", "45", "52"], "answer": "45", "explanation": "Adding constant +7 adds 0 variance; scaling by 3 multiplies variance by 3^2 = 9 -> 9*5 = 45."},
            {"question": "If eigenvalues of invertible 3x3 matrix A are 2, 4, 5, determinant of A^-1 is:", "options": ["40", "1/40", "11", "-40"], "answer": "1/40", "explanation": "det(A) = 2*4*5 = 40 -> det(A^-1) = 1/40."}
        ],
        "revision_summary": [
            "Trace = sum of eigenvalues; Det = product.",
            "Var(aX + b) = a^2 * Var(X)."
        ],
        "references": _GATE_REF
    },
    {
        "slug": "gate_03_digital_logic_coa",
        "title": "GATE CS/EC: Digital Logic, K-Maps, Sequential Circuits, Cache & Pipelining",
        "category": "gate_prep",
        "category_display": "GATE Preparation",
        "subcategory": "GATE CS / ECE",
        "exam_name": "GATE CS & GATE ECE",
        "subject": "Digital Logic & COA",
        "topic": "Digital Logic & Computer Architecture",
        "difficulty": "Hard",
        "description": "Master Boolean minimization (K-Maps, Prime Implicants), MUX/Decoder universal gates, JK/D Flip-Flops, 2's complement IEEE-754 floating point, Direct/Set-Associative Cache mapping, and Pipelining Hazards.",
        "prerequisites": "Binary/Hexadecimal number systems.",
        "syllabus_weightage": "10-14 high-scoring marks in GATE CS and Digital section of GATE ECE.",
        "diagram_nodes": ["IF Instruction Fetch", "ID Decode & Reg", "EX ALU Stage", "MEM Data Cache", "WB Write Back"],
        "diagram_title": "5-Stage RISC Instruction Pipeline",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "CORE",
        "badge_color": "blue",
        "display_order": 66,
        "learning_objectives": [
            "Split physical address bits cleanly into Tag, Set Index, and Block Offset.",
            "Compute Pipeline Speedup S = T_non_pipelined / (max_stage + latch_delay + stall_cycles).",
            "Decode IEEE-754 single-precision 32-bit float values and 2's complement overflow ranges."
        ],
        "concepts": [
            {
                "heading": "Cache Addressing & RISC Pipeline Speedup",
                "paragraphs": [
                    "In a k-way set-associative cache of total size C with block size B bytes and P-bit physical address: Offset = log2(B), Number of sets S = C / (k * B), Set Index bits = log2(S), and Tag = P - Index - Offset.",
                    "Data hazards (RAW Read-After-Write) can be minimized via operand forwarding/bypassing; Control hazards (branches) incur branch misprediction penalties unless mitigated via branch prediction."
                ],
                "formulas": [
                    "Number of NAND gates for 2-input XOR = 4; NOR gates for XOR = 5",
                    "k-stage Pipeline cycle time T_pipe = max(stage delays) + latch overhead",
                    "2's Complement N-bit signed range = [-2^(N-1), +2^(N-1) - 1]"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "64 KB 4-way set-associative cache, 64-byte blocks, 32-bit physical address. Find Tag, Set, Offset bits.", "solution": "Offset = log2(64) = 6 bits. Number of lines = 64KB/64B = 1024 -> Sets = 1024 / 4 = 256 -> Set Index = log2(256) = 8 bits -> Tag = 32 - 8 - 6 = 18 bits.", "answer": "Tag=18, Set=8, Offset=6 bits"}
        ],
        "common_mistakes": [
            "Adding Tag array overhead inside data capacity C when calculating sets—capacity C counts strictly Data bytes."
        ],
        "shortcuts_tips": [
            "Cache tag comparator width scales with Tag bits, while number of comparators per lookup equals associativity k!"
        ],
        "practice_questions": [
            {"question": "Minimum 2-input NAND gates needed to construct F = A XOR B:", "options": ["3", "4", "5", "6"], "answer": "4", "explanation": "Classic 4-NAND gate topology computes A XOR B minimally."},
            {"question": "Which hazard occurs when an instruction reads a register before a prior in-flight instruction writes it?", "options": ["Structural Hazard", "RAW Data Hazard", "WAR Anti-Dependence", "Bus Contention"], "answer": "RAW Data Hazard", "explanation": "Read-After-Write (true dependency) stalls unless operand forwarding supplies ALU output."}
        ],
        "revision_summary": [
            "Physical Bits = Tag + Set Index + Block Offset.",
            "2's Complement has unique representation for 0 (unlike 1's/Sign-Mag)."
        ],
        "references": _GATE_REF
    },
    {
        "slug": "gate_04_toc_compiler_design",
        "title": "GATE CS: Theory of Computation, Automata, Decidability & Compiler Design",
        "category": "gate_prep",
        "category_display": "GATE Preparation",
        "subcategory": "GATE CS Theory",
        "exam_name": "GATE CS & UGC NET CS",
        "subject": "TOC & Compilers",
        "topic": "Automata & Compilers",
        "difficulty": "Hard",
        "description": "Master DFA/NFA & Regular Expressions, Myhill-Nerode minimal DFA states, Context-Free Grammars, Chomsky hierarchy closure properties, Halting/Rice's Theorem, and LL(1)/LR parsers.",
        "prerequisites": "Discrete sets and formal proof basics.",
        "syllabus_weightage": "10-12 conceptual marks separating top 500 GATE CS ranks.",
        "diagram_nodes": ["Regular (DFA)", "CFL (PDA)", "CSL (LBA)", "Recursive (Halt TM)", "RE (TM Accept)"],
        "diagram_title": "Chomsky Formal Language Containment Hierarchy",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "CORE",
        "badge_color": "blue",
        "display_order": 67,
        "learning_objectives": [
            "Classify Regular vs CFL vs CSL vs Recursive vs RE languages effortlessly (e.g., {a^n b^n} CFL; {a^n b^n c^n} NOT CFL).",
            "Apply Closure Table accurately across Regular, DCFL, CFL, REC, and RE classes.",
            "Eliminate Left Recursion, compute FIRST/FOLLOW sets, and compare LL(1) vs SLR/CLR/LALR parser power."
        ],
        "concepts": [
            {
                "heading": "Chomsky Closure Matrix & Parser Power Hierarchy",
                "paragraphs": [
                    "Context-Free Languages (CFL) are closed under Union, Concatenation, Kleene Star, and Intersection with a Regular Language, but NOT closed under Intersection or Complementation! Deterministic CFL (DCFL), however, IS closed under Complementation.",
                    "Bottom-up shift-reduce parser power strictly orders: LR(0) < SLR(1) < LALR(1) < LR(1)/CLR(1). Every LL(1) grammar is inherently LR(1), but not vice versa."
                ],
                "table": {
                    "headers": ["Language Class", "Automaton", "Closed Under Complement?", "Closed Under Intersection?"],
                    "rows": [
                        ["Regular", "DFA / NFA", "Yes", "Yes"],
                        ["DCFL", "Deterministic PDA", "Yes", "No"],
                        ["CFL", "NPDA", "No", "No (Yes with Regular!)"],
                        ["Recursive (Decidable)", "Always-Halting TM", "Yes", "Yes"],
                        ["RE (Semi-decidable)", "Turing Machine", "No", "Yes"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "What is the minimum number of states in a DFA accepting binary strings divisible by 5?", "solution": "Remainders mod 5 are {0, 1, 2, 3, 4}, all pairwise distinguishable -> exactly 5 states.", "answer": "5 states"}
        ],
        "common_mistakes": [
            "Assuming CFLs are closed under Intersection ({a^n b^n c^k} intersect {a^k b^n c^n} = {a^n b^n c^n}, which is non-CFL!)."
        ],
        "shortcuts_tips": [
            "If BOTH L and complement(L) are Recursively Enumerable (RE), then L MUST be Decidable (Recursive)!"
        ],
        "practice_questions": [
            {"question": "Language L = {a^n b^n c^n | n >= 1} belongs minimally to:", "options": ["Regular", "Context-Free", "Context-Sensitive (CSL)", "Undecidable"], "answer": "Context-Sensitive (CSL)", "explanation": "Single stack cannot match 3 equal counts; requires Linear Bounded Automaton / CSL."},
            {"question": "Which parser handles the LARGEST class of unambiguous deterministic CFGs?", "options": ["LL(1)", "SLR(1)", "LALR(1)", "CLR(1) / Canonical LR(1)"], "answer": "CLR(1) / Canonical LR(1)", "explanation": "LR(0) < SLR(1) < LALR(1) < CLR(1)."}
        ],
        "revision_summary": [
            "CFL NOT closed under intersection or complement.",
            "L in RE and L_bar in RE => L is Recursive."
        ],
        "references": ["Hopcroft-Motwani-Ullman Automata Theory", "Dragon Book Compilers", "Testora Quiz GATE CS - https://testoraquiz.com"]
    },
    {
        "slug": "gate_05_cs_os_dbms_cn_integration",
        "title": "GATE CS Rapid Numericals: OS Virtual Memory, B+ Trees, Schedules & TCP Windows",
        "category": "gate_prep",
        "category_display": "GATE Preparation",
        "subcategory": "GATE CS Systems Trio",
        "exam_name": "GATE CS & DA",
        "subject": "OS, DBMS & CN",
        "topic": "Systems Numericals",
        "difficulty": "Hard",
        "description": "High-yield GATE NAT & MSQ numerical solver covering Inode direct/indirect file max size, B+ Tree node order calculation, Conflict Serializability precedence graphs, and Stop-Wait/Go-Back-N efficiency.",
        "prerequisites": "Core OS, DBMS & CN courses.",
        "syllabus_weightage": "Accounts for 24-28 marks combined in GATE CS!",
        "diagram_nodes": ["Precedence Graph Cycle", "B+ Tree Block Byte Eq", "Unix Inode Pointers", "Bandwidth-Delay Prod", "Channel Utilization"],
        "diagram_title": "GATE Systems Numerical Formulas Hub",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "PREMIUM",
        "badge_color": "purple",
        "display_order": 68,
        "learning_objectives": [
            "Compute Unix Inode maximum file size cleanly using BlockSize / PointerSize branching.",
            "Calculate B-Tree and B+ Tree maximum order p from disk block & key/pointer byte sizes.",
            "Verify Conflict Serializability via precedence graph acyclicity and Sliding Window efficiency."
        ],
        "concepts": [
            {
                "heading": "B+ Tree Order, Inode Scaling & TCP Utilization",
                "paragraphs": [
                    "A B+ tree internal node stores p block pointers and (p - 1) search keys fitting inside block size B: `p * P_block + (p - 1) * K <= B`. Leaf nodes additionally store record pointers `p_leaf * (K + P_rec) + P_block <= B`.",
                    "A schedule is Conflict Serializable iff its precedence graph (drawing edge Ti -> Tj whenever Tj accesses an item after conflicting operation by Ti, with >= 1 Write) has NO directed cycles."
                ],
                "formulas": [
                    "Transmission time Tt = FrameSize / Bandwidth; Propagation Tp = Distance / Velocity",
                    "Link parameter a = Tp / Tt; Stop-and-Wait Efficiency = 1 / (1 + 2a)",
                    "Sliding Window (W) Efficiency = min(1, W / (1 + 2a))"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Compute Stop-and-Wait efficiency when Tt = 1 ms and one-way Tp = 2 ms.", "solution": "a = Tp/Tt = 2 -> Efficiency = 1 / (1 + 2*2) = 1/5 = 20%.", "answer": "20%"},
            {"problem": "Disk block = 512 B, key = 12 B, block pointer = 8 B. Find max B+ internal node order p.", "solution": "8p + 12(p-1) <= 512 -> 20p <= 524 -> p = 26.", "answer": "Order p = 26"}
        ],
        "common_mistakes": [
            "Using Round-Trip Time (RTT = 2*Tp) in the numerator of `a` instead of one-way Tp (since denominator already uses 2*a!)."
        ],
        "shortcuts_tips": [
            "Minimum distinct sequence bits needed for Selective Repeat window W is `2*W` (`log2(2W)` bits), whereas Go-Back-N needs `W + 1`!"
        ],
        "practice_questions": [
            {"question": "A transaction schedule has NO directed cycle in its conflict precedence graph. It MUST be:", "options": ["Non-serializable", "Conflict Serializable (and View Serializable)", "Deadlocked", "Unrecoverable"], "answer": "Conflict Serializable (and View Serializable)", "explanation": "Acyclic conflict graph guarantees conflict serializability, which implies view serializability."},
            {"question": "For bandwidth 1 Mbps, frame 1000 bits, one-way propagation delay 1 ms, efficiency of Stop-and-Wait is:", "options": ["50%", "33.33%", "25%", "66.67%"], "answer": "33.33%", "explanation": "Tt = 1000/10^6 = 1 ms -> a = 1 -> 1/(1 + 2*1) = 1/3 = 33.33%."}
        ],
        "revision_summary": [
            "Stop-Wait efficiency = 1 / (1 + 2*Tp/Tt).",
            "Precedence graph cycle <=> NOT Conflict Serializable."
        ],
        "references": _GATE_REF
    },
    {
        "slug": "gate_06_ece_ee_signals_networks_control",
        "title": "GATE ECE / EE Core: Network Theory, Signals & Systems and Control Stability",
        "category": "gate_prep",
        "category_display": "GATE Preparation",
        "subcategory": "GATE ECE / EE",
        "exam_name": "GATE ECE & GATE EE",
        "subject": "ECE & Electrical Core",
        "topic": "Networks, Signals & Control",
        "difficulty": "Hard",
        "description": "Master Thevenin/Norton & Maximum Power Transfer, LTI convolution & Fourier/Laplace Region of Convergence, Transfer Functions, Routh-Hurwitz stability, and Bode margins.",
        "prerequisites": "Circuit KVL/KCL and differential equations.",
        "syllabus_weightage": "Core 25-30 marks across both GATE Electronics and Electrical papers.",
        "diagram_nodes": ["Circuit / KCL-KVL", "s-Domain Laplace", "Routh Array Sign", "Fourier Symmetry", "Bode Phase Margin"],
        "diagram_title": "ECE / EE Frequency & Stability Pipeline",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "ECE / EE",
        "badge_color": "blue",
        "display_order": 69,
        "learning_objectives": [
            "Apply Maximum Power Transfer across pure resistive and complex AC impedance loads.",
            "Determine LTI Causality and BIBO Stability from Laplace ROC & Routh-Hurwitz first column.",
            "Read Phase Margin and Gain Margin directly from open-loop G(jw)H(jw) Bode plots."
        ],
        "concepts": [
            {
                "heading": "Circuits, LTI Stability & Routh-Hurwitz Criteria",
                "paragraphs": [
                    "For DC circuits with source resistance R_th, maximum power transfers when R_L = R_th delivering P_max = V_th^2 / (4*R_th) at 50% efficiency. For AC circuits with complex source Z_th = R_th + jX_th, purely variable Z_L maximizes power when Z_L = Z_th* (complex conjugate!).",
                    "A rational LTI system is BIBO Stable iff its Laplace Transform ROC includes the entire imaginary jw-axis (`Re(s)=0`), meaning for Causal systems ALL poles must lie strictly inside the Left Half s-Plane (`Re(s) < 0`)."
                ],
                "formulas": [
                    "Routh-Hurwitz: Number of sign changes in 1st column = Number of Open RHP poles",
                    "2nd-Order Damping: T(s) = wn^2 / (s^2 + 2*zeta*wn*s + wn^2)"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "DC source V_th = 12V, R_th = 3 Ohm feeds variable load R_L. Find P_max transferred.", "solution": "R_L = 3 Ohm -> P_max = 12^2 / (4 * 3) = 144 / 12 = 12 Watts.", "answer": "12 W"}
        ],
        "common_mistakes": [
            "Trying to achieve >50% efficiency AT Maximum Power Transfer—max power condition inherently halves power evenly between R_th and R_L (eta = 50%)."
        ],
        "shortcuts_tips": [
            "A closed-loop system is stable iff BOTH Gain Margin (dB) > 0 dB AND Phase Margin > 0 deg (w_gc < w_pc)."
        ],
        "practice_questions": [
            {"question": "When Load Resistance equals Thevenin Resistance (R_L = R_th) in a DC circuit, circuit power efficiency equals:", "options": ["25%", "50%", "75%", "100%"], "answer": "50%", "explanation": "Equal R_th and R_L dissipate identical power -> efficiency = 50%."},
            {"question": "For a causal LTI system to be BIBO stable, all poles of H(s) must satisfy:", "options": ["Re(p) > 0", "Re(p) < 0", "Im(p) = 0", "|p| > 1"], "answer": "Re(p) < 0", "explanation": "All poles strictly in open Left Half Plane ensures jw-axis falls in ROC."}
        ],
        "revision_summary": [
            "AC Max Power requires Z_L = conjugate(Z_th).",
            "Causal BIBO stability <=> all poles strictly Re(s) < 0."
        ],
        "references": _GATE_REF
    }
]
