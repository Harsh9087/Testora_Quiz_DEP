"""JEE Main & Advanced Preparation Study Notes (8 Complete Modules)."""

_JEE_REF = [
    "NTA JEE Main Official Portal & Syllabus - https://jeemain.nta.nic.in (Verified 2026-12-05)",
    "NCERT Class 11 & 12 Physics, Chemistry, Mathematics - https://ncert.nic.in",
    "Testora Quiz Engineering Entrance Notes - https://testoraquiz.com",
]

NOTES = [
    {
        "slug": "jee_01_physics_mechanics_laws_energy",
        "title": "JEE Physics: Kinematics, Newton's Laws, Friction & Work-Energy Theorem",
        "category": "jee_prep",
        "category_display": "JEE Main & Advanced",
        "subcategory": "JEE Physics",
        "exam_name": "JEE Main & Advanced",
        "subject": "Physics",
        "topic": "Mechanics & Energy",
        "difficulty": "Hard",
        "description": "Master 1D/2D projectile trajectories, constraint string/wedge relations, static vs kinetic friction cones, pseudo-forces, and Work-Energy + Momentum conservation.",
        "prerequisites": "Basic vectors, differentiation & integration.",
        "syllabus_weightage": "Highest frequency Mechanics foundation (~15-18% of JEE Physics).",
        "diagram_nodes": ["Isolate Free Body", "Choose Inertial/Non-Inertial", "Resolve Components", "Apply F=ma or Work-Energy", "Check Friction Max <= uN"],
        "diagram_title": "Free Body Diagram & Work-Energy Solver Pipeline",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "JEE MAIN",
        "badge_color": "blue",
        "display_order": 70,
        "learning_objectives": [
            "Draw clean FBDs and apply string tension virtual-work constraint Sum(T . v) = 0.",
            "Verify static friction bounds (`f <= mu_s * N`) rather than blindly substituting `mu_s * N`!",
            "Solve variable-force & vertical circular motion using Work-Energy Theorem cleanly."
        ],
        "concepts": [
            {
                "heading": "Projectile Motion, Constraints & Work-Energy Principles",
                "paragraphs": [
                    "In friction problems, Static Friction is self-adjusting up to f_max = mu_s * N: compute the required force first; ONLY if required > f_max does slipping start and Kinetic Friction f_k = mu_k * N apply!",
                    "Work-Energy Theorem W_all = Delta K holds universally in EVERY reference frame (provided pseudo-force work is included inside non-inertial frames)."
                ],
                "formulas": [
                    "Projectile: Range R = (u^2 sin 2*theta)/g; Max Height H = (u^2 sin^2 theta)/(2g)",
                    "Trajectory Equation: y = x tan(theta) - (g * x^2) / (2 * u^2 * cos^2(theta))",
                    "Vertical Loop Minimum Bottom Speed = sqrt(5 * g * R); Top Speed = sqrt(g * R)"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "A 4 kg block sits on a horizontal rough floor (mu_s = 0.4, mu_k = 0.3, g = 10 m/s^2). A 10 N horizontal force pulls it. Find friction force.", "solution": "f_max = mu_s * N = 0.4 * 40 = 16 N. Applied 10 N < 16 N -> block stays at rest -> Static friction equals strictly 10 N!", "answer": "10 N (block does not slip)"}
        ],
        "common_mistakes": [
            "Setting static friction = mu_s * N even when applied pull is smaller than limiting friction!"
        ],
        "shortcuts_tips": [
            "At complementary launch angles theta and (90 - theta), projectile Ranges are IDENTICAL while H1*H2 = R^2 / 16."
        ],
        "practice_questions": [
            {"question": "Minimum speed at lowest point of a vertical circle of radius R for a mass on a light string to complete full circle:", "options": ["sqrt(2gR)", "sqrt(3gR)", "sqrt(5gR)", "sqrt(gR)"], "answer": "sqrt(5gR)", "explanation": "Top requires Tension>=0 -> v_top >= sqrt(gR); energy conservation gives v_bottom^2 = gR + 4gR = 5gR."},
            {"question": "Projectile horizontal range is R at angle 15 deg with fixed speed u. Which other angle yields identical horizontal range R?", "options": ["30 deg", "45 deg", "60 deg", "75 deg"], "answer": "75 deg", "explanation": "sin(2*theta) gives identical values for theta and 90 - theta -> 90 - 15 = 75 deg."}
        ],
        "revision_summary": [
            "Static friction <= mu_s * N (check before assuming motion).",
            "W_all = Delta K universally."
        ],
        "references": _JEE_REF
    },
    {
        "slug": "jee_02_physics_rotation_gravitation",
        "title": "JEE Physics: Rotational Dynamics, Moment of Inertia, Rolling & Gravitation",
        "category": "jee_prep",
        "category_display": "JEE Main & Advanced",
        "subcategory": "JEE Physics",
        "exam_name": "JEE Main & Advanced",
        "subject": "Physics",
        "topic": "Rotation & Gravitation",
        "difficulty": "Hard",
        "description": "Master Parallel & Perpendicular Axis Theorems, Angular Momentum Conservation (L = I*w + m r x v), Pure Rolling down an incline, Kepler's laws, and Escape/Orbital velocities.",
        "prerequisites": "Mechanics Work-Energy and cross products.",
        "syllabus_weightage": "High-differentiator JEE topic (~10-12% weightage).",
        "diagram_nodes": ["Choose Axis/COM", "Compute I via Theorems", "Check External Torque", "Pure Rolling v=wR", "Conserve L / Energy"],
        "diagram_title": "Rigid Body Rolling & Angular Momentum Check",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "ADVANCED",
        "badge_color": "purple",
        "display_order": 71,
        "learning_objectives": [
            "Apply Parallel Axis I = I_cm + M*d^2 cleanly (ALWAYS from COM axis!).",
            "Compute Pure Rolling incline acceleration a = g*sin(theta) / (1 + k^2/R^2).",
            "Relate Escape speed v_esc = sqrt(2)*v_orb and Gravitational binding energies cleanly."
        ],
        "concepts": [
            {
                "heading": "Moments of Inertia, Rolling Incline & Orbital Mechanics",
                "paragraphs": [
                    "Pure rolling down a fixed incline of angle theta needs zero slipping (`a_cm = alpha * R`, `v_cm = omega * R`). Static friction performs ZERO net work during pure rolling, so mechanical energy conserves cleanly!",
                    "Notice smaller `I / (mR^2) = beta` means faster translational speed down an incline: Solid Sphere (2/5) beats Solid Cylinder/Disc (1/2) beats Hollow Sphere (2/3) beats Ring (1)."
                ],
                "formulas": [
                    "Pure Rolling Acceleration down incline: a = (g sin theta) / (1 + I_cm / (m R^2))",
                    "Orbital Speed near surface: v_0 = sqrt(GM/R); Escape Speed v_e = sqrt(2GM/R)"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "A solid sphere (I = 2/5 mR^2) rolls without slipping down a 30 deg incline (g = 10 m/s^2). Find acceleration.", "solution": "a = (10 * sin30) / (1 + 2/5) = 5 / (7/5) = 25/7 ~= 3.57 m/s^2.", "answer": "25/7 m/s^2"}
        ],
        "common_mistakes": [
            "Applying Parallel Axis Theorem I_B = I_A + M*d^2 between two NON-COM axes directly—one axis MUST pass through Center of Mass!"
        ],
        "shortcuts_tips": [
            "Radius of gyration ratio beta = k^2/R^2: Ring=1, Disc=1/2, HollowSphere=2/3, SolidSphere=2/5."
        ],
        "practice_questions": [
            {"question": "Released simultaneously from top of an incline in pure rolling, which reaches bottom FIRST?", "options": ["Hollow Ring", "Solid Disc", "Solid Sphere", "Hollow Sphere"], "answer": "Solid Sphere", "explanation": "Solid Sphere has lowest I/(mR^2) = 2/5, maximizing linear acceleration."},
            {"question": "Ratio of Escape Velocity to near-Earth Orbital Velocity is:", "options": ["1", "sqrt(2)", "2", "1/sqrt(2)"], "answer": "sqrt(2)", "explanation": "sqrt(2GM/R) / sqrt(GM/R) = sqrt(2)."}
        ],
        "revision_summary": [
            "Parallel Axis theorem anchors strictly at COM.",
            "Pure rolling static friction does zero work."
        ],
        "references": _JEE_REF
    },
    {
        "slug": "jee_03_physics_thermo_optics",
        "title": "JEE Physics: Thermodynamics, KTG, Wave Optics & Ray Optics",
        "category": "jee_prep",
        "category_display": "JEE Main & Advanced",
        "subcategory": "JEE Physics",
        "exam_name": "JEE Main & Advanced",
        "subject": "Physics",
        "topic": "Thermodynamics & Optics",
        "difficulty": "Intermediate",
        "description": "Master First Law (Delta Q = Delta U + W) sign conventions, Carnot cycle efficiency, KTG RMS/deg-of-freedom speeds, Mirror/Lens formulas, Total Internal Reflection, and YDSE fringes.",
        "prerequisites": "Ideal gas law and trigonometry.",
        "syllabus_weightage": "Consistently high-scoring ~14-18% of JEE Main Physics.",
        "diagram_nodes": ["Sign Convention Physics", "First Law dQ=dU+dW", "Gamma = 1 + 2/f", "Lens/Mirror Sign (f)", "YDSE Beta = lam*D/d"],
        "diagram_title": "Thermodynamics & Optics Key Identities",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 72,
        "learning_objectives": [
            "Track Physics sign convention (`W_by_gas > 0` during expansion) cleanly vs Chemistry.",
            "Calculate degrees of freedom f, Cp, Cv, gamma, and polytropic molar heat C = Cv + R/(1-n).",
            "Apply Lensmaker's formula & Young's Double Slit Experiment (YDSE) shift cleanly."
        ],
        "concepts": [
            {
                "heading": "Thermal Processes, Carnot & Optical Interference",
                "paragraphs": [
                    "In Physics, dQ = dU + dW where dW = P dV is work done BY the gas (+ on expansion). Internal energy of an ideal gas depends strictly on Temperature ONLY: Delta U = n * Cv * Delta T in EVERY process (isobaric, isothermal, adiabatic, or irreversible!).",
                    "In YDSE, fringe width beta = lambda * D / d remains constant everywhere in paraxial regime; inserting a glass slab of thickness t and index mu shifts central bright fringe by (mu - 1)*t * D / d toward the slab side."
                ],
                "formulas": [
                    "Ideal Gas Degrees of Freedom: Monoatomic f=3 (gamma=5/3), Diatomic rigid f=5 (gamma=7/5)",
                    "Carnot Efficiency eta = 1 - T_cold / T_hot (Temperatures strictly in KELVIN!)",
                    "Lens Formula: 1/v - 1/u = 1/f; Mirror Formula: 1/v + 1/u = 1/f"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "A Carnot engine operates between 327 deg C and 27 deg C. Find max theoretical efficiency.", "solution": "T_hot = 327 + 273 = 600 K, T_cold = 27 + 273 = 300 K -> eta = 1 - 300/600 = 50%.", "answer": "50%"}
        ],
        "common_mistakes": [
            "Plugging Celsius temperatures directly into Carnot or Ideal Gas formulas without converting to Kelvin (+273.15)."
        ],
        "shortcuts_tips": [
            "Adiabatic PV slope (-gamma P/V) is always strictly STEEPER than Isothermal slope (-P/V)!"
        ],
        "practice_questions": [
            {"question": "Adiabatic exponent gamma = Cp/Cv for a monoatomic ideal gas (e.g., He, Ar):", "options": ["1.4", "1.67 (5/3)", "1.33", "1.2"], "answer": "1.67 (5/3)", "explanation": "f = 3 -> gamma = 1 + 2/3 = 5/3 ~= 1.67."},
            {"question": "In YDSE, if slit separation `d` is halved and wavelength is unchanged, fringe width beta:", "options": ["Halves", "Doubles", "Quadruples", "Unchanged"], "answer": "Doubles", "explanation": "beta = lambda*D / d is inversely proportional to d."}
        ],
        "revision_summary": [
            "Always convert Thermal T to Kelvin.",
            "Delta U = n * Cv * Delta T holds for every ideal gas path."
        ],
        "references": _JEE_REF
    },
    {
        "slug": "jee_04_physics_electromagnetism_modern",
        "title": "JEE Physics: Electrostatics, Current Electricity, Magnetism & Modern Physics",
        "category": "jee_prep",
        "category_display": "JEE Main & Advanced",
        "subcategory": "JEE Physics",
        "exam_name": "JEE Main & Advanced",
        "subject": "Physics",
        "topic": "Electromagnetism & Modern Physics",
        "difficulty": "Hard",
        "description": "Master Gauss's Law symmetry, Capacitor dielectrics (battery connected vs disconnected), Kirchhoff/Wheatstone circuits, Biot-Savart/Ampere/Faraday EMI, Photoelectric effect, and Bohr/Nuclear decay.",
        "prerequisites": "Vectors and basic integration.",
        "syllabus_weightage": "Over 35-40% of JEE Physics marks across Electrostatics, Circuits, Magnetism & Modern Physics.",
        "diagram_nodes": ["Gaussian Symmetry", "Battery Connected V=Const", "Kirchhoff KVL Loop", "Faraday Lenz Law", "hv = phi + Kmax"],
        "diagram_title": "Electromagnetism & Quantum Physics Map",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "HIGH YIELD",
        "badge_color": "amber",
        "display_order": 73,
        "learning_objectives": [
            "Solve capacitor dielectric insertion under Constant Voltage vs Isolated Constant Charge cleanly.",
            "Apply KVL/KCL, RC charging transients, Biot-Savart rings/wires, and Lenz's directional opposition.",
            "Master Einstein's Photoelectric equation, De Broglie wavelength, and Half-Life radioactive decay."
        ],
        "concepts": [
            {
                "heading": "Dielectric Capacitors, Magnetism & Modern Physics",
                "paragraphs": [
                    "Inserting a dielectric slab of constant K between capacitor plates multiplies Capacitance C -> K*C always. If Battery stays CONNECTED, Potential V remains constant (Q increases K times, Energy U increases K times). If Battery is DISCONNECTED first, Charge Q stays fixed (V drops to V/K, Energy drops to U/K)!",
                    "Modern Physics (Photoelectric effect, Bohr model radii r ~ n^2/Z, Energy ~ -13.6 Z^2/n^2 eV, Radioactive decay N = N0 * e^(-lambda t)) offers ultra-fast guaranteed accuracy marks."
                ],
                "formulas": [
                    "Photoelectric: K_max = e * V_stop = (hc / lambda) - WorkFunction; hc ~= 1240 eV*nm",
                    "Magnetic Lorentz Force on moving charge: F = q*(E + v x B) (Magnetic work is ALWAYS ZERO!)",
                    "Half-life T_1/2 = ln(2) / lambda ~= 0.693 / lambda"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Photon of wavelength 310 nm hits metal with Work Function 2.0 eV. Find max KE of photoelectrons.", "solution": "E_photon = hc/lambda ~= 1240 / 310 = 4.0 eV -> K_max = 4.0 - 2.0 = 2.0 eV (Stopping potential = 2.0 V).", "answer": "2.0 eV"}
        ],
        "common_mistakes": [
            "Assuming magnetic force q(v x B) changes kinetic energy/speed—F_mag is strictly perpendicular to v, performing ZERO work!"
        ],
        "shortcuts_tips": [
            "Keep `hc = 1240 eV*nm = 12400 eV*A` memorized—cuts Modern Physics calculations down to 5 seconds!"
        ],
        "practice_questions": [
            {"question": "A parallel-plate capacitor is charged and DISCONNECTED from battery; a dielectric K=3 is then inserted. Stored electrostatic energy:", "options": ["Increases 3x", "Becomes 1/3rd", "Becomes 9x", "Stays constant"], "answer": "Becomes 1/3rd", "explanation": "Q is constant, C -> 3C, so U = Q^2/(2C) drops to 1/3rd."},
            {"question": "In Bohr's model of H-atom (Z=1), total energy of electron in n=2 state is:", "options": ["-13.6 eV", "-3.4 eV", "-1.51 eV", "+3.4 eV"], "answer": "-3.4 eV", "explanation": "E_n = -13.6 / n^2 = -13.6 / 4 = -3.4 eV."}
        ],
        "revision_summary": [
            "Battery connected => V fixed; Battery removed => Q fixed.",
            "hc ~= 1240 eV*nm; Magnetic force never does work."
        ],
        "references": _JEE_REF
    },
    {
        "slug": "jee_05_chemistry_physical",
        "title": "JEE Chemistry: Physical Chemistry — Mole Concept, Equilibrium & Electrochemistry",
        "category": "jee_prep",
        "category_display": "JEE Main & Advanced",
        "subcategory": "Physical Chemistry",
        "exam_name": "JEE Main, JEE Advanced & NEET",
        "subject": "Physical Chemistry",
        "topic": "Physical Chemistry",
        "difficulty": "Intermediate",
        "description": "Master limiting reagent stoichiometry, Chemical Thermodynamics (Delta G = Delta H - T*Delta S), Chemical/Ionic pH Buffers, First-Order Kinetics, Nernst Equation, and Colligative Properties.",
        "prerequisites": "Logarithms and stoichiometry.",
        "syllabus_weightage": "~33% of JEE Chemistry paper with crisp numerical marks.",
        "diagram_nodes": ["Limiting Reagent", "Delta G < 0 Spont.", "Kp = Kc(RT)^dn", "Henderson Buffer pH", "Nernst Cell EMF"],
        "diagram_title": "Physical Chemistry Quantitative Hub",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 74,
        "learning_objectives": [
            "Determine Limiting Reagent instantaneously via (Moles / Stoichiometric Coefficient).",
            "Compute Buffer pH (Henderson-Hasselbalch) and Nernst Cell EMF at 298K.",
            "Master First-Order half-life constancy `t_1/2 = 0.693/k` and van 't Hoff factor i."
        ],
        "concepts": [
            {
                "heading": "Equilibrium, Kinetics & Electrochemistry Equations",
                "paragraphs": [
                    "At 298 K (25 deg C), Nernst equation simplifies cleanly using 0.0591/n * log10(Q). Positive E_cell corresponds directly to negative Delta G = -nFE_cell < 0 (spontaneous galvanic cell).",
                    "In Chemical Kinetics, ONLY a First-Order reaction exhibits half-life strictly independent of initial reactant concentration (`t_1/2 = 0.693/k`); Zero-order t_1/2 ~ [A]0 while Second-order t_1/2 ~ 1/[A]0."
                ],
                "formulas": [
                    "Delta G^0 = -R T ln(K_eq) = -n F E^0_cell",
                    "Nernst (298 K): E_cell = E^0_cell - (0.0591 / n) * log10(Q)",
                    "Elevation BP: Delta Tb = i * Kb * m; Osmotic Pressure pi = i * C * R * T"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "First-order reaction takes 40 min for 50% completion. Time needed for 75% completion?", "solution": "75% completion leaves 25% = (1/2)^2 -> exactly TWO half-lives = 2 * 40 = 80 minutes.", "answer": "80 minutes"}
        ],
        "common_mistakes": [
            "Forgetting Van 't Hoff factor `i` on ionic salts like BaCl2 (i->3) or K4[Fe(CN)6] (i->5) in colligative problems."
        ],
        "shortcuts_tips": [
            "First-order progress checkpoints: t_75% = 2 * t_50%; t_87.5% = 3 * t_50%; t_99.9% ~= 10 * t_50%!"
        ],
        "practice_questions": [
            {"question": "If t_50% of a first-order reaction is 20 min, t_87.5% equals:", "options": ["40 min", "60 min", "80 min", "35 min"], "answer": "60 min", "explanation": "Remaining = 12.5% = 1/8 = (1/2)^3 -> 3 * 20 = 60 min."},
            {"question": "Unit of rate constant k for a Zero-Order reaction:", "options": ["s^-1", "mol L^-1 s^-1", "L mol^-1 s^-1", "mol^2 L^-2 s^-1"], "answer": "mol L^-1 s^-1", "explanation": "Rate = k * [A]^0 = k -> carries direct concentration/time units."}
        ],
        "revision_summary": [
            "t_75% = 2 * t_1/2 for 1st order only.",
            "Spontaneous process <=> Delta G < 0 <=> E_cell > 0."
        ],
        "references": _JEE_REF
    },
    {
        "slug": "jee_06_chemistry_organic",
        "title": "JEE Chemistry: Organic Chemistry — GOC, Isomerism & Named Reaction Mechanisms",
        "category": "jee_prep",
        "category_display": "JEE Main & Advanced",
        "subcategory": "Organic Chemistry",
        "exam_name": "JEE Main, JEE Advanced & NEET",
        "subject": "Organic Chemistry",
        "topic": "GOC & Mechanisms",
        "difficulty": "Hard",
        "description": "Master Inductive/Resonance/Hyperconjugation effects, Aromaticity (Huckel 4n+2), Optical/R-S Stereochemistry, SN1/SN2/E1/E2 competition, Aldol/Cannizzaro, and Biomolecules.",
        "prerequisites": "Hybridization and Lewis structures.",
        "syllabus_weightage": "~33% of JEE Chemistry—pure conceptual mechanism mastery wins high accuracy.",
        "diagram_nodes": ["Huckel 4n+2 Pi", "Carbocation Rearrange?", "SN1 vs SN2 Solvent", "Zaitsev vs Hofmann", "Name Reactions Map"],
        "diagram_title": "Organic Mechanism & Reactivity Decision Tree",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 75,
        "learning_objectives": [
            "Predict carbocation stability (`3 deg > 2 deg > 1 deg`, allylic/benzylic resonance) & hydride/methyl shifts.",
            "Distinguish SN1 (racemization, polar protic, 3 deg substrate) from SN2 (Walden inversion, polar aprotic, 1 deg/Me).",
            "Distinguish Aldol (alpha-H aldehydes) cleanly from Cannizzaro (NO alpha-H like HCHO, PhCHO)."
        ],
        "concepts": [
            {
                "heading": "Electronic Effects & Substitution-Elimination Competition",
                "paragraphs": [
                    "Aromatic rings satisfy ALL four criteria: Cyclic, Planar, Complete conjugation around ring, and (4n + 2) delocalized pi-electrons (e.g., Benzene 6, Cyclopentadienyl anion 6, Tropylium cation 6). Cyclic conjugated 4n pi rings are Anti-Aromatic (highly unstable!).",
                    "SN2 proceeds in one concerted backside attack step causing 100% Walden inversion (`Rate = k[R-X][Nu]`), favored by unhindered Methyl/1-deg substrates and Polar Aprotic solvents (DMSO, Acetone, DMF)."
                ],
                "table": {
                    "headers": ["Reaction", "Kinetics & Steps", "Substrate Order", "Stereochemistry"],
                    "rows": [
                        ["SN2", "2nd Order, 1 Step", "Me > 1 deg > 2 deg >> 3 deg", "100% Inversion"],
                        ["SN1", "1st Order, 2 Steps (Carbocation)", "3 deg > 2 deg > 1 deg", "Racemization (partial inv)"],
                        ["Aldol", "Dilute Base + alpha-Hydrogen", "Acetaldehyde / Acetone", "beta-Hydroxy carbonyl -> enone"],
                        ["Cannizzaro", "Conc Base + NO alpha-H", "HCHO, Benzaldehyde", "Disproportionation: Alcohol + Acid salt"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Which undergoes Cannizzaro reaction with conc. NaOH: CH3CHO or Ph-CHO?", "solution": "CH3CHO has 3 alpha-hydrogens (undergoes Aldol). Benzaldehyde Ph-CHO has ZERO alpha-H on carbonyl carbon -> undergoes Cannizzaro to Benzyl alcohol + Sodium benzoate.", "answer": "Benzaldehyde (Ph-CHO)"}
        ],
        "common_mistakes": [
            "Forgetting carbocation 1,2-hydride/methyl shift in SN1/E1/dehydration reactions."
        ],
        "shortcuts_tips": [
            "Ortho-effect in Benzoic Acid makes almost ALL ortho-substituted benzoic acids STRONGER acids than benzoic acid itself!"
        ],
        "practice_questions": [
            {"question": "Which species is Aromatic according to Huckel's Rule?", "options": ["Cyclobutadiene (4 pi)", "Cyclopentadienyl anion (6 pi)", "Cyclooctatetraene (8 pi)", "Cyclopropenyl anion (4 pi)"], "answer": "Cyclopentadienyl anion (6 pi)", "explanation": "Cyclic, planar, fully conjugated with 6 = 4(1)+2 pi electrons."},
            {"question": "Polar Aprotic solvent (like DMSO/Acetone) strongly accelerates:", "options": ["SN1", "SN2", "Free radical bromination", "Aldol"], "answer": "SN2", "explanation": "Polar aprotic solvents solvate cations cleanly without caging anions, leaving nucleophiles super reactive."}
        ],
        "revision_summary": [
            "SN2 = 1-step inversion + polar aprotic; SN1 = carbocation + rearrangement check.",
            "Cannizzaro requires strictly ZERO alpha-hydrogens."
        ],
        "references": _JEE_REF
    },
    {
        "slug": "jee_07_chemistry_inorganic",
        "title": "JEE Chemistry: Inorganic Chemistry — Periodic Trends, VSEPR, MOT & Coordination",
        "category": "jee_prep",
        "category_display": "JEE Main & Advanced",
        "subcategory": "Inorganic Chemistry",
        "exam_name": "JEE Main, JEE Advanced & NEET",
        "subject": "Inorganic Chemistry",
        "topic": "Bonding & Coordination Chemistry",
        "difficulty": "Intermediate",
        "description": "Master NCERT-backed periodic exceptions (Be/B, N/O, F/Cl EA), VSEPR shapes & hybridization, MOT bond order/paramagnetism (O2 vs N2), and Crystal Field Splitting (CFT).",
        "prerequisites": "Atomic orbitals s, p, d, f.",
        "syllabus_weightage": "~30% of JEE/NEET Chemistry—high accuracy-per-minute scoring bank.",
        "diagram_nodes": ["Valence Electrons", "Hybridization / Steric", "VSEPR Lone-Pair Bent", "MOT Bond Order", "CFT Strong vs Weak Ligand"],
        "diagram_title": "Inorganic Structure & Magnetism Predictor",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 76,
        "learning_objectives": [
            "Predict molecular geometry (not just hybridization!) accurately for SF4, XeF4, ClF3, NH3.",
            "Determine Bond Order and Paramagnetism/Diamagnetism up to 20 electrons using MOT.",
            "Compute CFSE and magnetic moment mu = sqrt(n(n+2)) BM in coordination complexes."
        ],
        "concepts": [
            {
                "heading": "MOT Ordering (14e vs >14e) & Coordination CFT",
                "paragraphs": [
                    "In Molecular Orbital Theory (MOT), up to 14 total electrons (B2, C2, N2), sigma(2pz) lies HIGHER in energy than pi(2px)=pi(2py) due to s-p mixing. For >14 electrons (O2, F2, Ne2), sigma(2pz) drops below pi(2px/2py)! Thus B2 and O2 carry 2 unpaired electrons making them Paramagnetic.",
                    "In Octahedral CFT, Spectrochemical strong-field ligands (CN-, CO, NH3 with Co3+) yield Delta_o > Pairing Energy P, forming Low-Spin t2g-paired complexes first."
                ],
                "formulas": [
                    "Bond Order = 0.5 * (N_bonding - N_antibonding); Bond Strength proportional to Bond Order",
                    "Spin-Only Magnetic Moment mu = sqrt(n * (n + 2)) Bohr Magnetons (n = unpaired e-)"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Compute Bond Order and magnetic nature of O2^+ and O2^-.", "solution": "O2 (16e) has BO=2.0. O2^+ removes 1 antibonding pi* electron -> BO = 2.5 (Paramagnetic); O2^- adds 1 antibonding pi* electron -> BO = 1.5 (Paramagnetic).", "answer": "O2+: BO=2.5 Paramag; O2-: BO=1.5 Paramag"}
        ],
        "common_mistakes": [
            "Predicting F > Cl in Electron Affinity—Chlorine actually has MORE negative electron gain enthalpy than Fluorine due to compact 2p inter-electronic repulsion in F!"
        ],
        "shortcuts_tips": [
            "Isosteric / Isoelectronic shortcut: Any 14e diatomic (N2, CO, CN-, NO+) has Bond Order = 3.0!"
        ],
        "practice_questions": [
            {"question": "Hybridization and molecular shape of XeF4 respectively:", "options": ["sp3, Tetrahedral", "sp3d2, Square Planar", "sp3d, See-saw", "dsp2, Square Planar"], "answer": "sp3d2, Square Planar", "explanation": "4 bond pairs + 2 axial lone pairs = Steric 6 (sp3d2) -> Square Planar shape."},
            {"question": "Spin-only magnetic moment of [Fe(CN)6]^4- (Fe2+, d6, CN- strong field ligand) in BM:", "options": ["4.90", "0", "2.83", "5.92"], "answer": "0", "explanation": "Strong CN- pairs all 6 d-electrons in t2g^6 eg^0 -> n = 0 unpaired -> Diamagnetic (0 BM)."}
        ],
        "revision_summary": [
            "Cl > F in electron affinity; N > O in first ionization energy (half-filled 2p3).",
            "14e diatomic species -> Bond Order = 3."
        ],
        "references": _JEE_REF
    },
    {
        "slug": "jee_08_mathematics_calculus_coord_algebra",
        "title": "JEE Mathematics: Calculus, Coordinate Geometry (Conics) & Vectors/3D",
        "category": "jee_prep",
        "category_display": "JEE Main & Advanced",
        "subcategory": "JEE Mathematics",
        "exam_name": "JEE Main & Advanced",
        "subject": "Mathematics",
        "topic": "Calculus, Conics & Vectors",
        "difficulty": "Hard",
        "description": "Master King's Property in Definite Integration, Leibnitz Differentiation under Integral, Differential Equations (IF), Straight Lines/Circles/Conics tangents, and Shortest Skew-Line Distance.",
        "prerequisites": "Standard derivatives, integrals, and dot/cross products.",
        "syllabus_weightage": "Vectors/3D + Calculus + Coordinate constitute ~75% of JEE Mathematics!",
        "diagram_nodes": ["King's Property f(a+b-x)", "Leibnitz Rule d/dx", "Integrating Factor e^int(Pdx)", "Conic Tangent T=0", "Skew Line |(a2-a1).(b1xb2)|"],
        "diagram_title": "JEE High-Scoring Mathematics Toolkit",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "PREMIUM",
        "badge_color": "purple",
        "display_order": 77,
        "learning_objectives": [
            "Evaluate tricky definite integrals rapidly using King's Property I = int_a^b f(a+b-x)dx and Odd/Even symmetry.",
            "Solve first-order linear ODE dy/dx + P(x)y = Q(x) via Integrating Factor e^(integral P dx).",
            "Write tangents at (x1, y1) instantly using T = 0 substitution and compute Skew Lines shortest distance."
        ],
        "concepts": [
            {
                "heading": "Definite Integration Symmetry, Conics T=0 & 3D Vectors",
                "paragraphs": [
                    "King's Property int_a^b f(x)dx = int_a^b f(a+b-x)dx paired with 2I addition cancels nasty trigonometric/radical denominators in two lines!",
                    "For ANY conic (`x^2, y^2, xy, x, y, c`), the tangent equation at point `(x1, y1)` on the curve replaces `x^2 -> x*x1`, `y^2 -> y*y1`, `2xy -> xy1 + x1y`, `2x -> x + x1`, and `2y -> y + y1` (`T = 0`)."
                ],
                "formulas": [
                    "Integrating Factor IF = exp(integral P(x) dx); Solution: y * IF = integral Q(x) * IF dx",
                    "Shortest Distance between Skew Lines: d = |(a2 - a1) . (b1 x b2)| / |b1 x b2|",
                    "Bayes / Binomial / Area bounded between y^2=4ax and x^2=4by = 16ab / 3"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Evaluate I = integral_0^(pi/2) sin(x) / (sin(x) + cos(x)) dx.", "solution": "By King's Property x -> pi/2 - x: I = integral_0^(pi/2) cos(x)/(cos(x)+sin(x)) dx. Adding both: 2I = integral_0^(pi/2) 1 dx = pi/2 -> I = pi/4.", "answer": "pi/4"}
        ],
        "common_mistakes": [
            "Treating Skew Line formula directly on Parallel Lines (where b1 x b2 = 0 -> divide by |b| using |(a2 - a1) x b| / |b| instead!)."
        ],
        "shortcuts_tips": [
            "Vectors & 3D Lines/Planes take less algebra than Conics/Complex numbers in JEE Main—prioritize Vectors/3D early in paper!"
        ],
        "practice_questions": [
            {"question": "Area enclosed between parabolas y^2 = 4x and x^2 = 4y:", "options": ["8/3", "16/3", "4/3", "32/3"], "answer": "16/3", "explanation": "Area between y^2=4ax and x^2=4by equals 16ab/3 = 16*1*1/3 = 16/3."},
            {"question": "Value of integral_-2^2 x^3 * cos(x) dx is:", "options": ["4", "2", "0", "-4"], "answer": "0", "explanation": "Integrand is an Odd function over symmetric [-2, 2] -> integral equals strictly 0."}
        ],
        "revision_summary": [
            "King's Property: f(x) -> f(a+b-x) and add 2I.",
            "Symmetric odd integral [-a, a] = 0 always."
        ],
        "references": _JEE_REF
    }
]
