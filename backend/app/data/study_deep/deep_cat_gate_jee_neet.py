"""Deep Textbook Expansions for CAT/MBA (6), GATE (6), JEE Main & Advanced (8), and NEET UG (8)."""

DEEP_CAT_GATE_JEE_NEET = {
    "cat_01_qa_arithmetic_algebra": {
        "concepts": [
            {
                "heading": "AM–GM–HM Inequality Chain, Modulus Graphs & Vieta Root Symmetric Sums",
                "theorems": [
                    {
                        "name": "Weighted AM >= GM >= HM Theorem",
                        "statement": "For positive reals x₁,...,x_n and weights w_i > 0, weighted AM >= GM >= HM with equality iff ALL x_i are identical.",
                        "proof": "Follows directly from concavity of ln(x) via Jensen's Inequality; splitting `3x + 12/x²` into three equal-power terms `1.5x + 1.5x + 12/x²` cancels variables cleanly inside GM!",
                    }
                ],
                "paragraphs": [
                    "CAT Algebra regularly tests optimization WITHOUT calculus using AM >= GM: whenever maximizing product `(x^a)(y^b)` given linear `px + qy = C`, split terms proportionally as `(px/a)` repeated `a` times and `(qy/b)` repeated `b` times so exponents match cleanly inside the geometric product!",
                    "Modulus equations like `|x - a₁| + |x - a₂| + ... + |x - a_n|` minimize identically at the **MEDIAN** of the anchor points `{a_i}`—yielding a single unique minimum when `n` is odd and a flat minimum plateau `[a_k, a_{k+1}]` when `n` is even!",
                ],
                "formulas": [
                    "Vieta Cubic ax³ + bx² + cx + d = 0: Sum = -b/a; PairSum = c/a; Prod = -d/a",
                    "log_b(a) = ln(a)/ln(b);  a^(log_b c) = c^(log_b a)",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Find minimum value of f(x) = |x - 2| + |x - 5| + |x - 9| + |x - 15|.", "solution": "Median of {2, 5, 9, 15} spans [5, 9]. Evaluating at x = 6: |4| + |1| + |-3| + |-9| = 17.", "answer": "17"},
            {"level": "Challenge", "problem": "Find minimum of 2x + 27/x² for x > 0.", "solution": "Split 2x into x + x → Apply AM >= GM on {x, x, 27/x²}: (x + x + 27/x²)/3 >= (x·x·27/x²)^(1/3) = 27^(1/3) = 3 → Sum >= 9 (at x = 3).", "answer": "9"},
        ],
    },
    "cat_02_qa_geometry_mensuration_modern": {
        "concepts": [
            {
                "heading": "Circle Power Theorems, Inradius/Circumradius & Mass-Point Geometry",
                "paragraphs": [
                    "Mass-Point Geometry resolves triangle cevian ratios in 15 seconds without Menelaus/Ceva algebra: assign weights inversely proportional to segment lengths so levers balance (`w₁·d₁ = w₂·d₂`), sum weights at intersections (`w_mid = w₁ + w₂`), and read unknown sub-segments directly!",
                    "For ANY triangle with sides a, b, c, semiperimeter s = (a+b+c)/2, and area Delta: Inradius r = Delta / s, Circumradius R = (abc) / (4·Delta); for a Right Triangle specifically, `r = (a + b - c)/2` and `R = c / 2`!",
                ],
                "formulas": [
                    "Tangent-Secant Power Theorem: PT² = PA · PB",
                    "Intersecting Chords: PA · PB = PC · PD; Angle at center = 2 × inscribed angle",
                    "Ptolemy Cyclic Quad Theorem: AC · BD = AB·CD + BC·DA",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Find inradius and circumradius of right triangle 9-12-15.", "solution": "r = (9 + 12 - 15)/2 = 3 cm; R = 15/2 = 7.5 cm.", "answer": "r = 3, R = 7.5"},
        ],
    },
    "cat_03_varc_reading_para_summary": {
        "concepts": [
            {
                "heading": "Structural RC Filtering, Para Summary Compression & Odd-One-Out Elimination",
                "paragraphs": [
                    "In CAT VARC Para Summary (3-mark TITA/MCQ), reject any option adding NEW ideas absent in the paragraph, narrowing scope to a single illustrative example, or flipping an author's qualified modal (`often/may`) into universal dogma (`always/only`). For Odd-One-Out (no negative marks!), identify 3 sentences forming a tight coherent thread (`Topic + Elaboration + Example`) and isolate the lone sentence pivoting to an unrelated facet.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Distinguish 'Main Idea' vs 'Supporting Evidence' in Para Summary.", "solution": "Good summaries capture the thesis + primary tension/conclusion while compressing subsidiary illustrations into higher-level categories.", "answer": "Preserve thesis + tension + conclusion; drop isolated minor examples"},
        ],
    },
    "cat_04_dilr_sets_games_scheduling": {
        "concepts": [
            {
                "heading": "Set Selection Triage, Tournament Round-Robin Bounds & Maxima–Minima Grids",
                "paragraphs": [
                    "DILR rewards picking the cleanest 2–3 solvable sets in 40 minutes over getting trapped in one gnarly set! Scan 4–5 sets in 4 minutes classifying constraint rigidity: sets with explicit zero/unique sums, knockout/round-robin match counts (`n(n-1)/2` total matches in single round-robin), or Venn overlaps (`At most / At least` optimization) solve fastest.",
                    "In n-team round-robin tournaments (Win=2, Tie=1, Loss=0), EVERY match distributes exactly 2 total points, locking total league points invariant at `n(n-1)`!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "8 teams play a single round-robin tournament. Total matches and total points across league (2 pts win, 1 pt draw)?", "solution": "Matches = C(8,2) = 28. Each match awards 2 points total → Total = 56 points invariant.", "answer": "28 matches, 56 total points"},
        ],
    },
    "cat_05_xat_snap_nmat_strategy": {
        "concepts": [
            {
                "heading": "XAT Ethical Decision Matrices & SNAP/NMAT Adaptive Pacing Calculus",
                "paragraphs": [
                    "XAT Decision Making penalizes BOTH unprincipled shortcuts (ignoring legal compliance or data privacy) AND financially naive idealism (sacrificing stakeholder viability without mitigation). Choose balanced options upholding Ethical Compliance → Stakeholder Fairness → Long-Term Sustainable Action! SNAP tests 60 Qs in 60 minutes demanding <=45-sec rapid passes, whereas NMAT is non-negative adaptive where skipping/timing out incurs heavy penalties—guess cleanly on your last 2–3 NMAT items rather than leaving blanks!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Why must you NEVER leave unanswered items at section timeout in NMAT?", "solution": "NMAT penalizes unattempted questions heavier than wrong guesses (no negative marks per wrong answer).", "answer": "Submit educated guesses before NMAT timer expires"},
        ],
    },
    "cat_06_cmat_mat_mba_gdpi": {
        "concepts": [
            {
                "heading": "MBA Personal Interview Defense: 'Why MBA?', 'Why Finance/Product?' & Current-Affairs Synthesis",
                "paragraphs": [
                    "MBA Interview panels verify Self-Awareness, Clarity of Post-MBA Goals, and Coachability: bridge your exact past work/academic track record → concrete capability gap requiring formal management training (scale strategy, cross-functional leadership, financial valuation) → realistic short-term and 5-year career trajectory.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Structure a crisp 45-sec answer to 'Why MBA right after engineering?'", "solution": "Quantify technical execution wins → highlight product/business decision gap observed on user/P&L metrics → connect targeted MBA electives & clubs to product/consulting launchpad.", "answer": "Bridge Engineering depth → Business impact gap → MBA toolkit"},
        ],
    },
    "gate_01_general_aptitude_mastery": {
        "concepts": [
            {
                "heading": "GATE Spatial Fold/Rotation, Logarithmic Data Curves & High-Precision Numericals",
                "paragraphs": [
                    "GATE's 15-mark General Aptitude section regularly offers the highest score-per-minute ROI in the entire paper (~12–15/15 achievable in <=20 minutes). Spatial Aptitude (paper folding cuts, unfolded cube faces where opposite faces NEVER share an edge, 2D rotation mirror invariance) combines cleanly with Ratio/Probability/Calculus growth word problems.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "In an unfolded net cross of 6 squares (vertical strip 1-2-3-4 with 5 left of 2 and 6 right of 2), which face opposes 2?", "solution": "Skip-one-along-axis rule: 1 opposes 3, 2 opposes 4, 5 opposes 6!", "answer": "Face 4 opposes Face 2"},
        ],
    },
    "gate_02_engineering_mathematics": {
        "concepts": [
            {
                "heading": "Eigenvalues, Cayley–Hamilton Theorem, Partial Derivatives & Bayes/Expectation Calculus",
                "theorems": [
                    {
                        "name": "Trace & Determinant Spectral Identities",
                        "statement": "For any square matrix A with eigenvalues lambda_1,...,lambda_n: Sum(lambda_i) = Trace(A) and Prod(lambda_i) = Det(A). Furthermore, eigenvalues of A^k are lambda_i^k and of A^-1 (if det != 0) are 1/lambda_i.",
                        "proof": "Comparing coefficients of characteristic polynomial det(A - lambda·I) = (-1)^n [lambda^n - Tr(A)lambda^(n-1) + ... + (-1)^n Det(A)] proves both invariants identically.",
                    }
                ],
                "paragraphs": [
                    "Cayley–Hamilton proves every square matrix satisfies its own characteristic polynomial (`p(A) = 0`), turning high matrix powers `A^8` or inverse expressions `A^-1` into rapid polynomial reductions without computing 3×3 matrix multiplications repeatedly! Meanwhile Rank-Nullity `rank(A) + nullity(A) = n_cols` instantly finds solution space dimensionality for homogeneous systems `Ax = 0`.",
                    "In Vector Calculus & Probability: Gradient `grad f` points along steepest ascent; Directional Derivative along unit vector `u` = `(grad f) . u`; Poisson `E[X] = Var(X) = lambda` while Exponential `E[X] = 1/lambda` exhibits strict memorylessness `P(X > s + t | X > s) = P(X > t)`.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "A 3×3 matrix M has eigenvalues 2, -3, and Trace(M) = 4, Det(M) = -30. Find eigenvalue lambda_3 and Det(M²).", "solution": "2 + (-3) + lambda_3 = 4 → lambda_3 = 5. Check product: 2(-3)(5) = -30 ✓. Det(M²) = (Det(M))² = (-30)² = 900.", "answer": "lambda_3 = 5; Det(M²) = 900"},
        ],
    },
    "gate_03_digital_logic_coa": {
        "concepts": [
            {
                "heading": "K-Map Prime Implicants, Cache Address Mapping & Pipelining Hazard Stalls",
                "paragraphs": [
                    "Every physical memory address (`W` bits) splits cleanly across Cache lines: `[ Tag | Set/Index Bits | Block Offset ]`. Block Offset = `log₂(Block Size B)`; Index Bits = `log₂(Cache Lines / Associativity k)`; remaining MSB bits form the Tag stored in Tag RAM!",
                    "CPU Pipelining ideal speedup `k` degrades under Data Hazards (RAW solved via Operand Forwarding except Load-Use 1-stall), Control Hazards (branch penalty mitigated via delayed branching / dynamic 2-bit predictors), and Structural Hazards: `Effective CPI = Ideal CPI + Stall Cycles/Inst`.",
                ],
                "formulas": [
                    "Speedup S = T_nonpipe / (T_pipe · (1 + Stall_CPI))",
                    "IEEE-754 Single Precision (32-bit): 1 Sign + 8 Biased Exponent (bias 127) + 23 Mantissa bits",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "A 32-bit machine has a 64 KB 4-way set-associative cache with 64B blocks. Find Tag, Set, Offset bit split.", "solution": "Offset = log₂(64) = 6 bits. Total blocks = 64KB/64B = 1024 blocks → Sets = 1024/4 = 256 sets → Set = log₂(256) = 8 bits. Tag = 32 - 8 - 6 = 18 bits.", "answer": "Tag = 18 bits | Set = 8 bits | Offset = 6 bits"},
        ],
    },
    "gate_04_toc_compiler_design": {
        "concepts": [
            {
                "heading": "Chomsky Hierarchy, Closure Properties & LL(1) / LR(1) Parser Strength",
                "paragraphs": [
                    "Decidability & Closure Laws form the backbone of GATE TOC: Regular Languages are closed under virtually ALL operations (Union, Intersection, Complement, Kleene*, Reversal, Homomorphism); Context-Free Languages (CFLs) are closed under Union, Concatenation, Kleene*, Reversal—but NOT closed under Intersection or Complement (`{a^n b^n c^n}` proves non-closure)! Recursively Enumerable (RE) languages are closed under Union/Intersection but NOT Complement.",
                    "In Compiler Design, Bottom-Up parser hierarchy satisfies strict inclusion: `LL(1) ⊂ LR(0) ⊂ SLR(1) ⊂ LALR(1) ⊂ LR(1)`. Left-recursive grammars (`A -> A alpha | beta`) NEVER work in LL(1) top-down predictive parsers until factored into right recursion!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Determine whether `L = {a^p | p is prime}` is Context-Free.", "solution": "Via Parikh's Theorem (every unary CFL is regular) + Pumping Lemma on prime gaps, `{a^p | p prime}` is NOT Regular and therefore NOT Context-Free (it is Decidable/Recursive)!", "answer": "Not CFL (it is Context-Sensitive / Decidable)"},
        ],
    },
    "gate_05_cs_os_dbms_cn_integration": {
        "concepts": [
            {
                "heading": "Multi-Level Inode Disk Capacity, TCP Byte-Stream RTT & B+ Tree Node Order Calculus",
                "paragraphs": [
                    "Systems integration numericals test multi-level unit conversions cleanly: in UNIX Inode addressing, compute max file size cleanly across Direct Pointers + Single Indirect (`(B/P) × B`) + Double Indirect (`(B/P)² × B`) + Triple Indirect (`(B/P)³ × B`). In B+ Tree node sizing with Block Size `B`, Search Key `k`, Record Pointer `r`, and Block Pointer `p`: non-leaf order `n` solves `n·p + (n - 1)·k <= B`, whereas leaf max records `m` solves `p + m·(k + r) <= B`.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "With 4 KB blocks (`4096B`) and 4-byte disk pointers (`4B`), find max single-indirect + double-indirect data blocks.", "solution": "Pointers/block = 4096/4 = 1024. Single indirect = 1024 blocks (4 MB). Double indirect = 1024² = 1,048,576 blocks (4 GB).", "answer": "Single = 4 MB, Double = 4 GB"},
        ],
    },
    "gate_06_ece_ee_signals_networks_control": {
        "concepts": [
            {
                "heading": "Routh–Hurwitz Stability Criteria, Bode Gain/Phase Margins & Nyquist Sampling",
                "paragraphs": [
                    "Routh–Hurwitz checks continuous LTI stability (`All closed-loop poles strictly in Left Half Plane`) algebraically from characteristic polynomial coefficients without solving roots: every entry in the Routh first column must be non-zero and strictly positive! Sign changes equal exact count of RHP poles.",
                    "In Signals & Systems: Nyquist-Shannon guarantees alias-free perfect reconstruction of a bandlimited signal of max frequency `f_m` iff sampling rate `f_s >= 2·f_m`. Region of Convergence (ROC) of causal right-sided Laplace signals always lies to the RIGHT of the rightmost pole.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Check stability via Routh for `s³ + 4s² + s + 6 = 0`.", "solution": "Row s³:[1, 1]; Row s²:[4, 6]; Row s¹:[(4×1 - 1×6)/4 = -0.5, 0]; Row s⁰:[6]. First column signs `+ + - +` show 2 sign changes → 2 unstable RHP poles!", "answer": "Unstable (2 poles in RHP)"},
        ],
    },
    "jee_01_physics_mechanics_laws_energy": {
        "concepts": [
            {
                "heading": "Virtual Work String Constraints, Pseudo-Forces & Differential Equations of Motion",
                "theorems": [
                    {
                        "name": "Virtual Work / String Inextensibility Constraint",
                        "statement": "In any system of ideal massless, inextensible strings and smooth pulleys, Sum(T_vec . a_vec) = 0 and Sum(T_vec . v_vec) = 0 across all moving blocks.",
                        "proof": "Internal tension forces form action-reaction pairs acting across fixed-length segments whose net string-length change dL = 0 throughout motion.",
                    }
                ],
                "paragraphs": [
                    "Whenever a particle accelerates inside a moving lift or wedge frame with acceleration `a_frame`, apply the fictitious pseudo-force `-m · a_frame` opposite to frame acceleration—ensuring Newton's 2nd Law `F_real + F_pseudo = m · a_rel` AND Work-Energy Theorem `W_real + W_pseudo = Delta K_rel` remain strictly exact!",
                    "In Conservative Force Fields (`F = -grad U`), equilibrium occurs where `dU/dx = 0`: Stable equilibrium holds at local minima (`d²U/dx² > 0`), Unstable at local maxima (`d²U/dx² < 0`), and Neutral where `U` stays flat.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Challenge", "problem": "Find minimum horizontal acceleration `a` of a smooth wedge of angle `theta` to hold a block stationary on it.", "solution": "In wedge frame, pseudo-force `m·a` pushes block into incline. Parallel balance: `m·a·cos(theta) = m·g·sin(theta)` → `a = g · tan(theta)`.", "answer": "a = g tan(theta)"},
        ],
    },
    "jee_02_physics_rotation_gravitation": {
        "concepts": [
            {
                "heading": "Instantaneous Axis of Rotation (IAOR), Angular Momentum Conservation & Kepler Ellipses",
                "paragraphs": [
                    "Any rigid body in pure rolling on a stationary ground has ZERO velocity at the bottom contact point (`v_p = v_cm - wR = 0`), making that contact point its Instantaneous Axis of Rotation (IAOR)! Computing `K_total = (1/2) I_contact w²` directly merges translational and rotational kinetic energies seamlessly.",
                    "Angular Momentum `L = I_cm w + m (r_cm × v_cm)` conserves about ANY fixed point `O` whenever net external torque about `O` vanishes (`Sum tau_O = 0`)—even when linear momentum is NOT conserved (e.g., rod hinged at one end struck by a bullet!). In Gravitation, Gravitational Self-Energy of a uniform solid sphere of mass M, radius R equals `-3GM² / (5R)`.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Find acceleration due to gravity g' at depth d = R/2 inside uniform Earth vs height h = R above surface.", "solution": "Inside: `g' = g(1 - d/R) = g/2`. Above: `g'' = g / (1 + h/R)² = g / 4`.", "answer": "Depth R/2: g/2; Height R: g/4"},
        ],
    },
    "jee_03_physics_thermo_optics": {
        "concepts": [
            {
                "heading": "First Law Molar Heat Capacities, Polytropic Processes & YDSE Interference",
                "paragraphs": [
                    "For an ideal gas undergoing any general polytropic process `P·V^n = const`, effective molar specific heat satisfies `C = C_v + R / (1 - n)`, bridging Isobaric (`n=0 -> C_p`), Isochoric (`n->inf -> C_v`), Isothermal (`n=1 -> +/-inf`), and Adiabatic (`n=gamma -> C=0`) in one unified equation!",
                    "In Young's Double Slit Experiment (YDSE), path difference `Delta x = d sin theta ≈ y·d / D` yields fringe width `beta = lambda·D / d` independent of fringe order! Submerging the setup in refractive medium `mu` shrinks wavelength to `lambda / mu`, compressing fringe width to `beta / mu`; inserting a thin glass slab `(mu, t)` shifts central maximum toward that slit by `(mu - 1)·t·D / d`.",
                ],
                "formulas": [
                    "Carnot Efficiency eta = 1 - T_c / T_h (temperatures STRICTLY in Kelvin!)",
                    "Resultant Intensity in YDSE: I = I₁ + I₂ + 2√(I₁·I₂) cos(phi); if I₁=I₂=I₀ -> I = 4I₀ cos²(phi/2)",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Compute RMS speed ratio of H₂ (M=2) at 300K to O₂ (M=32) at 600K.", "solution": "v_rms = √(3RT/M) → ratio = √((300/2)/(600/32)) = √(150 / 18.75) = √8 = 2√2.", "answer": "2√2 : 1"},
        ],
    },
    "jee_04_physics_electromagnetism_modern": {
        "concepts": [
            {
                "heading": "Gauss Law Flux Symmetry, RC Transient Decay, Faraday EMI & Bohr–Photoelectric Quantization",
                "paragraphs": [
                    "Gauss's Law `oint E . dA = Q_enclosed / eps_0` computes symmetric fields effortlessly ONLY for Spherical, Infinite Cylindrical, and Infinite Planar charge distributions—Notice `E` on a Gaussian surface depends on ALL charges everywhere, whereas NET FLUX depends strictly on Q_enclosed! Inside a conductor in electrostatics, `E = 0` everywhere inside bulk.",
                    "In RC circuits during charging, capacitor voltage rises as `V_c(t) = E(1 - e^(-t/RC))` (at `t = 0` an uncharged capacitor acts as a SHORT CIRCUIT; as `t -> infinity`, steady-state capacitor acts as an OPEN CIRCUIT!). Under Modern Physics, Photoelectric stopping potential obeys `e·V_s = h·nu - Phi_0` (`Slope = h/e` universal constant independent of target metal!).",
                ],
                "formulas": [
                    "Force on moving charge Lorentz Law: F = q(E + v × B); Radius in B-field R = mv / (qB)",
                    "De Broglie Wavelength lambda = h / √(2m·e·V); Photoelectric Cutoff threshold lambda_0 = hc / Phi_0",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Calculate de Broglie wavelength of an electron accelerated across 100 V.", "solution": "Using electron shortcut `lambda (Å) ≈ 12.27 / √V`: `12.27 / √100 = 1.227 Å`.", "answer": "1.227 Å (0.1227 nm)"},
        ],
    },
    "jee_05_chemistry_physical": {
        "concepts": [
            {
                "heading": "Chemical Kinetics Arrhenius Rates, Gibbs Free Energy & Nernst Electrochemistry",
                "paragraphs": [
                    "Distinguish Reaction Order cleanly by Half-Life dependence on initial concentration `[A]_0`: Zero-order `t_{1/2} = [A]_0 / (2k)` (scales linearly with `[A]_0`), First-order `t_{1/2} = ln(2)/k = 0.693/k` (strictly independent of `[A]_0`!), Second-order `t_{1/2} = 1/(k[A]_0)`.",
                    "At equilibrium, `Delta G = 0` gives `Delta G° = -R·T ln(K_eq) = -n·F·E°_cell`, linking Thermodynamics, Equilibrium, and Nernst Electrochemistry directly (`E_cell = E°_cell - (0.0591/n) log₁₀(Q)` at 298 K).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "A first-order reaction completes 75% in 60 minutes. Find time for 93.75% completion.", "solution": "75% = 2 half-lives → t_{1/2} = 30 min. Remaining 6.25% = (1/2)^4 → 4 half-lives = 120 minutes.", "answer": "120 minutes"},
        ],
    },
    "jee_06_chemistry_organic": {
        "concepts": [
            {
                "heading": "Electronic Effects (Inductive/Resonance/Hyperconjugation), SN1/SN2/E1/E2 & Stereochemistry",
                "paragraphs": [
                    "Carbocation stability ranks strictly via Resonance (+M/+R > Allyl/Benzyl) > Hyperconjugation (`alpha-H` count: 3° > 2° > 1° > CH₃+) > Inductive (`+I` donates, `-I` destabilizes); Carbanions invert stability completely (`1° > 2° > 3°` stabilized by `-I/-R`).",
                    "SN2 proceeds in ONE concerted step with Backside Attack & Walden Inversion (`CH₃X > 1° > 2° >> 3°`, favored by Polar Aprotic DMSO/DMF/Acetone and strong nucleophiles); SN1 proceeds in TWO steps via Planar Carbocation intermediate giving Racemization (`3° > 2° > 1°`, favored by Polar Protic H₂O/EtOH).",
                ],
                "table": {
                    "headers": ["Mechanism", "Kinetics & Stereochemistry", "Best Substrate & Solvent"],
                    "rows": [
                        ["SN2", "Rate = k[Sub][Nuc]; 100% Walden Inversion", "Methyl / 1° halide + Strong Nuc + Polar Aprotic (DMSO)"],
                        ["SN1", "Rate = k[Sub]; Carbocation rearrangement + Racemization", "3° / Benzyl / Allyl + Weak Nuc + Polar Protic (H₂O)"],
                        ["E2", "Anti-periplanar concerted; Zaitsev (Hoffmann if bulky KOtBu)", "2°/3° + Strong Base + Heat"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Compare solvolysis rate of `(CH₃)₃C-Br` vs `CH₃-CH₂-Br` in aqueous ethanol.", "solution": "Aqueous ethanol favors SN1 via carbocation stability: `3° t-butyl cation` (9 alpha-H hyperconjugation) forms orders of magnitude faster than `1° ethyl`.", "answer": "(CH₃)₃C-Br reacts faster via SN1"},
        ],
    },
    "jee_07_chemistry_inorganic": {
        "concepts": [
            {
                "heading": "VSEPR Hybridization Shapes, MOT Bond Order (N₂ vs O₂) & Crystal Field Splitting (CFT)",
                "paragraphs": [
                    "Compute steric number `SN = 0.5 · (V + M - C + A)` instantaneously (`V` = central valence e⁻, `M` = monovalent atoms H/F/Cl, `C` = cation charge, `A` = anion charge) to read hybridization and lone pairs without memorizing 100 molecules! Under Molecular Orbital Theory (`sigma_{2pz}` lies ABOVE `pi_{2px}, pi_{2py}` up to `N₂` <=14 e⁻, and flips BELOW starting at `O₂/F₂` >=15 e⁻!), explaining why `O₂` has 2 unpaired `pi*` electrons (Paramagnetic) with Bond Order 2.0.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Find hybridization & geometry of `XeF₄` and `IF₇`.", "solution": "XeF₄: SN = 0.5(8 + 4) = 6 (`sp³d²`, 4 BP + 2 LP → Square Planar). IF₇: SN = 0.5(7 + 7) = 7 (`sp³d³`, 7 BP → Pentagonal Bipyramidal).", "answer": "XeF₄: sp³d² Square Planar; IF₇: sp³d³ Pentagonal Bipyramidal"},
        ],
    },
    "jee_08_mathematics_calculus_coord_algebra": {
        "concepts": [
            {
                "heading": "King's Property Definite Integration, Conic Tangency Conditions & Vectors/3D Skew Lines",
                "theorems": [
                    {
                        "name": "King's Property in Definite Integrals",
                        "statement": "Integral_a^b f(x) dx = Integral_a^b f(a + b - x) dx.",
                        "proof": "Substitute `t = a + b - x` (`dx = -dt`), reversing limits from `b..a` back to `a..b` directly.",
                    }
                ],
                "paragraphs": [
                    "Over 40% of JEE Definite Integration evaluates instantaneously by adding `I + I_king`, collapsing ugly trigonometric denominators (`sin^n x / (sin^n x + cos^n x)`) directly into `(b - a)/2`! In Differential Calculus, L'Hôpital's rule resolves `0/0` or `inf/inf` indeterminate limits quickly alongside Taylor Series (`e^x`, `sin x`, `ln(1+x)`).",
                    "In 3D Geometry, shortest distance between two skew lines `r = a₁ + lam·b₁` and `r = a₂ + mu·b₂` equals `|(a₂ - a₁) . (b₁ × b₂)| / |b₁ × b₂|`!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Evaluate Integral_0^(pi/2) √(sin x) / (√(sin x) + √(cos x)) dx.", "solution": "Apply King's property `x -> pi/2 - x` transforming `sin x <-> cos x`. Adding `2I = Integral_0^(pi/2) 1 dx = pi/2` → `I = pi/4`.", "answer": "π / 4"},
        ],
    },
    "neet_01_cell_biology_biomolecules_division": {
        "concepts": [
            {
                "heading": "Endomembrane System, Enzyme Michaelis–Menten Inhibition & Meiosis-I DNA Ploidy Accounting",
                "paragraphs": [
                    "Every eukaryotic organelle tracks precisely by membrane count: Double membrane (`Nucleus, Mitochondria, Chloroplast`), Single membrane (`ER, Golgi, Lysosome, Vacuole, Peroxisome`), and Membraneless (`Ribosomes 70S/80S, Centrosome/Centriole, Nucleolus`).",
                    "Track Chromosome Number (`2n`) vs DNA Content (`2C`) carefully across Interphase & Division: during S-phase (`Synthesis`), DNA doubles `2C -> 4C` while chromosome count remains strictly UNCHANGED (`2n` — joined sister chromatids at one centromere)! Crossing over via **Recombinase** happens strictly during **Pachytene** of Prophase I, with chiasmata X-structures visible during **Diplotene**.",
                ],
                "table": {
                    "headers": ["Inhibition Type", "Binding Site", "Effect on K_m and V_max"],
                    "rows": [
                        ["Competitive (e.g., Malonate vs Succinate)", "Active site (resembles substrate)", "K_m INCREASES; V_max UNCHANGED (overcome by excess [S])"],
                        ["Non-Competitive", "Allosteric site (E or ES)", "K_m UNCHANGED; V_max DECREASES"],
                        ["Uncompetitive", "Only ES complex", "Both K_m and V_max DECREASE proportionally"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "A diploid cell has 2n = 16 chromosomes and 2C = 20 pg DNA in G1. Find chromosome count and DNA amount in G2 and after Meiosis I.", "solution": "G2 (post S-phase): Chromosomes = 16, DNA = 40 pg (4C). Post Meiosis-I (reductional): Chromosomes halve to 8 (n), DNA = 20 pg (2C).", "answer": "G2: 16 chr, 40 pg; Post Meiosis-I: 8 chr, 20 pg"},
        ],
    },
    "neet_02_human_physiology_cardiac_respiratory": {
        "concepts": [
            {
                "heading": "Bohr Oxyhemoglobin Shift, Cardiac Cycle Volumes (CO = SV × HR) & ECG Wave Correlates",
                "paragraphs": [
                    "Respiratory gas exchange tracks Spirometric Volumes: Tidal Volume `TV ≈ 500 mL`, Inspiratory Reserve `IRV ≈ 2500-3000 mL`, Expiratory Reserve `ERV ≈ 1000-1100 mL`, Residual Volume `RV ≈ 1100-1200 mL` (Vital Capacity `VC = IRV + TV + ERV`; Total Lung Capacity `TLC = VC + RV`). High `pCO₂`, high `[H⁺]` (low pH), and high temperature shift the Oxyhemoglobin dissociation curve RIGHT (**Bohr Effect**), unloading O₂ rapidly into metabolically active tissues!",
                    "Cardiac Output `CO = Stroke Volume (~70 mL) × Heart Rate (~72 bpm) ≈ 5040 mL/min`. On standard ECG: **P-wave** = Atrial Depolarization, **QRS complex** = Ventricular Depolarization (`Lub` first heart sound S1 at AV closure), **T-wave** = Ventricular Repolarization (`Dub` second sound S2 at Semilunar closure).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "If End-Diastolic Volume (EDV) = 130 mL and End-Systolic Volume (ESV) = 50 mL at 75 bpm, compute Cardiac Output.", "solution": "SV = EDV - ESV = 130 - 50 = 80 mL. CO = 80 × 75 = 6000 mL/min = 6 L/min.", "answer": "6.0 L/min"},
        ],
    },
    "neet_03_human_physiology_neural_endocrine": {
        "concepts": [
            {
                "heading": "Counter-Current Renal Concentration, Sarcomere Sliding Filaments & Hypothalamic Axes",
                "paragraphs": [
                    "Human nephrons establish medullary hyperosmolarity (`300 -> 1200 mOsmol/L`) via Counter-Current Multiplication between Loop of Henle limbs and Vasa Recta: Descending limb is permeable strictly to WATER (concentrating filtrate), while Ascending limb is impermeable to water and actively pumps out NaCl! ADH (Vasopressin) inserts Aquaporin-2 channels in DCT/Collecting Duct, whereas Aldosterone promotes Na⁺ reabsorption and K⁺ excretion.",
                    "During skeletal muscle contraction, **I-band (isotropic actin)** and **H-zone** shorten symmetrically while **A-band (anisotropic myosin)** length remains strictly CONSTANT!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Compare Peptide Hormones (Insulin, FSH) vs Steroid/Thyroid Hormones (Cortisol, Estrogen, T₃/T₄).", "solution": "Peptides bind cell-surface membrane receptors generating second messengers (cAMP, IP₃, Ca²⁺); Steroids/Iodothyronines cross lipid bilayers directly to regulate nuclear gene transcription!", "answer": "Peptide: Membrane receptor + 2nd messenger; Steroid: Intracellular nuclear receptor"},
        ],
    },
    "neet_04_genetics_molecular_evolution": {
        "concepts": [
            {
                "heading": "Lac Operon Inducible Regulation, Hardy–Weinberg Equilibrium & Chargaff Base Ratios",
                "paragraphs": [
                    "Chargaff's Laws govern ALL double-stranded DNA: `%A == %T`, `%G == %C`, and `A + G == T + C` (`Purines / Pyrimidines = 1.0`, though `(A+T)/(G+C)` varies across species!). Note DNA replication runs strictly `5' -> 3'` continuously on the Leading strand and discontinuously via Okazaki fragments on the Lagging strand.",
                    "Under Hardy–Weinberg Equilibrium (`p + q = 1`, `p² + 2pq + q² = 1`), no Mutation, Gene Flow, Genetic Drift, Selective Mating, or Natural Selection occurs—allele frequencies stay constant across generations!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "In a Hardy-Weinberg population, 9% show recessive phenotype `aa`. Find carrier heterozygote percentage (`2pq`).", "solution": "q² = 0.09 → q = 0.30 → p = 0.70. Carrier frequency = 2pq = 2(0.70)(0.30) = 0.42 = 42%.", "answer": "42% carriers (2pq = 0.42)"},
        ],
    },
    "neet_05_plant_physiology_photosynthesis": {
        "concepts": [
            {
                "heading": "C3 Calvin vs C4 Hatch–Slack Kranz Anatomy, Chemiosmotic ATP Synthesis & PGR Antagonisms",
                "paragraphs": [
                    "To fix ONE molecule of CO₂, C3 plants consume `3 ATP + 2 NADPH` (`18 ATP + 12 NADPH` per Glucose!). C4 plants (Maize, Sugarcane, Sorghum) eliminate wasteful RuBisCO Photorespiration via **Kranz Anatomy**: Mesophyll cells employ **PEPcase** (which lacks oxygenase affinity!) to form 4C Oxaloacetate → Malate, shuttling concentrated CO₂ into Bundle Sheath cells where RuBisCO runs C3 cleanly (paying 2 extra ATP/CO₂ → `30 ATP + 12 NADPH` per Glucose).",
                ],
                "table": {
                    "headers": ["Plant Growth Regulator", "Primary Physiological Actions", "Antagonist / Classic NEET Cue"],
                    "rows": [
                        ["Auxin (IAA)", "Apical dominance, rooting, phototropism, 2,4-D dicot herbicide", "Cytokinin promotes lateral bud outgrowth"],
                        ["Gibberellin (GA₃)", "Bolting (rosette elongation), malt brewing, delays senescence", "ABA induces dormancy & stomatal closure under stress"],
                        ["Ethylene (Gaseous)", "Triple response, fruit ripening, femaleness in cucumber", "Breaks seed/bud dormancy rapidly"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Why does 2,4-D kill broad-leaved dicot weeds selectively without harming monocot wheat fields?", "solution": "Synthetic auxin 2,4-D selectively disrupts dicot meristematic growth at agricultural concentrations.", "answer": "Dicot-selective synthetic auxin herbicide"},
        ],
    },
    "neet_06_reproduction_biotechnology": {
        "concepts": [
            {
                "heading": "7-Celled 8-Nucleate Embryo Sac, Menstrual Hormone Peaks & pBR322 Recombinant Selection",
                "paragraphs": [
                    "Angiosperm Double Fertilization fuses haploid male gamete (`n`) + Egg (`n`) -> Diploid Zygote (`2n`), and second male gamete (`n`) + 2 Polar Nuclei (`n + n`) -> **Triploid Primary Endosperm Nucleus (`3n`)**! Notice standard Polygonum Embryo Sac has **7 Cells and 8 Nuclei** (3 Antipodals + 2 Synergids + 1 Egg + 1 large Central Cell holding 2 Polar Nuclei).",
                    "In Recombinant DNA `pBR322`: inserting a foreign gene inside the **Tetracycline-resistance (`tet^R`) gene** at `BamHI`/`SalI` causes **Insertional Inactivation**—recombinants grow on Ampicillin (`amp^R` intact) but DIE on Tetracycline!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "After 30 PCR cycles starting from 1 dsDNA copy, how many amplified DNA molecules exist?", "solution": "N = N_0 × 2^n = 1 × 2^30 ≈ 1.07 billion copies! Note Taq Polymerase from Thermus aquaticus stays thermostable at 94°C denaturation.", "answer": "2^30 (~1 billion) DNA molecules"},
        ],
    },
    "neet_07_ecology_biodiversity": {
        "concepts": [
            {
                "heading": "Verhulst–Pearl Logistic Curve, Ecological Pyramids & Species–Area Power Law",
                "paragraphs": [
                    "Population growth transitions from Exponential `dN/dt = rN` (J-curve under unlimited resources) to Verhulst–Pearl Logistic `dN/dt = rN((K - N)/K)` (Sigmoid S-curve plateauing at Carrying Capacity `K`, peaking growth speed strictly at `N = K/2`).",
                    "Pyramid of **ENERGY is ALWAYS UPRIGHT** (Lindeman 10% trophic transfer law; ~90% lost as heat/respiration); Pyramid of **BIOMASS is INVERTED in marine aquatic ecosystems** (fast-reproducing phytoplankton standing crop outweighs less vs heavier zooplankton biomass!).",
                ],
                "formulas": [
                    "Species-Area Relationship (Humboldt): S = C · A^Z  (log S = log C + Z log A)",
                    "Z normally 0.1–0.2; rises to 0.6–1.2 across entire continents (frugivorous birds/mammals ~1.15)",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "If producers trap 20,000 J of energy, how much reaches Tertiary Consumers (4th trophic level)?", "solution": "Primary Consumers = 2000 J → Secondary = 200 J → Tertiary = 20 J (by 10% law at each transfer!).", "answer": "20 J"},
        ],
    },
    "neet_08_physics_chemistry_medical_numericals": {
        "concepts": [
            {
                "heading": "Rapid Dimensional Checking, Lens-Mirror Sign Conventions & Henderson Buffer Formulas",
                "paragraphs": [
                    "NEET Physics & Physical Chemistry score fast through unit/dimensional elimination AND clean standard-case ratios: Lensmaker formula `1/f = (n_2/n_1 - 1)(1/R_1 - 1/R_2)` explains immediately why a convex glass lens (`n=1.5`) dipped in CS₂ (`n=1.65 > 1.5`) behaves as a DIVERGING lens! In Buffer Chemistry, Acidic Buffer pH obeys Henderson–Hasselbalch `pH = pK_a + log₁₀([Salt]/[Acid])` (when `[Salt] == [Acid]`, `pH == pK_a` identically!).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "A convex glass lens (`n=1.5`) has focal length `f = +20 cm` in air. Find `f` when immersed in water (`n=4/3`).", "solution": "(n_g/n_air - 1) = 0.5; (1.5/(4/3) - 1) = (9/8 - 1) = 1/8. Since ratio drops 4× (`0.5 -> 0.125`), focal length increases 4× → `+80 cm`!", "answer": "+80 cm"},
        ],
    },
}
