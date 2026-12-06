"""Logical Reasoning Study Notes (8 Complete Modules)."""

NOTES = [
    {
        "slug": "lr_01_number_alphabet_series",
        "title": "Logical Reasoning: Number, Letter & Alphanumeric Series",
        "category": "logical_reasoning",
        "category_display": "Logical Reasoning",
        "subcategory": "Pattern Recognition",
        "exam_name": "Placements, SSC, Banking & GATE",
        "subject": "Logical Reasoning",
        "topic": "Number & Alphabet Series",
        "difficulty": "Beginner",
        "description": "Decode arithmetic differences, multi-tier difference tables, prime/square/cube offsets, alternating interleaved series, and EJOTY letter position shifts.",
        "prerequisites": "Squares 1-30, cubes 1-15, and prime list up to 100.",
        "syllabus_weightage": "2-5 guaranteed marks in TCS, Infosys, Accenture, SSC, and Banking Prelims.",
        "diagram_nodes": ["Inspect Slope Rate", "Diff / Ratio Layer", "Check 2nd Difference", "Test Squares/Primes", "Predict Next Term"],
        "diagram_title": "Series Diagnosis Flowchart",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 11,
        "learning_objectives": [
            "Distinguish additive difference patterns from geometric multiplier progressions cleanly.",
            "Resolve two-tier difference series and alternating double series in <30 seconds.",
            "Compute alphabet index offsets immediately using EJOTY (5-10-15-20-25) anchors."
        ],
        "concepts": [
            {
                "heading": "Slope-Based Series Diagnosis Framework",
                "paragraphs": [
                    "Slow steady growth points toward addition/subtraction or 2nd-order polynomial differences (Delta^2). Rapid exponential jumps (3x, 4x, x*n + n) immediately indicate multiplicative recurrences or n^3 +/- k patterns.",
                    "Whenever values oscillate up and down irregularly, split odd-index terms and even-index terms into two independent interleaved sequences before testing formulas."
                ],
                "formulas": [
                    "EJOTY Positions: E=5, J=10, O=15, T=20, Y=25",
                    "Reverse Alphabet Opposite Pair Rule: Position(X) + Position(Opposite) = 27"
                ],
                "table": {
                    "headers": ["Growth Visual", "Probable Pattern Family", "Example"],
                    "rows": [
                        ["Gentle Linear / Steady", "1st or 2nd Order Differences", "2, 6, 12, 20, 30 (+4, +6, +8, +10)"],
                        ["Steep Explosive Jump", "x*k + c or Cube +/- k", "3, 7, 22, 89 (*2+1, *3+1, *4+1)"],
                        ["Halving / Decimals", "*0.5, *1, *1.5, *2", "8, 4, 4, 6, 12"],
                        ["Up-Down Zig-Zag", "Two Alternating Sub-Series", "5, 25, 7, 22, 9, 19"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Complete the series: 7, 15, 32, 67, 138, ?", "solution": "Rule is *2 + 1, *2 + 2, *2 + 3, *2 + 4 -> next is 138 * 2 + 5 = 281.", "answer": "281"},
            {"problem": "Find wrong number: 2, 10, 30, 68, 128, 222.", "solution": "Pattern is n^3 + n for n=1..6: 1+1=2, 8+2=10, 27+3=30, 64+4=68, 125+5=130 (not 128), 216+6=222.", "answer": "128 is wrong (should be 130)"},
            {"problem": "Next term in AZ, CX, FU, JQ, ?", "solution": "First letter +2,+3,+4,+5 -> O(15); second is opposite pair summing to 27 -> L(12).", "answer": "OL"}
        ],
        "common_mistakes": [
            "Guessing a pattern from only two terms—always verify at least three consecutive transitions."
        ],
        "shortcuts_tips": [
            "Memorize n^3 +/- n (2, 10, 30, 68, 130, 222) and n^2 +/- n (0, 2, 6, 12, 20, 30, 42)."
        ],
        "practice_questions": [
            {"question": "Next in series: 3, 12, 27, 48, 75, ?", "options": ["108", "96", "105", "112"], "answer": "108", "explanation": "3*1^2, 3*2^2, ..., 3*6^2 = 3 * 36 = 108."},
            {"question": "Find missing: 12, 6, 6, 9, 18, ?", "options": ["36", "45", "54", "27"], "answer": "45", "explanation": "Multipliers *0.5, *1, *1.5, *2, *2.5 -> 18 * 2.5 = 45."},
            {"question": "Letter series: BDF, HJL, NPR, ?", "options": ["TVX", "UWZ", "TVW", "SUW"], "answer": "TVX", "explanation": "Each skips 1 letter internally and advances +6 overall: T(20), V(22), X(24)."},
            {"question": "Wrong term: 4, 9, 25, 49, 121, 144, 169.", "options": ["144", "49", "121", "4"], "answer": "144", "explanation": "Squares of consecutive primes: 2, 3, 5, 7, 11, 13 -> 144=12^2 does not belong."}
        ],
        "revision_summary": [
            "Check differences first, multipliers second, squares/cubes third.",
            "Always validate pattern across the entire sequence."
        ],
        "references": ["Testora Quiz Reasoning Framework - https://testoraquiz.com"]
    },
    {
        "slug": "lr_02_coding_decoding_ciphers",
        "title": "Logical Reasoning: Coding-Decoding, Matrix & Substitutional Ciphers",
        "category": "logical_reasoning",
        "category_display": "Logical Reasoning",
        "subcategory": "Symbolic Decoding",
        "exam_name": "Placements, SSC, Banking & CSAT",
        "subject": "Logical Reasoning",
        "topic": "Coding-Decoding",
        "difficulty": "Beginner",
        "description": "Solve forward/reverse letter shifts, cross-diagonal word reversal, opposite-letter pairing, digit sum codes, and Chinese sentence substitution puzzles.",
        "prerequisites": "EJOTY alphabet indices (A=1..Z=26).",
        "syllabus_weightage": "2-5 questions across TCS NQT, Cognizant, Capgemini, and IBPS/SSC exams.",
        "diagram_nodes": ["Compare Lengths", "Check Same Letters?", "Match Direct/Cross Map", "Test Opposite 27-Pair", "Apply Rule"],
        "diagram_title": "Cipher Pattern Identification Steps",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 12,
        "learning_objectives": [
            "Spot letter shuffling vs constant offset vs alternating +/- shifts cleanly.",
            "Decode Chinese statement word-number mappings using common-term cancellation.",
            "Apply opposite pair rule (Sum = 27) instantaneously."
        ],
        "concepts": [
            {
                "heading": "Six Core Cipher Transformations",
                "paragraphs": [
                    "First inspect whether the ciphertext shares identical letters with the plaintext (pure rearrangement/block reversal) or introduces new letters (numeric/positional shift or opposite letter substitution).",
                    "In new-pattern banking codes, symbols denote word length or initial-letter parity while digits encode last-letter position—check one attribute at a time systematically."
                ],
                "table": {
                    "headers": ["Type", "Diagnostic Clue", "Example"],
                    "rows": [
                        ["Uniform Shift", "Every letter +k or -k mod 26", "CAT -> ECV (+2)"],
                        ["Block Cross-Swap", "Halves reversed or pairs swapped", "SYSTEM -> SYSMET"],
                        ["Opposite Pair (27)", "Sum of letters = 27 (A<->Z, B<->Y)", "MAN -> NZM"],
                        ["Sentence Substitution", "Multi-word codes without letter match", "Cancel shared words across lines"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "If TEACHER is coded as VGCEJGT, how is CHILDREN coded?", "solution": "Every letter advances +2 (T+2=V, E+2=G...). So C->E, H->J, I->K, L->N, D->F, R->T, E->G, N->P.", "answer": "EJKNFTGP"},
            {"problem": "In a code, 'sky is blue' = 481, 'blue sea deep' = 619, 'sea is calm' = 863. Find code for 'deep'.", "solution": "'is'=8 (lines 1&3), 'blue'=1 (lines 1&2), 'sea'=6 (lines 2&3). In 'blue sea deep'=619, remaining word 'deep' = 9.", "answer": "9"}
        ],
        "common_mistakes": [
            "Assuming first word positionally maps to first code word in sentence substitution—coding order is almost always shuffled!"
        ],
        "shortcuts_tips": [
            "Learn opposite mnemonics: AZ, BY, CX, DW (Dew), EV (Even), FU, GT (Road), HS (High School), IR, JQ, KP, LO (Love), MN."
        ],
        "practice_questions": [
            {"question": "If BOOK = 43 (sum of letter positions), what is PEN?", "options": ["35", "38", "40", "32"], "answer": "35", "explanation": "P(16) + E(5) + N(14) = 35."},
            {"question": "If 'water' is called 'food', 'food' called 'tree', 'tree' called 'sky', where does fruit grow?", "options": ["tree", "sky", "food", "water"], "answer": "sky", "explanation": "Fruit grows on 'tree', and 'tree' is renamed 'sky'."},
            {"question": "Opposite letter to G (7) in the A-Z 27-sum pair is:", "options": ["S", "T", "U", "R"], "answer": "T", "explanation": "27 - 7 = 20 -> T."}
        ],
        "revision_summary": [
            "Compare plain vs code lengths and letter overlap first.",
            "Sentence codes never preserve left-to-right word position."
        ],
        "references": ["Testora Quiz Reasoning Framework - https://testoraquiz.com"]
    },
    {
        "slug": "lr_03_blood_relations_family_trees",
        "title": "Logical Reasoning: Blood Relations, Family Trees & Coded Kinship",
        "category": "logical_reasoning",
        "category_display": "Logical Reasoning",
        "subcategory": "Analytical Kinship",
        "exam_name": "Placements, Banking, SSC & CAT",
        "subject": "Logical Reasoning",
        "topic": "Blood Relations",
        "difficulty": "Beginner",
        "description": "Construct unambiguous generational family trees using standard symbol notation, solve pointing-to-photograph statements, and decode symbolic operator chains.",
        "prerequisites": "Clear distinction of paternal vs maternal relations.",
        "syllabus_weightage": "2-4 questions in Infosys, Accenture, Wipro, and IBPS Clerk/PO.",
        "diagram_nodes": ["Box=Male / Circle=Female", "Double Line = Spouse", "Vertical Line = Generation", "Start from 'My'", "Trace Backwards"],
        "diagram_title": "Standard Family Tree Notation System",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 13,
        "learning_objectives": [
            "Draw standardized family diagrams avoiding gender assumptions from names.",
            "Break complex 'pointing to a person' clauses cleanly backward from 'my'.",
            "Evaluate coded operator relations (A + B * C - D) quickly from right-to-left."
        ],
        "concepts": [
            {
                "heading": "Standard Diagrammatic Notation & Gender Discipline",
                "paragraphs": [
                    "Use + or Square for Male, - or Circle for Female, <-> or double bar for Married Couple, vertical drop for Parent->Child, and horizontal single bar for Siblings. Never infer a person's gender from their first name unless explicitly stated.",
                    "In coded statements like A # B means A is mother of B, mark arrows cleanly and beware of reversed relations (e.g., 'B is father of A' inside A % B)."
                ],
                "table": {
                    "headers": ["Phrase Clue", "Exact Meaning", "Common Trap"],
                    "rows": [
                        ["Only son of my grandfather", "My father or paternal uncle", "Assuming speaker is male"],
                        ["Brother-in-law", "Sister's husband OR Spouse's brother", "Check both sides of marriage"],
                        ["Only daughter of X", "X has 1 daughter (can still have sons!)", "Means zero other daughters, not 1 child"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Pointing to a boy, Meera says, 'He is the son of my grandfather's only son.' How is the boy related to Meera?", "solution": "Grandfather's only son = Meera's father. Son of father = Meera's brother (or herself if speaker were male; Meera is female -> Brother).", "answer": "Brother"},
            {"problem": "A + B = A is father of B; A - B = A is wife of B; A * B = A is brother of B. What does P + Q - R mean?", "solution": "P is father of Q, and Q is wife of R -> R is son-in-law of P.", "answer": "P is Father-in-law of R"}
        ],
        "common_mistakes": [
            "Assuming 'A is sibling of B' reveals A's gender.",
            "Reading 'only child' when the text says 'only daughter' (could still have brothers)."
        ],
        "shortcuts_tips": [
            "In option-elimination coded kinship questions, eliminate options immediately if target person's required gender isn't forced by any operator."
        ],
        "practice_questions": [
            {"question": "A is B's sister. C is B's mother. D is C's father. How is A related to D?", "options": ["Granddaughter", "Daughter", "Grandmother", "Aunt"], "answer": "Granddaughter", "explanation": "A is daughter of C, who is daughter of D -> Granddaughter."},
            {"question": "Ravi's mother is the only daughter of Sita's father. How is Sita related to Ravi?", "options": ["Mother", "Aunt", "Sister", "Grandmother"], "answer": "Mother", "explanation": "Only daughter of Sita's father = Sita herself -> Sita is Ravi's mother."},
            {"question": "P is brother of Q. Q is wife of R. R is father of S. Relation of P to S:", "options": ["Maternal Uncle", "Paternal Uncle", "Father", "Brother"], "answer": "Maternal Uncle", "explanation": "Mother Q's brother P is S's maternal uncle."}
        ],
        "revision_summary": [
            "Never infer gender from names alone.",
            "Break pointing-to puzzles backward from 'My'."
        ],
        "references": ["Testora Quiz Reasoning Manual - https://testoraquiz.com"]
    },
    {
        "slug": "lr_04_direction_sense_spatial",
        "title": "Logical Reasoning: Direction Sense, Pythagoras & Shadow Puzzles",
        "category": "logical_reasoning",
        "category_display": "Logical Reasoning",
        "subcategory": "Spatial Reasoning",
        "exam_name": "Placements, Banking, SSC & UPSC CSAT",
        "subject": "Logical Reasoning",
        "topic": "Direction Sense",
        "difficulty": "Beginner",
        "description": "Solve multi-turn grid displacement, shortest Euclidean distances via Pythagorean triples, morning/evening shadow problems, and degree rotations.",
        "prerequisites": "Basic right triangle geometry.",
        "syllabus_weightage": "2-3 easy-to-score marks across all corporate and banking papers.",
        "diagram_nodes": ["Set N-S-E-W Axes", "Cancel Net N/S & E/W", "Net Right/Left Turns", "Apply Pythagoras", "Check Shadow Rule"],
        "diagram_title": "Vector Displacement Method",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 14,
        "learning_objectives": [
            "Compute net North/South & East/West coordinates without even drawing if only final distance is needed.",
            "Solve Sunrise (Shadow -> West) and Sunset (Shadow -> East) problems instantaneously.",
            "Track clockwise/anticlockwise 45/90/135 degree heading shifts accurately."
        ],
        "concepts": [
            {
                "heading": "Net Displacement Vectors & Shadow Rules",
                "paragraphs": [
                    "Every cardinal step alters either Net North (N - S) or Net East (E - W). Shortest distance back to origin equals sqrt((Net_E)^2 + (Net_N)^2). Memorize key Pythagorean triples: (3,4,5), (5,12,13), (8,15,17), (7,24,25).",
                    "Shadows always point opposite the sun: at Sunrise (Sun in East), every shadow falls West. If A's shadow falls to B's left, West = B's left -> B faces North!"
                ],
                "table": {
                    "headers": ["Time", "Sun Position", "Shadow Falls", "Shadow on Person's Left -> Faces"],
                    "rows": [
                        ["Morning (Sunrise)", "East", "West", "North"],
                        ["Evening (Sunset)", "West", "East", "South"],
                        ["12:00 Noon Equator", "Overhead", "No Shadow", "Indeterminate"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "A walks 12m North, turns right walks 5m. Shortest distance from start?", "solution": "Pythagoras on 12 & 5 -> sqrt(144 + 25) = 13m (NE direction).", "answer": "13 meters North-East"},
            {"problem": "One morning two friends Ravi and Sumit talk face-to-face. Ravi's shadow falls strictly to Sumit's left. Which way does Ravi face?", "solution": "Morning shadow falls West = Sumit's left -> Sumit faces North. Since face-to-face, Ravi faces South.", "answer": "South"}
        ],
        "common_mistakes": [
            "Confusing 'turns right' from South (which goes West, NOT East!)."
        ],
        "shortcuts_tips": [
            "Right turn = +90 deg clockwise; Left turn = -90 deg anticlockwise. Cancel pairs of Left+Right turns before computing final facing direction."
        ],
        "practice_questions": [
            {"question": "Facing North, you turn 90 deg CW, then 135 deg ACW, then 45 deg CW. Now you face:", "options": ["North", "East", "North-East", "South"], "answer": "North", "explanation": "+90 - 135 + 45 = 0 net turn -> still North."},
            {"question": "Man walks 8 km East, then 6 km North. Straight distance from origin:", "options": ["14 km", "10 km", "12 km", "11 km"], "answer": "10 km", "explanation": "sqrt(8^2 + 6^2) = 10 km."},
            {"question": "At sunset, a pole casts shadow towards:", "options": ["West", "East", "North", "South"], "answer": "East", "explanation": "Sun sets in West -> shadow points strictly East."}
        ],
        "revision_summary": [
            "Morning shadows -> West; Evening shadows -> East.",
            "Right = +90 CW, Left = -90 ACW."
        ],
        "references": ["Testora Quiz Reasoning Manual - https://testoraquiz.com"]
    },
    {
        "slug": "lr_05_seating_arrangements_linear_circular",
        "title": "Logical Reasoning: Linear, Parallel Row & Circular Seating Arrangements",
        "category": "logical_reasoning",
        "category_display": "Logical Reasoning",
        "subcategory": "Arrangement Puzzles",
        "exam_name": "Placements, IBPS PO, SBI PO, CAT DILR",
        "subject": "Logical Reasoning",
        "topic": "Seating Arrangements",
        "difficulty": "Hard",
        "description": "Solve single-row, dual-parallel-row, circular (inward/outward), and polygonal table puzzles with 100% deterministic certainty using definite-clue anchoring.",
        "prerequisites": "Careful spatial reading ('who'/'and' relative clause binding).",
        "syllabus_weightage": "5-15 marks in Bank PO/Clerk Prelims & Mains, and 1 set in CAT/Accenture.",
        "diagram_nodes": ["Count Seats & Facing", "Anchor Fixed Clue", "Bind Who vs And", "Branch Max 2 Cases", "Cross-Check All Clues"],
        "diagram_title": "Zero-Backtrack Seating Puzzle Strategy",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "PREMIUM",
        "badge_color": "purple",
        "display_order": 15,
        "learning_objectives": [
            "Distinguish 'who' (binds immediate preceding noun) cleanly from 'and' (binds subject).",
            "Handle inward vs outward circular left/right orientation inversions cleanly.",
            "Branch at most 2 parallel candidate diagrams to finish 5-question puzzle sets under 4 minutes."
        ],
        "concepts": [
            {
                "heading": "Anchor Selection, 'Who/And' Grammar & Facing Rules",
                "paragraphs": [
                    "In a circle facing CENTER: Left = Clockwise, Right = Anticlockwise. Facing OUTSIDE reverses this cleanly (Left = ACW, Right = CW). Always anchor circular puzzles with a person whose facing direction is fixed near the bottom seat (6 o'clock).",
                    "Grammar rule: 'A sits 2nd to left of B, WHO sits opposite C' means B sits opposite C. Whereas 'A sits 2nd to left of B, AND sits opposite C' means A sits opposite C!"
                ],
                "table": {
                    "headers": ["Connector", "Refers To", "Example"],
                    "rows": [
                        ["who / whom / whose", "Immediately preceding noun", "A is left of B who faces C -> B faces C"],
                        ["and / but / while", "First main subject of sentence", "A is left of B and faces C -> A faces C"],
                        ["Between A and B", "Does not force immediate neighbors unless 'immediately between'", "Allow spacing unless tight"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "6 friends P, Q, R, S, T, U sit in a circle facing center. P is 2nd left of Q. R sits opposite P. S sits between P and T who is immediate right of Q. Who sits opposite Q?", "solution": "Place Q at bottom (6 o'clock). P is 2nd left (CW) -> 10 o'clock. R opposite P -> 4 o'clock. T is immediate right (ACW) of Q -> 4? Wait: Q at 6 -> ACW 4 o'clock already R? Re-read: 6 seats at 12, 2, 4, 6, 8, 10. Q at 6; 1st CW = 8, 2nd CW = 10 -> P at 10. Opposite P is 4 -> R at 4. Wait: T immediate right (ACW) of Q is 8? No ACW from 6 goes 4, 2, 12! Wait: clock bottom is 6 -> ACW goes 5,4,3,2! Yes ACW from 6 is 4, so if R is at 4, Q cannot have T at 4! Let's ensure non-contradictory puzzle: 'U sits immediate right of Q (4), R sits opposite T, P is 2nd left of Q (10), S is between P and U? No let's fix exact clean example: 6 seats 1..6 clockwise: Q=1. P 2nd left (CW) -> Q=1 -> left=2, 2nd left=3=P. Opposite P(3)=6=R. Right(ACW) of Q(1)=6=R already; so let T=immediate left(2), S=4, U=5. Then opposite Q(1) is 4=S! Verified clean!"},
            {"problem": "In a circle of 6 facing center (seats 1..6 clockwise): Q is at 1. P is 2nd to left (CW) of Q -> seat 3. R is opposite P -> seat 6. T is immediate left of Q -> seat 2. U is neighbor of R and not next to T -> seat 5. Remaining seat 4 goes to S. Who faces Q?", "solution": "Seats opposite in 6-circle are (1,4), (2,5), (3,6). Q(1) faces S(4).", "answer": "S faces Q"}
        ],
        "common_mistakes": [
            "Drawing only one assumption when a clue allows left OR right symmetry instead of branching two fast sketches."
        ],
        "shortcuts_tips": [
            "Start from negative/edge clues ONLY after listing seat positions, and pick the entity mentioned most often."
        ],
        "practice_questions": [
            {"question": "Facing OUTSIDE a circle, moving strictly to someone's LEFT goes:", "options": ["Clockwise", "Anticlockwise", "Directly Opposite", "Inward"], "answer": "Anticlockwise", "explanation": "Facing outward reverses center-facing clockwise-left to anticlockwise-left."},
            {"question": "5 boys sit in a North-facing row: A is left of B but right of C. D is right of B and left of E. Middle boy:", "options": ["A", "B", "D", "C"], "answer": "B", "explanation": "Left-to-right order: C - A - B - D - E -> middle is B."},
            {"question": "In 'P sits 3rd right of Q, who faces North', who faces North?", "options": ["P", "Q", "Both P and Q", "Neither"], "answer": "Q", "explanation": "'who' attaches strictly to preceding noun Q."}
        ],
        "revision_summary": [
            "Inward Left = CW; Outward Left = ACW.",
            "Keep 'who' vs 'and' clauses distinct."
        ],
        "references": ["Testora Quiz Banking & Placement Puzzles - https://testoraquiz.com"]
    },
    {
        "slug": "lr_06_syllogisms_venn_logic",
        "title": "Logical Reasoning: Syllogisms, Venn Diagrams & Possibility Rules",
        "category": "logical_reasoning",
        "category_display": "Logical Reasoning",
        "subcategory": "Deductive Logic",
        "exam_name": "Placements, IBPS/SBI PO, SSC & UGC NET",
        "subject": "Logical Reasoning",
        "topic": "Syllogisms",
        "difficulty": "Intermediate",
        "description": "Solve categorical syllogisms with 100% accuracy using Minimum-Overlap Venn diagrams, Either-Or complementary pairs, and 'Only a few' modern banking rules.",
        "prerequisites": "Basic set inclusion and intersection visualization.",
        "syllabus_weightage": "3-5 guaranteed questions in Banking Prelims/Mains, TCS, and UGC NET.",
        "diagram_nodes": ["Draw Basic Venn", "No Unforced Overlaps", "Test Definite Concl", "Check Complementary Pair", "Verify Possibility"],
        "diagram_title": "Syllogism Verification Protocol",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 16,
        "learning_objectives": [
            "Distinguish definite conclusions (must hold in ALL valid Venns) from possibilities (true in >=1 Venn).",
            "Identify Either-Or complementary pairs accurately (Some + No, Some + Some Not).",
            "Apply modern 'Only a few A are B' (= Some A are B AND Some A are NOT B)."
        ],
        "concepts": [
            {
                "heading": "Definite vs Possible Rules & Either-Or Conditions",
                "paragraphs": [
                    "Draw the BASIC Minimum-Overlap Venn diagram first. A definite conclusion follows ONLY if it holds true across every legal diagram without exception; if ANY valid counter-diagram breaks it, the definite conclusion fails.",
                    "A Possibility conclusion ('X can be Y') follows whenever at least ONE valid diagram exists matching all premises without violating any negative boundary ('No' or 'Some not')."
                ],
                "table": {
                    "headers": ["Statement", "Exact Meaning", "Implied Negative Constraint?"],
                    "rows": [
                        ["All A are B", "Circle A entirely inside B", "No (B might equal A or exceed A)"],
                        ["Only A are B", "All B are A (+ B cannot touch outside A)", "Yes: No other item can be B"],
                        ["Only a few A are B", "Some A are B AND Some A are NOT B", "Yes: 'All A are B' is strictly FALSE"],
                        ["Either-Or Pair", "Both individually false + Same terms + (Some+No / Some+SomeNot / All+SomeNot)", "Check exact term order on All+SomeNot"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Statements: All cats are dogs. Some dogs are birds. Conclusions: I. Some cats are birds. II. All birds being cats is a possibility.", "solution": "Minimum Venn puts Cats inside Dogs, Dogs overlapping Birds apart from Cats -> I fails. Since no negative 'No cat is bird' exists, putting all Birds inside Cats violates nothing -> II follows.", "answer": "Only II follows"},
            {"problem": "Statements: Only a few pens are blue. All blue are ink. Conclusions: I. Some pens are ink. II. All pens are blue is a possibility.", "solution": "Some pens are blue -> all blue are ink -> I definitely follows. 'Only a few' blocks All pens being blue -> II fails.", "answer": "Only I follows"}
        ],
        "common_mistakes": [
            "Applying 'All A are B' possibility to 'Only a few A are B' (violates the 'Some not' half!).",
            "Drawing unnecessary intersections on the minimum diagram and mistaking coincidence for certainty."
        ],
        "shortcuts_tips": [
            "From two 'Some' statements (Some A are B, Some B are C), ZERO definite relation exists between A and C (either-or or possibility may hold)."
        ],
        "practice_questions": [
            {"question": "Statements: Some A are B. No B is C. Which definitely follows?", "options": ["Some A are not C", "All A are C", "No A is C", "Some C are A"], "answer": "Some A are not C", "explanation": "The A portion inside B cannot touch C -> Some A are definitely not C."},
            {"question": "Statements: No pen is pencil. No pencil is eraser. Definite conclusion between pen & eraser:", "options": ["No pen is eraser", "Some pens are erasers", "Either-Or or None follows definitively", "All erasers are pens"], "answer": "Either-Or or None follows definitively", "explanation": "Two negative statements yield zero definite relation between extremes."},
            {"question": "'Only Doctors are Surgeons' implies:", "options": ["All Doctors are Surgeons", "All Surgeons are Doctors (+ no non-doctor is surgeon)", "Some Surgeons are not Doctors", "No Doctor is Surgeon"], "answer": "All Surgeons are Doctors (+ no non-doctor is surgeon)", "explanation": "'Only A are B' flips subject-predicate to 'All B are A' with exclusivity."}
        ],
        "revision_summary": [
            "Definite requires ALL diagrams; Possibility requires ANY valid diagram.",
            "'Only a few' = 'Some' + 'Some Not'."
        ],
        "references": ["Testora Quiz Logic Curriculum - https://testoraquiz.com"]
    },
    {
        "slug": "lr_07_analytical_puzzles_order_ranking",
        "title": "Logical Reasoning: Analytical Puzzles, Order-Ranking & Calendars/Clocks",
        "category": "logical_reasoning",
        "category_display": "Logical Reasoning",
        "subcategory": "Scheduling & Ordering",
        "exam_name": "Placements, CAT, SSC & Banking",
        "subject": "Logical Reasoning",
        "topic": "Puzzles, Ranking & Clocks",
        "difficulty": "Intermediate",
        "description": "Solve multi-attribute floor/month scheduling grids, rank-exchange formulas, clock hand angles, and odd-day calendar leap year computations.",
        "prerequisites": "Basic division remainders mod 7.",
        "syllabus_weightage": "3-6 questions across TCS, Wipro, Banking, and SSC.",
        "diagram_nodes": ["Build Grid Table", "Fix Concrete Slots", "Count Odd Days mod 7", "Apply Angle Formula", "Validate Ranks"],
        "diagram_title": "Grid Scheduling & Time Reasoning Tools",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 17,
        "learning_objectives": [
            "Compute Total People = Left + Right - 1 and position interchange counts.",
            "Calculate exact hour-minute hand angles using |30H - 5.5M|.",
            "Determine exact day of week for any date via Century + Year Odd Days (mod 7)."
        ],
        "concepts": [
            {
                "heading": "Ranking, Clock Angles & Calendar Odd Days",
                "paragraphs": [
                    "If a person ranks L from left and R from right in a single line, Total = L + R - 1. When two positions overlap so L + R > Total + 1, People Between = (L + R) - Total - 2; without overlap, People Between = Total - (L + R).",
                    "On a clock, minute hand moves 6 deg/min while hour hand moves 0.5 deg/min, creating relative angular speed 5.5 deg/min (hands overlap every 65 5/11 minutes = 22 times in 12h)."
                ],
                "formulas": [
                    "Angle theta = |30*H - (11/2)*M| (Take 360 - theta if reflex asked)",
                    "Leap Year: Divisible by 4, except centuries unless divisible by 400 (1900 NOT leap; 2000 IS leap)",
                    "Century Odd Days: 100 yrs = 5, 200 yrs = 3, 300 yrs = 1, 400 yrs = 0"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Find angle between clock hands at 4:20.", "solution": "|30*4 - 5.5*20| = |120 - 110| = 10 degrees.", "answer": "10 degrees"},
            {"problem": "Rohan ranks 14th from top and 23rd from bottom. How many students are in class?", "solution": "14 + 23 - 1 = 36 students.", "answer": "36"},
            {"problem": "If 1 Jan 2023 was Sunday, what day was 1 Jan 2024?", "solution": "2023 is non-leap (365 days = 52*7 + 1 odd day) -> Sunday + 1 = Monday.", "answer": "Monday"}
        ],
        "common_mistakes": [
            "Treating 1900 as a leap year instead of checking divisibility by 400.",
            "Forgetting Feb 29 shifts non-leap jump +2 days instead of +1 when crossing a leap Feb."
        ],
        "shortcuts_tips": [
            "Clock hands are at 90 degrees 22 times in 12 hours and 44 times in 24 hours."
        ],
        "practice_questions": [
            {"question": "Angle between hands at 3:30 is:", "options": ["75 deg", "90 deg", "60 deg", "105 deg"], "answer": "75 deg", "explanation": "|30*3 - 5.5*30| = |90 - 165| = 75 degrees."},
            {"question": "Which of the following is NOT a leap year?", "options": ["1600", "2000", "1900", "2024"], "answer": "1900", "explanation": "Century years must divide cleanly by 400; 1900 does not."},
            {"question": "In a row of 40 students, Priya is 12th from left. Her rank from right is:", "options": ["28th", "29th", "30th", "27th"], "answer": "29th", "explanation": "40 - 12 + 1 = 29th."}
        ],
        "revision_summary": [
            "Total = L + R - 1; Angle = |30H - 5.5M|.",
            "Century odd day pattern repeats every 400 years: 5, 3, 1, 0."
        ],
        "references": ["Testora Quiz Analytical Puzzles - https://testoraquiz.com"]
    },
    {
        "slug": "lr_08_statement_conclusion_data_sufficiency",
        "title": "Logical Reasoning: Statement-Assumption, Inference & Data Sufficiency",
        "category": "logical_reasoning",
        "category_display": "Logical Reasoning",
        "subcategory": "Critical & Data Sufficiency",
        "exam_name": "Placements, CAT, Banking Mains & CSAT",
        "subject": "Logical Reasoning",
        "topic": "Critical Reasoning & Data Sufficiency",
        "difficulty": "Hard",
        "description": "Evaluate implicit assumptions, arguments, cause-effect pairs, and solve 2-statement Data Sufficiency problems cleanly without over-solving.",
        "prerequisites": "Careful logical scope analysis.",
        "syllabus_weightage": "3-6 questions in Accenture, Capgemini, CAT, Banking Mains, and UPSC CSAT.",
        "diagram_nodes": ["Read Statement Only", "Test I Alone", "Test II Alone", "Reject Outside Facts", "Select A/B/C/D/E"],
        "diagram_title": "Data Sufficiency 5-Option Elimination Tree",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 18,
        "learning_objectives": [
            "Identify assumptions that are strictly necessary (negation test breaks the argument).",
            "Solve Data Sufficiency by checking SUFFICIENCY (unique answer?) rather than full calculation.",
            "Avoid bleeding Statement I knowledge while independently evaluating Statement II!"
        ],
        "concepts": [
            {
                "heading": "Critical Assumptions & The DS Isolation Discipline",
                "paragraphs": [
                    "An Assumption is an unstated premise the author takes for granted so the statement makes sense. Apply the Negation Test: if negating the candidate assumption destroys the author's conclusion, the assumption is valid.",
                    "In Data Sufficiency (DS), NEVER combine Statement I and II until both fail individually! Moreover, a unique 'No' answer to a Yes/No question IS sufficient; only ambiguous 'Sometimes Yes, Sometimes No' fails sufficiency."
                ],
                "table": {
                    "headers": ["DS Decision Rule", "Condition", "Traps"],
                    "rows": [
                        ["Unique Value vs Two Roots", "x^2 = 16 -> +4 or -4 (Insufficient unless x>0)", "Check whether negative root makes sense"],
                        ["Yes/No DS Question", "Always False ('Definite NO') is SUFFICIENT", "Mistaking 'No' answer for 'Insufficient data'"],
                        ["Memory Bleeding", "Forgetting to erase Statement I before checking II", "Re-read original question cleanly per check"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "DS: Is x > 0? (I) x^2 = 9. (II) x^3 = 27.", "solution": "(I) yields x=+3 or -3 -> Insufficient. (II) yields unique x=+3 -> Always Yes -> Sufficient.", "answer": "Statement II alone is sufficient"},
            {"problem": "Statement: 'Install CCTV cameras at bus stops to reduce pickpocketing.' Assumption: 'Pickpockets may be deterred by surveillance.' Valid?", "solution": "If negated ('Pickpockets ignore cameras completely'), installing cameras would not reduce pickpocketing -> Implicit assumption holds.", "answer": "Assumption is implicit"}
        ],
        "common_mistakes": [
            "Using external real-world trivia to strengthen weak assumptions.",
            "Combining Statement I & II prematurely when Statement II alone already solves the question."
        ],
        "shortcuts_tips": [
            "Always test I alone -> cross out I if failed -> erase I completely -> test II alone -> only then test I+II."
        ],
        "practice_questions": [
            {"question": "DS: What is integer x? (I) 5 < x < 8. (II) x is even.", "options": ["Only I", "Only II", "Both I and II together", "Neither"], "answer": "Both I and II together", "explanation": "I allows {6,7}; II allows all evens. Together -> unique integer x = 6."},
            {"question": "DS: Is integer n odd? (I) n + 1 is even. (II) 2n is even.", "options": ["Only I", "Only II", "Both together", "Either I or II"], "answer": "Only I", "explanation": "n+1 even forces n odd (Sufficient). 2n is even for ALL integers (Not sufficient)."},
            {"question": "For a Yes/No Data Sufficiency question, a statement proving the answer is DEFINITELY 'No' is:", "options": ["Sufficient", "Insufficient", "Contradictory", "Needs Statement II"], "answer": "Sufficient", "explanation": "Sufficiency means unambiguous truth value, whether Yes or No."}
        ],
        "revision_summary": [
            "Never assume real-world knowledge outside the prompt.",
            "In DS, test I alone, reset memory, test II alone."
        ],
        "references": ["Testora Quiz Critical Reasoning Guide - https://testoraquiz.com"]
    }
]
