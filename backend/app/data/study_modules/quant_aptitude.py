"""Quantitative Aptitude Study Notes (10 Complete Modules)."""

NOTES = [
    {
        "slug": "qa_01_number_systems_divisibility",
        "title": "Quantitative Aptitude: Number Systems, Divisibility & Remainder Theorems",
        "category": "quantitative_aptitude",
        "category_display": "Quantitative Aptitude",
        "subcategory": "Number Theory & Arithmetic",
        "exam_name": "Placements, CAT, GATE, SSC & Banking",
        "subject": "Quantitative Aptitude",
        "topic": "Number Systems & Divisibility",
        "difficulty": "Intermediate",
        "description": "Master number classification, HCF/LCM theorems, divisibility tests (up to 19), unit digit cyclicity, factorial trailing zeros, and Euler/Fermat remainders.",
        "prerequisites": "Integer arithmetic, prime factorization, and basic modular congruence intuition.",
        "syllabus_weightage": "2-4 questions in TCS NQT, Infosys, SSC CGL Tier-1/2, CAT Quant, and GATE General Aptitude.",
        "diagram_nodes": ["Classify Number", "Prime Factorize", "Apply Cyclicity", "Modular Reduction", "Verify Remainder"],
        "diagram_title": "Number System Problem Resolution Flow",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 1,
        "learning_objectives": [
            "Classify real, rational, irrational, prime, co-prime, and composite numbers rapidly.",
            "Apply divisibility tests for composite numbers via co-prime factorization.",
            "Compute last digits using cyclicity (4-cycle) and last two digits for arbitrary powers.",
            "Calculate trailing zeros in n! and solve remainder questions using Euler's Totient theorem."
        ],
        "concepts": [
            {
                "heading": "Classification & Co-Prime Factorization Properties",
                "paragraphs": [
                    "Integers split into negative numbers, zero, and natural numbers (1, 2, 3...). Prime numbers possess exactly two distinct positive divisors (2 is the sole even prime); 1 is neither prime nor composite. Twin primes differ by 2 (e.g., 11 and 13), while co-prime numbers have HCF(a, b) = 1 regardless of whether either individual number is prime (e.g., 8 and 15).",
                    "Every composite integer N expresses uniquely as N = p1^a * p2^b * p3^c. This Fundamental Theorem of Arithmetic underpins counting divisors, sum of factors, and HCF-LCM identities."
                ],
                "formulas": [
                    "Total positive factors d(N) = (a + 1)(b + 1)(c + 1)",
                    "Product of two numbers: a * b = HCF(a, b) * LCM(a, b)",
                    "Number of trailing zeros in n! = floor(n/5) + floor(n/25) + floor(n/125) + ..."
                ],
                "points": [
                    "Perfect squares always have an odd number of positive factors.",
                    "Divisors of 72 = 2^3 * 3^2 count to (3+1)*(2+1) = 12 factors.",
                    "Any prime > 3 always leaves remainder 1 or 5 (i.e., 6k +/- 1) when divided by 6."
                ],
                "table": {
                    "headers": ["Divisor", "Divisibility Condition", "Example Check"],
                    "rows": [
                        ["4 / 8 / 16", "Last 2 / 3 / 4 digits divisible", "5128 -> 128/8 = 16 (Divisible)"],
                        ["3 / 9", "Sum of digits divisible by 3 or 9", "738 -> 7+3+8 = 18 (Divisible by 9)"],
                        ["11", "|(Odd-pos sum) - (Even-pos sum)| = 0 or 11k", "9185 -> (9+8)-(1+5) = 11 (Yes)"],
                        ["7 / 13", "Alternating blocks of 3 digits from right", "Use co-prime decomposition for 72=8*9"]
                    ]
                }
            },
            {
                "heading": "Unit Digit Cyclicity & Last Two Digits",
                "paragraphs": [
                    "For any integer a^n, the units digit depends solely on the base's last digit and exponent mod 4 (with remainder 0 mapped to power 4 for cyclicity bases {2, 3, 7, 8}). Bases ending in {0, 1, 5, 6} are invariant across all positive integer powers.",
                    "Bases ending in 4 repeat with period 2 (4^odd ends in 4, 4^even ends in 6), while bases ending in 9 repeat with period 2 (9^odd -> 9, 9^even -> 1)."
                ],
                "formulas": [
                    "UnitDigit(x^n) = UnitDigit((x % 10)^((n - 1) % 4 + 1)) for base digits 2,3,7,8",
                    "7^2026 mod 10 -> 2026 mod 4 = 2 -> 7^2 ends in 9"
                ],
                "points": [
                    "For factorials k! with k >= 5, every factorial ends in 0, simplifying large sums cleanly.",
                    "To verify divisibility by 88, check divisibility independently by co-prime pair (8, 11)."
                ]
            },
            {
                "heading": "Modular Arithmetic, Fermat & Euler Remainder Theorems",
                "paragraphs": [
                    "Remainder problems simplify drastically using modular congruence: if A = B * q + r, we write A equiv r (mod B). Congruence preserves addition, subtraction, and multiplication before final modulo reduction.",
                    "Euler's Totient phi(n) counts integers <= n co-prime to n. Whenever HCF(a, n) = 1, a^phi(n) equiv 1 (mod n). For prime p, phi(p) = p - 1 (Fermat's Little Theorem)."
                ],
                "formulas": [
                    "Fermat: a^(p-1) equiv 1 (mod p) for prime p not dividing a",
                    "Negative Remainder Trick: 2^10 mod 9 -> (2^3)^3 * 2 equiv (-1)^3 * 2 = -2 -> 7 (mod 9)"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Find the number of trailing zeros in 125!", "solution": "Sum floor divisions by powers of 5: floor(125/5) + floor(125/25) + floor(125/125) = 25 + 5 + 1 = 31.", "answer": "31 trailing zeros"},
            {"problem": "What is the remainder when 3^45 is divided by 7?", "solution": "By Fermat's Theorem, 3^6 equiv 1 (mod 7). Write 45 = 6*7 + 3. Hence 3^45 equiv (3^6)^7 * 3^3 equiv 1 * 27 equiv 6 (mod 7).", "answer": "6"},
            {"problem": "Find missing digits x and y in 7-digit 56x34y4 if divisible by 72.", "solution": "72 = 8 * 9. Divisibility by 8 checks 4y4: valid y in {2, 6} (wait: 424/8=53, 464/8=58; wait 404 not div, 424 is div, 464 is div). Digit sum = 22 + x + y. If y=2, 24+x -> x=3 (27). If y=6, 28+x -> x=8 (36). Smallest pair is x=3, y=2.", "answer": "Smallest (x, y) = (3, 2); also (8, 6)"},
            {"problem": "Two numbers have HCF 12 and LCM 216. If one is 36, find the other.", "solution": "Other = (HCF * LCM) / First = (12 * 216) / 36 = 216 / 3 = 72.", "answer": "72"}
        ],
        "common_mistakes": [
            "Using exponent mod 4 = 0 directly as power 0 instead of power 4 (e.g., treating 2^40 as 2^0 = 1 instead of 2^4 = 16 -> ends in 6).",
            "Checking divisibility by 24 using factors 4 and 6, which are NOT co-prime (use 3 and 8 instead).",
            "Forgetting negative remainders must be adjusted by adding the divisor at the end."
        ],
        "shortcuts_tips": [
            "For LCM of fractions: LCM(a/b, c/d) = LCM(numerators) / HCF(denominators).",
            "For HCF of fractions: HCF(a/b, c/d) = HCF(numerators) / LCM(denominators).",
            "Count factors quickly by incrementing each prime exponent by 1 and multiplying."
        ],
        "practice_questions": [
            {"question": "What is the units digit of 23^47 + 17^25?", "options": ["4", "8", "0", "2"], "answer": "4", "explanation": "23^47 -> 3^(47 mod 4) = 3^3 ends in 7. 17^25 -> 7^(25 mod 4) = 7^1 ends in 7. Wait: 7 + 7 = 14 -> units digit is 4."},
            {"question": "How many positive factors does 360 have?", "options": ["18", "24", "20", "16"], "answer": "24", "explanation": "360 = 2^3 * 3^2 * 5^1. Factors = (3+1)*(2+1)*(1+1) = 4 * 3 * 2 = 24."},
            {"question": "Find the least 4-digit number divisible by 12, 15, and 18.", "options": ["1080", "1020", "1260", "1140"], "answer": "1080", "explanation": "LCM(12, 15, 18) = 180. Least multiple >= 1000 is 180 * 6 = 1080."},
            {"question": "Find remainder when (67^67 + 67) is divided by 68.", "options": ["66", "67", "1", "0"], "answer": "66", "explanation": "67 equiv -1 (mod 68). (-1)^67 + (-1) = -2 equiv 66 (mod 68)."},
            {"question": "Number of trailing zeros in 100! is:", "options": ["20", "24", "25", "22"], "answer": "24", "explanation": "floor(100/5) + floor(100/25) = 20 + 4 = 24."},
            {"question": "If N = 4p + 3, what is remainder of 2N divided by 4?", "options": ["0", "1", "2", "3"], "answer": "2", "explanation": "2N = 8p + 6 = 4(2p+1) + 2, so remainder is 2."}
        ],
        "revision_summary": [
            "Always factor composite divisors into co-prime factors.",
            "1 is neither prime nor composite; 2 is the smallest and only even prime.",
            "phi(p) = p - 1 for primes; use negative remainder +/-1 shortcuts wherever close to divisor multiples."
        ],
        "references": [
            "Testora Quiz Academic Mathematics Curriculum - https://testoraquiz.com",
            "NCERT Class 10 Mathematics (Real Numbers) - https://ncert.nic.in"
        ]
    },
    {
        "slug": "qa_02_simplification_surds_approximation",
        "title": "Quantitative Aptitude: Simplification, BODMAS, Surds & Indices",
        "category": "quantitative_aptitude",
        "category_display": "Quantitative Aptitude",
        "subcategory": "Simplification & Algebra",
        "exam_name": "SSC, IBPS Clerk, SBI Clerk & Campus Placements",
        "subject": "Quantitative Aptitude",
        "topic": "Simplification & Surds",
        "difficulty": "Beginner",
        "description": "Learn VBODMAS operator hierarchy, algebraic identities, laws of indices, rationalization of surds, and fast approximation strategies for Banking/SSC tests.",
        "prerequisites": "Multiplication tables up to 25, squares to 30, and cubes to 15.",
        "syllabus_weightage": "5-10 rapid-fire marks in IBPS/SBI Clerk Prelims and 1-2 questions in TCS/Wipro.",
        "diagram_nodes": ["Vinculum/Bar", "Brackets ()[]{}", "Orders & Roots", "Divide/Multiply", "Add/Subtract"],
        "diagram_title": "VBODMAS Execution Priority",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 2,
        "learning_objectives": [
            "Execute nested expressions cleanly under VBODMAS precedence rules.",
            "Simplify surd radicals using conjugate rationalization.",
            "Apply algebraic identities like (a+b)^2, (a^3 - b^3) to eliminate brute arithmetic.",
            "Estimate numerical expressions within +/-1% error in banking approximation sets."
        ],
        "concepts": [
            {
                "heading": "VBODMAS Hierarchy & Digital Root Checks",
                "paragraphs": [
                    "VBODMAS dictates strict evaluation precedence: Vinculum (horizontal bar), Brackets (round -> curly -> square), Of (multiplication tighter than division), Division & Multiplication (left-to-right), and Addition & Subtraction (left-to-right).",
                    "In exact option-based arithmetic questions, Digital Root (mod 9 sum of digits) eliminates wrong choices in seconds without completing long multi-digit multiplications."
                ],
                "formulas": [
                    "DigitalRoot(a * b) = DigitalRoot(DigitalRoot(a) * DigitalRoot(b))",
                    "(a^2 - b^2) = (a - b)(a + b);  (a^3 + b^3)/(a^2 - ab + b^2) = a + b"
                ],
                "table": {
                    "headers": ["Rule", "Law of Indices", "Surd Conjugate Form"],
                    "rows": [
                        ["Product Rule", "a^m * a^n = a^(m+n)", "sqrt(a) * sqrt(b) = sqrt(ab)"],
                        ["Quotient Rule", "a^m / a^n = a^(m-n)", "1/(sqrt(a) + sqrt(b)) * (sqrt(a)-sqrt(b))"],
                        ["Power Rule", "(a^m)^n = a^(mn)", "Nested sqrt(x + sqrt(x + ...)) -> solve k(k+1)=x"],
                        ["Zero / Negative", "a^0 = 1 (a!=0); a^-n = 1/a^n", "Rationalize denominator before adding terms"]
                    ]
                }
            },
            {
                "heading": "Square Roots, Cube Roots & Approximation Rounding",
                "paragraphs": [
                    "To extract exact cube roots of 4-to-6 digit perfect cubes, inspect the units digit directly (cubes 0-9 map uniquely: 2<->8, 3<->7, others self-map), strip the last three digits, and take the largest cube integer <= the leading block.",
                    "In IBPS approximation sets where options are spaced well apart (>= 5%), round decimals >= 0.5 up cleanly while compensating opposing rounding errors in multiplication."
                ],
                "points": [
                    "Cube ending map: 1->1, 2->8, 3->7, 4->4, 5->5, 6->6, 7->3, 8->2, 9->9.",
                    "Perfect squares never end in 2, 3, 7, or 8."
                ]
            },
            {
                "heading": "Comparing Surds & Infinite Radicals",
                "paragraphs": [
                    "To compare expressions like sqrt(a) + sqrt(b) against sqrt(c) + sqrt(d) when a+b = c+d, square both expressions: the pair whose product a*b is larger is strictly larger. Conversely, for differences sqrt(a) - sqrt(b) where a - b is constant, smaller individual numbers yield a larger difference."
                ],
                "formulas": [
                    "Infinite ladder: sqrt(p + sqrt(p + sqrt(p + ...))) = (1 + sqrt(1 + 4p)) / 2"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Simplify: (0.85^3 + 0.15^3) / (0.85^2 - 0.85*0.15 + 0.15^2)", "solution": "Using (a^3 + b^3)/(a^2 - ab + b^2) = a + b, substitute a=0.85 and b=0.15 -> 0.85 + 0.15 = 1.0.", "answer": "1"},
            {"problem": "Rationalize and evaluate 1 / (sqrt(5) - 2) + 1 / (sqrt(5) + 2).", "solution": "Sum = ((sqrt(5) + 2) + (sqrt(5) - 2)) / (5 - 4) = 2*sqrt(5).", "answer": "2*sqrt(5)"},
            {"problem": "Find the cube root of 175616.", "solution": "Last digit 6 -> units digit 6. Strip 616 -> remaining 175 sits between 5^3 (125) and 6^3 (216). Tens digit = 5.", "answer": "56"},
            {"problem": "Solve infinite radical x = sqrt(12 + sqrt(12 + sqrt(12 + ...))).", "solution": "x^2 - x - 12 = 0 -> (x - 4)(x + 3) = 0. Since x > 0, x = 4.", "answer": "4"}
        ],
        "common_mistakes": [
            "Evaluating division after 'of' multiplication backwards: 24 / 4 of 2 equals 24 / 8 = 3, NOT 6 * 2 = 12.",
            "Adding surds sqrt(a) + sqrt(b) as sqrt(a+b), which is invalid."
        ],
        "shortcuts_tips": [
            "Memorize reciprocal roots: sqrt(2)=1.414, sqrt(3)=1.732, sqrt(5)=2.236.",
            "Use (a+b)^2 - (a-b)^2 = 4ab whenever symmetric sums/differences appear."
        ],
        "practice_questions": [
            {"question": "Evaluate 36 / 6 of 3 + 5 * 2.", "options": ["12", "28", "14", "16"], "answer": "12", "explanation": "'6 of 3' evaluates first as 18; 36 / 18 = 2; 2 + 10 = 12."},
            {"question": "Find sqrt(20 + sqrt(20 + sqrt(20 + ...))).", "options": ["4", "5", "6", "10"], "answer": "5", "explanation": "20 = 4 * 5; positive root of k(k+1)=20 is 5."},
            {"question": "Cube root of 91125 is:", "options": ["35", "45", "55", "42"], "answer": "45", "explanation": "Ends in 5 -> unit 5; leading 91 lies between 4^3 (64) and 5^3 (125) -> 45."},
            {"question": "Simplify (27)^(2/3) * (16)^(-1/2).", "options": ["9/4", "3/2", "9/2", "4/9"], "answer": "9/4", "explanation": "(3^3)^(2/3) * (4^2)^(-1/2) = 3^2 * 4^-1 = 9/4."},
            {"question": "Approximate: 24.98% of 799.8 + 11.99^2.", "options": ["344", "320", "360", "290"], "answer": "344", "explanation": "25% of 800 + 12^2 = 200 + 144 = 344."},
            {"question": "Which is larger: sqrt(11)+sqrt(2) or sqrt(7)+sqrt(6)?", "options": ["sqrt(11)+sqrt(2)", "sqrt(7)+sqrt(6)", "Both are equal", "Cannot determine"], "answer": "sqrt(7)+sqrt(6)", "explanation": "Sums are both 13, compare products: 11*2=22 vs 7*6=42 -> sqrt(7)+sqrt(6) is larger."}
        ],
        "revision_summary": [
            "'Of' binds tighter than '/' and '*'.",
            "Algebraic factorization collapses multi-digit surd fractions cleanly.",
            "Approximation must respect option gaps before aggressive rounding."
        ],
        "references": [
            "Testora Quiz Quantitative Foundations - https://testoraquiz.com",
            "IBPS CRP Numerical Ability Guidelines - https://www.ibps.in"
        ]
    },
    {
        "slug": "qa_03_percentages_successive",
        "title": "Quantitative Aptitude: Percentages, Base Shifts & Successive Change",
        "category": "quantitative_aptitude",
        "category_display": "Quantitative Aptitude",
        "subcategory": "Arithmetic Core",
        "exam_name": "Placements, CAT, SSC, Banking & CSAT",
        "subject": "Quantitative Aptitude",
        "topic": "Percentages",
        "difficulty": "Intermediate",
        "description": "Comprehensive percentages handbook covering reciprocal fraction equivalents, multiplying factors, successive growth/depreciation, product constancy, and election/Venn problems.",
        "prerequisites": "Fraction multiplication and decimal conversions.",
        "syllabus_weightage": "Core building block for Profit/Loss, SI/CI, and Data Interpretation (15-20% indirect weightage).",
        "diagram_nodes": ["Fraction Equivalent", "Base Check", "Multiplier Scale", "Net Compound %", "Final Answer"],
        "diagram_title": "Multiplying Factor Method for Percentages",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "POPULAR",
        "badge_color": "blue",
        "display_order": 3,
        "learning_objectives": [
            "Convert fractions 1/2 through 1/16 to exact percentages instantly.",
            "Solve successive percentage increases/decreases without intermediate base errors.",
            "Apply product constancy (Price * Consumption = Expenditure) effortlessly."
        ],
        "concepts": [
            {
                "heading": "Benchmark Fraction-to-Percentage Matrix",
                "paragraphs": [
                    "Replacing slow division by 100 with memorized benchmark fractions doubles calculation speed across Data Interpretation and Commercial Math.",
                    "Whenever a percentage exceeds 100% (e.g., 137.5%), decompose as 100% + 37.5% = 1 + 3/8 = 11/8 multiplier."
                ],
                "table": {
                    "headers": ["Fraction", "Percent (%)", "Fraction", "Percent (%)"],
                    "rows": [
                        ["1/2", "50%", "1/8", "12.5%"],
                        ["1/3", "33.33%", "1/9", "11.11%"],
                        ["1/6", "16.67%", "1/11", "9.09%"],
                        ["1/7", "14.28%", "1/12", "8.33%"]
                    ]
                }
            },
            {
                "heading": "Successive Percentage Change & Reversal",
                "paragraphs": [
                    "When a quantity changes successively by a% then b%, the net change is NOT a + b because the second step applies on the new base (1 + a/100).",
                    "If a price increases by r%, the percentage cut needed to restore original value is r/(100 + r) * 100%."
                ],
                "formulas": [
                    "Net % Change = a + b + (a * b) / 100",
                    "Equal +x% and -x% gives constant net loss = -(x^2 / 100)%",
                    "Price * Consumption = Constant -> Delta_C = -Delta_P / (1 + Delta_P)"
                ]
            },
            {
                "heading": "Venn Set Overlaps & Examination Pass Thresholds",
                "paragraphs": [
                    "In two-set surveys, P(A or B) = P(A) + P(B) - P(A and B). Adding individual subject pass percentages directly without subtracting intersection leads to >100% errors."
                ],
                "points": ["Draw a quick two-circle diagram placing the intersection first, then subtract from each circle."]
            }
        ],
        "solved_examples": [
            {"problem": "A salary increases by 20% in year 1 and decreases by 15% in year 2. Find net percentage change.", "solution": "+20 - 15 + (20 * -15)/100 = 5 - 3 = +2%.", "answer": "+2% increase"},
            {"problem": "If sugar price rises by 25%, by what percentage must a family reduce consumption to keep expenditure constant?", "solution": "25% = +1/4 (4 -> 5). Consumption reverses 5 -> 4, reduction = 1/5 = 20%.", "answer": "20%"},
            {"problem": "In an election between 2 candidates, 10% votes were invalid. Winner got 54% of valid votes and won by 1620 votes. Find total votes polled.", "solution": "Winner - Loser = 54% - 46% = 8% of valid votes = 1620 -> Valid = 1620 / 0.08 = 20250. Valid = 90% of polled -> Total = 20250 / 0.9 = 22500.", "answer": "22,500 votes"}
        ],
        "common_mistakes": [
            "Forgetting that 20% more than X does NOT mean X is 20% less than Y.",
            "Confusing percentage points (e.g., 10% -> 15% = +5 percentage points) with relative growth (+50%)."
        ],
        "shortcuts_tips": [
            "Convert 37.5% -> 3/8, 62.5% -> 5/8, 83.33% -> 5/6 instantly before multiplying.",
            "Use ratio scaling (4:5 * 5:6 = 20:30 = 2:3) when 3+ successive steps occur."
        ],
        "practice_questions": [
            {"question": "Find 62.5% of 640.", "options": ["360", "400", "420", "380"], "answer": "400", "explanation": "62.5% = 5/8; 5/8 * 640 = 5 * 80 = 400."},
            {"question": "Radius of a circle increases by 10%. Area increases by:", "options": ["10%", "20%", "21%", "19%"], "answer": "21%", "explanation": "Area scales as r^2: 10 + 10 + (10*10)/100 = 21%."},
            {"question": "60% students passed Math, 70% passed English, 50% passed both. What % passed at least one?", "options": ["80%", "75%", "85%", "90%"], "answer": "80%", "explanation": "60 + 70 - 50 = 80%."},
            {"question": "A town's population grows 10% yearly. From 10,000, what is it after 2 years?", "options": ["12000", "12100", "12200", "11500"], "answer": "12100", "explanation": "10000 * 1.1 * 1.1 = 12100."},
            {"question": "If A earns 25% less than B, B earns how much % more than A?", "options": ["25%", "33.33%", "20%", "30%"], "answer": "33.33%", "explanation": "25 / (100 - 25) * 100 = 25/75 * 100 = 33.33%."}
        ],
        "revision_summary": [
            "Denominator is always the reference base.",
            "Equal +x% and -x% always yields -(x^2/100)% net change."
        ],
        "references": [
            "Testora Quiz Arithmetic Notes - https://testoraquiz.com",
            "NCERT Class 8 Comparing Quantities - https://ncert.nic.in"
        ]
    },
    {
        "slug": "qa_04_profit_loss_discount",
        "title": "Quantitative Aptitude: Profit, Loss, Marked Price & False Weights",
        "category": "quantitative_aptitude",
        "category_display": "Quantitative Aptitude",
        "subcategory": "Commercial Arithmetic",
        "exam_name": "TCS NQT, Infosys, SSC, CAT & Banking",
        "subject": "Quantitative Aptitude",
        "topic": "Profit & Loss",
        "difficulty": "Intermediate",
        "description": "Master CP-SP-MP relationship, successive discounts, dishonest dealer faulty balance formulas, and equal SP same-% gain/loss cases.",
        "prerequisites": "Percentage multipliers.",
        "syllabus_weightage": "1-3 questions consistently in all corporate placement and competitive exams.",
        "diagram_nodes": ["Cost Price (CP)", "Markup (+m%)", "Marked Price (MP)", "Discount (-d%)", "Selling Price (SP)"],
        "diagram_title": "Commercial Pricing Chain",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 4,
        "learning_objectives": [
            "Distinguish profit % base (CP) cleanly from discount % base (MP).",
            "Relate CP/MP directly via CP * (100 + P%) = MP * (100 - D%).",
            "Solve faulty weight and adulteration profit scenarios accurately."
        ],
        "concepts": [
            {
                "heading": "CP, SP & MP Linking Identity",
                "paragraphs": [
                    "Profit or loss percentage is always measured over Cost Price (CP) unless a problem explicitly instructs calculation on Selling Price. Discount is strictly calculated on Marked Price (MP).",
                    "Equating SP from both directions gives a universal one-line bridge linking CP and MP without finding intermediate SP."
                ],
                "formulas": [
                    "CP / MP = (100 - Discount%) / (100 + Profit%)",
                    "Equivalent Discount of d1% & d2% = d1 + d2 - (d1 * d2)/100"
                ],
                "table": {
                    "headers": ["Scenario", "Governing Formula", "Key Trap"],
                    "rows": [
                        ["Two items, same SP, +x% and -x%", "Always Loss = (x^2 / 100)%", "Not 0% net because CPs differ"],
                        ["False weight (gives w instead of W)", "Gain% = ((W - w) / w) * 100", "Denominator is delivered weight w"],
                        ["m articles CP = n articles SP", "Profit% = ((m - n) / n) * 100", "Divide by sold count n, not m"]
                    ]
                }
            },
            {
                "heading": "Successive Discounts & Buy-Get Offers",
                "paragraphs": [
                    "'Buy 5 Get 3 Free' delivers 8 articles while charging only for 5. Discount% = Free / TotalDelivered * 100 = 3/8 * 100 = 37.5%."
                ],
                "points": ["Successive discounts d1% and d2% yield smaller total discount than d1 + d2."]
            }
        ],
        "solved_examples": [
            {"problem": "A shopkeeper marks goods 40% above CP and gives 20% discount. Find profit %.", "solution": "Let CP=100 -> MP=140 -> SP=140*0.8 = 112. Profit = 12%.", "answer": "12% profit"},
            {"problem": "A dealer sells at CP but uses a 900g weight instead of 1kg. Find actual gain %.", "solution": "Gain% = (1000 - 900) / 900 * 100 = 100/9 = 11.11%.", "answer": "11.11%"},
            {"problem": "Cost price of 15 pens equals selling price of 12 pens. Find gain %.", "solution": "(15 - 12)/12 * 100 = 3/12 * 100 = 25%.", "answer": "25% profit"}
        ],
        "common_mistakes": [
            "Dividing faulty-weight profit by 1000g instead of actual costed weight 900g.",
            "Applying discount % directly onto CP instead of MP."
        ],
        "shortcuts_tips": [
            "CP:MP = (100 - D):(100 + P) solves most markup-discount problems in one step."
        ],
        "practice_questions": [
            {"question": "By selling an article for Rs 480, a trader loses 20%. At what price should he sell to gain 20%?", "options": ["Rs 720", "Rs 640", "Rs 680", "Rs 700"], "answer": "Rs 720", "explanation": "80% CP = 480 -> CP = 600. 120% CP = 720."},
            {"question": "Single discount equivalent to two successive discounts of 20% and 10%:", "options": ["30%", "28%", "26%", "32%"], "answer": "28%", "explanation": "20 + 10 - (20*10)/100 = 28%."},
            {"question": "Buy 3 Get 1 Free corresponds to what discount %?", "options": ["33.33%", "25%", "20%", "40%"], "answer": "25%", "explanation": "1 free out of 4 delivered = 1/4 = 25%."},
            {"question": "Two watches sold at Rs 990 each, one at 10% gain and other at 10% loss. Net effect:", "options": ["No profit no loss", "1% loss", "1% gain", "2% loss"], "answer": "1% loss", "explanation": "(10^2)/100 = 1% loss always when SP is equal."},
            {"question": "CP of 20 items equals SP of 25 items. Find loss %:", "options": ["20%", "25%", "16.67%", "15%"], "answer": "20%", "explanation": "(20-25)/25 * 100 = -20% (20% loss)."}
        ],
        "revision_summary": [
            "Default Profit/Loss base is CP; Discount base is MP.",
            "Delivered weight is the true cost denominator in false-scale questions."
        ],
        "references": ["Testora Quiz Quantitative Series - https://testoraquiz.com"]
    },
    {
        "slug": "qa_05_ratio_proportion_partnership",
        "title": "Quantitative Aptitude: Ratio, Proportion, Variation & Partnerships",
        "category": "quantitative_aptitude",
        "category_display": "Quantitative Aptitude",
        "subcategory": "Arithmetic & Algebra",
        "exam_name": "Placements, CAT, SSC & Banking",
        "subject": "Quantitative Aptitude",
        "topic": "Ratio & Partnership",
        "difficulty": "Beginner",
        "description": "Learn ratio merging, componendo-dividendo, mean & third proportionals, direct/inverse variations, age word problems, and time-weighted business partnerships.",
        "prerequisites": "Linear equations and HCF simplification.",
        "syllabus_weightage": "1-3 questions in every aptitude screen and DI set.",
        "diagram_nodes": ["Align Common Term", "Scale Multipliers", "Investment x Time", "Allocate Profit Share", "Verify Total"],
        "diagram_title": "Partnership & Ratio Balancing Flow",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 5,
        "learning_objectives": [
            "Merge chained ratios A:B and B:C seamlessly into A:B:C:D.",
            "Compute mean, third, and fourth proportionals rapidly.",
            "Distribute business profits proportional to Investment * Time Duration."
        ],
        "concepts": [
            {
                "heading": "Merging Ratios, Componendo-Dividendo & Proportionals",
                "paragraphs": [
                    "When given A:B = 2:3 and B:C = 4:5, scale both so common term B equals LCM(3,4) = 12: A:B = 8:12 and B:C = 12:15 -> A:B:C = 8:12:15.",
                    "If a:b :: c:d, then b and c are means while a and d are extremes (a*d = b*c). For continuous proportion a:b :: b:c, b = sqrt(ac) is Mean Proportional and c = b^2 / a is Third Proportional."
                ],
                "formulas": [
                    "Componendo-Dividendo: if a/b = c/d then (a+b)/(a-b) = (c+d)/(c-d)",
                    "Partnership Share Ratio = (I_1 * T_1) : (I_2 * T_2) : (I_3 * T_3)"
                ],
                "points": [
                    "Difference in two individuals' ages remains invariant across all years!",
                    "For working partner clauses, deduct monthly salary before splitting residual profit in capital*time ratio."
                ]
            },
            {
                "heading": "Coins, Incomes & Mixtures via Ratio Multipliers",
                "paragraphs": [
                    "When incomes ratio is a:b, savings difference can often be matched by multiplying one ratio so the vertical difference (Income - Expenditure) matches identically."
                ]
            }
        ],
        "solved_examples": [
            {"problem": "A starts business with Rs 40,000; 4 months later B joins with Rs 60,000. Find profit ratio at year end.", "solution": "A's product = 40000 * 12 = 480000; B's product = 60000 * 8 = 480000. Ratio = 1:1.", "answer": "1 : 1"},
            {"problem": "Find the mean proportional between 9 and 25.", "solution": "Mean proportional = sqrt(9 * 25) = 3 * 5 = 15.", "answer": "15"},
            {"problem": "If (3x + 2y) : (3x - 2y) = 5 : 3, find x : y.", "solution": "By Componendo-Dividendo, 3x / 2y = (5+3)/(5-3) = 8/2 = 4 -> x/y = 8/3.", "answer": "8 : 3"}
        ],
        "common_mistakes": [
            "Using remaining duration incorrectly when a partner joins 'after 4 months' (active time is 12 - 4 = 8 months).",
            "Adding/subtracting raw ratio parts instead of true scaled units when comparing independent ratios."
        ],
        "shortcuts_tips": [
            "Check divisibility of final total share directly against sum of ratio parts to filter MCQ options fast."
        ],
        "practice_questions": [
            {"question": "If A:B = 3:4 and B:C = 6:7, find A:B:C.", "options": ["9:12:14", "3:6:7", "6:8:14", "9:10:14"], "answer": "9:12:14", "explanation": "LCM(4,6)=12 -> 9:12 and 12:14 -> 9:12:14."},
            {"question": "Fourth proportional to 4, 9, 12 is:", "options": ["24", "27", "18", "36"], "answer": "27", "explanation": "4*x = 9*12 -> x = 108/4 = 27."},
            {"question": "Present age ratio of Ram and Shyam is 4:5. In 6 years it becomes 5:6. Find Ram's current age.", "options": ["24", "30", "20", "28"], "answer": "24", "explanation": "1 unit shift = 6 years -> Ram = 4 * 6 = 24."},
            {"question": "A bag has Rs 1, 50p, 25p coins in ratio 2:3:4 totaling Rs 180. Count 50p coins.", "options": ["120", "90", "80", "160"], "answer": "120", "explanation": "Value ratio = 2 : 1.5 : 1 = 4.5 units = 180 -> 1 unit = 40. 50p coins = 3*40 = 120."}
        ],
        "revision_summary": [
            "Partnership profit follows Investment * Active Months.",
            "Mean proportional of a, b is sqrt(ab)."
        ],
        "references": ["Testora Quiz Quantitative Series - https://testoraquiz.com"]
    },
    {
        "slug": "qa_06_time_work_pipes_cisterns",
        "title": "Quantitative Aptitude: Time & Work, Efficiency & Pipes-Cisterns",
        "category": "quantitative_aptitude",
        "category_display": "Quantitative Aptitude",
        "subcategory": "Work Rate Problems",
        "exam_name": "Placements, GATE, SSC, Banking & CAT",
        "subject": "Quantitative Aptitude",
        "topic": "Time & Work",
        "difficulty": "Intermediate",
        "description": "Solve work-rate problems cleanly using the LCM Total Work method, Chain Rule (M1*D1*H1/W1), alternate-day cycles, efficiency ratios, and outlet leak pipes.",
        "prerequisites": "LCM computation and basic ratio inverse relation.",
        "syllabus_weightage": "1-3 high-scoring questions in every placement aptitude and government test.",
        "diagram_nodes": ["Take Days LCM", "Assign Daily Units", "Sum Team Rate", "Handle Cycles/Leaks", "Total / Rate = Days"],
        "diagram_title": "Zero-Fraction LCM Work Method",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 6,
        "learning_objectives": [
            "Eliminate fraction addition using Total Work = LCM(given days).",
            "Solve alternate-day work and negative outlet pipe cycles without off-by-one bugs.",
            "Apply Chain Rule M1*D1*H1/W1 = M2*D2*H2/W2 and Wage splitting rules."
        ],
        "concepts": [
            {
                "heading": "The Zero-Fraction LCM Efficiency Method",
                "paragraphs": [
                    "Instead of adding 1/A + 1/B fractions, assign Total Work W = LCM(time_A, time_B, ...). Each worker's daily output becomes an exact integer unit/day = W / days.",
                    "Efficiency is strictly inversely proportional to time taken for fixed work. Wages earned on a contract split directly in proportion to total work contributed by each worker (Efficiency * Days Worked), NOT days alone unless all work together full time."
                ],
                "formulas": [
                    "Work = Efficiency * Time",
                    "Chain Rule: (M1 * D1 * H1 * E1) / W1 = (M2 * D2 * H2 * E2) / W2",
                    "Pipes: Net rate = Sum(Inlet rates) - Sum(Outlet rates)"
                ],
                "table": {
                    "headers": ["Pattern", "Modeling Rule", "Precision Check"],
                    "rows": [
                        ["A leaves after t days", "Subtract t*(rate_A+rate_B), divide rest by rate_B", "Check total days vs remaining days"],
                        ["Alternate days (A then B)", "Combine 2 days as 1 cycle; stop before overflow", "Handle fractional final turn carefully"],
                        ["Men & Women equations", "Form linear system m_rate & w_rate from OR/AND data", "Convert whole team to single unit"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "A finishes a job in 12 days and B in 18 days. Working together, how long do they take?", "solution": "LCM(12,18)=36 units. A=3 u/d, B=2 u/d -> Together=5 u/d -> Time = 36/5 = 7.2 days (7d 4.8h).", "answer": "7.2 days"},
            {"problem": "A fills a tank in 10h, B in 15h, while waste pipe C empties it in 12h. All 3 open together: time to fill?", "solution": "LCM(10,15,12)=60 units. A=+6, B=+4, C=-5 -> Net = +5 units/h -> 60/5 = 12 hours.", "answer": "12 hours"},
            {"problem": "A (10d) and B (15d) work on alternate days starting with A. Find total days.", "solution": "Total=30 units. A=3, B=2 -> 2-day cycle = 5 units. 6 full cycles * 2 = 12 days = 30 units exactly.", "answer": "12 days"}
        ],
        "common_mistakes": [
            "Applying final cycle remainder time on the combined rate instead of strictly the worker whose turn comes next!",
            "Splitting contractor wages by time ratio when workers have different efficiencies."
        ],
        "shortcuts_tips": [
            "If A & B together take T days, A alone T+a, B alone T+b -> then T = sqrt(a * b)!"
        ],
        "practice_questions": [
            {"question": "A is twice as efficient as B. Together they finish in 14 days. Days for A alone:", "options": ["21", "28", "42", "18"], "answer": "21", "explanation": "A=2, B=1 -> Total work = 3 * 14 = 42 units -> A alone = 42/2 = 21 days."},
            {"question": "15 men complete a road in 20 days working 8h/day. Days for 20 men at 6h/day:", "options": ["20", "18", "24", "15"], "answer": "20", "explanation": "15*20*8 = 20*D*6 -> D = 2400/120 = 20 days."},
            {"question": "Pipe P fills in 8h, leak empties full tank in 24h. Time to fill with leak open:", "options": ["12h", "10h", "16h", "14h"], "answer": "12h", "explanation": "Cap=24. P=+3, Leak=-1 -> Net=+2 -> 24/2 = 12h."},
            {"question": "A & B take T days together. A alone takes T+4, B alone takes T+9. Find T:", "options": ["6", "5", "8", "13"], "answer": "6", "explanation": "T = sqrt(4 * 9) = 6 days."}
        ],
        "revision_summary": [
            "Always set Total Work = LCM of individual day counts.",
            "Chain rule scales Men * Days * Hours / Work."
        ],
        "references": ["Testora Quiz Quantitative Series - https://testoraquiz.com"]
    },
    {
        "slug": "qa_07_time_speed_distance_trains_boats",
        "title": "Quantitative Aptitude: Time, Speed, Distance, Relative Motion, Trains & Boats",
        "category": "quantitative_aptitude",
        "category_display": "Quantitative Aptitude",
        "subcategory": "Kinematics & Motion",
        "exam_name": "Placements, CAT, SSC, GATE & Banking",
        "subject": "Quantitative Aptitude",
        "topic": "Time Speed Distance",
        "difficulty": "Intermediate",
        "description": "Master km/h <-> m/s conversions, harmonic mean average speed, relative velocity, train crossing poles/platforms, upstream/downstream boats, and circular tracks.",
        "prerequisites": "Proportionality and basic algebraic equations.",
        "syllabus_weightage": "2-4 questions across TCS, Accenture, Infosys, SSC, and CAT.",
        "diagram_nodes": ["Unit Sync (m/s or km/h)", "Identify Frame", "Relative Speed (+ or -)", "Total Distance Sum", "Distance / Speed"],
        "diagram_title": "Relative Motion & Train Problem Pipeline",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 7,
        "learning_objectives": [
            "Convert speeds instantaneously between km/h (* 5/18) and m/s (* 18/5).",
            "Apply harmonic mean 2*u*v/(u+v) for equal-distance average speed.",
            "Calculate crossing times for trains/platforms and circular track meeting times."
        ],
        "concepts": [
            {
                "heading": "Average Speed & Inverse Time-Speed Proportionality",
                "paragraphs": [
                    "Average Speed ALWAYS equals Total Distance / Total Time, never arithmetic average of speeds unless times spent at each speed are identical. For two equal distances covered at speeds u and v, average speed is the Harmonic Mean: 2uv / (u + v).",
                    "When distance is fixed, Speed is inversely proportional to Time: walking at 3/4 normal speed raises time to 4/3 normal time (+1/3 increase)."
                ],
                "formulas": [
                    "km/h to m/s: multiply by 5/18; m/s to km/h: multiply by 18/5",
                    "Train crossing pole = L_train / V; Train crossing bridge = (L_train + L_bridge) / V",
                    "Upstream U = B - S, Downstream D = B + S -> Still water B = (D+U)/2, Stream S = (D-U)/2"
                ],
                "table": {
                    "headers": ["Case", "Relative Speed", "Distance Covered"],
                    "rows": [
                        ["Opposite direction trains", "V1 + V2", "L1 + L2"],
                        ["Same direction overtaking", "|V1 - V2|", "L1 + L2"],
                        ["Circular track first meeting (Opposite)", "V1 + V2", "Track Length C"],
                        ["Circular track first meeting at Start", "N/A (Time LCM)", "LCM(C/V1, C/V2)"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "A 150m train runs at 72 km/h. How long to cross a 250m platform?", "solution": "Speed = 72 * 5/18 = 20 m/s. Distance = 150 + 250 = 400m. Time = 400/20 = 20 sec.", "answer": "20 seconds"},
            {"problem": "A man drives A->B at 40 km/h and returns at 60 km/h. Find average speed.", "solution": "Equal distance -> 2*40*60 / (40+60) = 4800/100 = 48 km/h.", "answer": "48 km/h"},
            {"problem": "A boat goes 24 km downstream in 2h and returns upstream in 3h. Find speed of stream.", "solution": "D = 12 km/h, U = 8 km/h. Stream S = (12 - 8)/2 = 2 km/h.", "answer": "2 km/h"}
        ],
        "common_mistakes": [
            "Mixing km/h speeds with meter lengths without applying 5/18 conversion.",
            "Averaging (40+60)/2 = 50 km/h for round-trip equal-distance journeys instead of 48 km/h."
        ],
        "shortcuts_tips": [
            "18 km/h = 5 m/s, 36 km/h = 10 m/s, 54 km/h = 15 m/s, 72 km/h = 20 m/s, 90 km/h = 25 m/s."
        ],
        "practice_questions": [
            {"question": "Walking at 4/5 usual speed, a commuter is 12 min late. Usual travel time is:", "options": ["48 min", "60 min", "40 min", "36 min"], "answer": "48 min", "explanation": "New time = 5/4 T -> extra 1/4 T = 12 min -> T = 48 min."},
            {"question": "Convert 25 m/s to km/h:", "options": ["72", "80", "90", "108"], "answer": "90", "explanation": "25 * 18/5 = 90 km/h."},
            {"question": "Two cars start 300 km apart towards each other at 45 and 55 km/h. Meeting time:", "options": ["2.5h", "3h", "3.5h", "4h"], "answer": "3h", "explanation": "Rel speed = 100 km/h -> 300/100 = 3 hours."},
            {"question": "A 200m train passes a stationary man in 10s. Speed in km/h is:", "options": ["54", "60", "72", "80"], "answer": "72", "explanation": "200/10 = 20 m/s = 20 * 18/5 = 72 km/h."}
        ],
        "revision_summary": [
            "Equal distances -> Harmonic mean 2uv/(u+v).",
            "Multiples of 18 km/h map cleanly to multiples of 5 m/s."
        ],
        "references": ["Testora Quiz Kinematics Module - https://testoraquiz.com"]
    },
    {
        "slug": "qa_08_simple_compound_interest",
        "title": "Quantitative Aptitude: Simple Interest, Compound Interest & Installments",
        "category": "quantitative_aptitude",
        "category_display": "Quantitative Aptitude",
        "subcategory": "Financial Arithmetic",
        "exam_name": "Placements, Banking PO, SSC & CAT",
        "subject": "Quantitative Aptitude",
        "topic": "Simple & Compound Interest",
        "difficulty": "Intermediate",
        "description": "Learn SI linearity, CI compounding frequency, 2-year/3-year (CI - SI) difference formulas, Pascal triangle tree method, and equal installment schedules.",
        "prerequisites": "Percentages and successive multipliers.",
        "syllabus_weightage": "1-3 questions in SSC, IBPS PO, Accenture, and Capgemini tests.",
        "diagram_nodes": ["Identify Principal P", "Check Compounding Freq", "Compute Effective Rate", "Diff = Interest-on-Interest", "Verify Maturity"],
        "diagram_title": "Interest Compounding Decision Tree",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 8,
        "learning_objectives": [
            "Compute CI across annual, half-yearly, and quarterly compounding cycles.",
            "Solve 2-year and 3-year CI vs SI difference problems via exact identities.",
            "Evaluate EMI/annual equal installment amounts cleanly."
        ],
        "concepts": [
            {
                "heading": "Simple vs Compound Interest & Exact Difference Formulas",
                "paragraphs": [
                    "Simple Interest accrues linearly every year strictly on the original Principal P. Compound Interest earns interest upon prior accumulated interest, functioning as successive percentage growth of r% each compounding period.",
                    "Half-yearly compounding doubles periods (2n) and halves annual rate (R/2); quarterly compounding uses 4n periods and R/4."
                ],
                "formulas": [
                    "SI = (P * R * T) / 100",
                    "CI Amount = P * (1 + R/100)^n",
                    "2-Year (CI - SI) = P * (R / 100)^2",
                    "3-Year (CI - SI) = P * (R/100)^2 * (3 + R/100)"
                ],
                "table": {
                    "headers": ["Doubling Rule (CI)", "2-Yr Effective CI%", "Tree Coefficients (Pascal)"],
                    "rows": [
                        ["If P becomes k*P in T yrs -> k^m*P in mT yrs", "At 10%: 10+10+1 = 21%", "2 Years: 2, 1"],
                        ["Half-yearly: Rate=R/2, Time=2T", "At 5%: 5+5+0.25 = 10.25%", "3 Years: 3, 3, 1"],
                        ["Quarterly: Rate=R/4, Time=4T", "At 20%: 20+20+4 = 44%", "4 Years: 4, 6, 4, 1"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Difference between CI and SI on a sum for 2 years at 10% p.a. is Rs 65. Find Principal.", "solution": "CI - SI = P * (10/100)^2 = P / 100 = 65 -> P = Rs 6,500.", "answer": "Rs 6,500"},
            {"problem": "A sum doubles itself in 5 years under CI. In how many years will it become 8 times?", "solution": "8 = 2^3 -> Number of 5-year doubling blocks = 3 -> 3 * 5 = 15 years.", "answer": "15 years"},
            {"problem": "Find effective annual yield of 10% p.a. compounded half-yearly.", "solution": "Two cycles of 5%: 5 + 5 + (5*5)/100 = 10.25%.", "answer": "10.25%"}
        ],
        "common_mistakes": [
            "Applying CI doubling rule (multiplicative factors in equal times) to SI (which grows additively!)."
        ],
        "shortcuts_tips": [
            "Use tree method (Year 1 interest -> Year 2 interest-on-interest) for ugly rates like 12.5% = 1/8."
        ],
        "practice_questions": [
            {"question": "CI - SI on Rs 10,000 for 2 years at 8% p.a. is:", "options": ["Rs 64", "Rs 80", "Rs 128", "Rs 32"], "answer": "Rs 64", "explanation": "10000 * (8/100)^2 = 10000 * 64/10000 = Rs 64."},
            {"question": "In how many years does Rs 5000 double at 12.5% SI?", "options": ["6", "8", "10", "5"], "answer": "8", "explanation": "Interest needed = P -> 100% / 12.5% = 8 years."},
            {"question": "At CI, Rs 2400 becomes Rs 3000 in 4 years. What does it become in 8 years?", "options": ["Rs 3600", "Rs 3750", "Rs 3900", "Rs 4000"], "answer": "Rs 3750", "explanation": "4-yr factor = 3000/2400 = 5/4 -> Next 4 yrs = 3000 * 5/4 = Rs 3750."},
            {"question": "CI on Rs 8000 for 1 year at 20% compounded half-yearly is:", "options": ["Rs 1600", "Rs 1680", "Rs 1720", "Rs 1640"], "answer": "Rs 1680", "explanation": "Effective rate = 10+10+1 = 21%. 21% of 8000 = Rs 1680."}
        ],
        "revision_summary": [
            "2-Yr CI - SI = P*(R/100)^2.",
            "CI scales multiplicatively in equal intervals; SI adds equal rupee increments."
        ],
        "references": ["Testora Quiz Financial Math - https://testoraquiz.com"]
    },
    {
        "slug": "qa_09_permutations_combinations_probability",
        "title": "Quantitative Aptitude: Permutations, Combinations & Probability",
        "category": "quantitative_aptitude",
        "category_display": "Quantitative Aptitude",
        "subcategory": "Combinatorics & Chance",
        "exam_name": "Placements, CAT, GATE, JEE & Banking",
        "subject": "Quantitative Aptitude",
        "topic": "Permutations & Probability",
        "difficulty": "Hard",
        "description": "Master Counting Principle, linear/circular arrangements, word repetitions, gap/bundle constraints, Bayes' theorem, dice/cards probability, and binomial distributions.",
        "prerequisites": "Factorials and basic fraction arithmetic.",
        "syllabus_weightage": "2-4 questions in TCS Digital, Infosys SP, GATE CS, CAT, and IBPS PO.",
        "diagram_nodes": ["Order Matters?", "nPr (Arrange) / nCr (Select)", "Check Constraints", "Total Outcome Space", "Favorable / Total"],
        "diagram_title": "Combinatorics vs Probability Decision Gate",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "POPULAR",
        "badge_color": "amber",
        "display_order": 9,
        "learning_objectives": [
            "Distinguish selection (nCr) cleanly from ordered arrangement (nPr).",
            "Handle identical items, 'never together' gap counts, and circular arrangements (n-1)!.",
            "Calculate conditional probabilities, complement 'at least one' probabilities, and Bayes updates."
        ],
        "concepts": [
            {
                "heading": "Fundamental Counting & Restricted Arrangements",
                "paragraphs": [
                    "AND implies multiplication of independent stages; OR across mutually exclusive options implies addition. Selecting r items from n is nCr = n! / (r!(n-r)!); arranging them sequentially adds r! ways yielding nPr = n!/(n-r)!.",
                    "Circular tables remove rotational equivalence, leaving (n-1)! distinct seating orders (or (n-1)!/2 when clockwise/anticlockwise symmetry merges necklaces)."
                ],
                "formulas": [
                    "With repetitions of counts p, q: Total words = n! / (p! * q!)",
                    "P(A or B) = P(A) + P(B) - P(A and B)",
                    "P(At least 1) = 1 - P(None);  P(A|B) = P(A and B) / P(B)"
                ],
                "table": {
                    "headers": ["Sample Space", "Count", "Key Distribution Facts"],
                    "rows": [
                        ["2 Fair Dice", "36", "Sum 7 is max freq (6 ways); Sums >= 10 have 6 ways"],
                        ["Standard Deck", "52", "4 suits x 13 ranks; 12 face cards (J, Q, K)"],
                        ["n Identical Coins", "2^n", "P(exactly k heads) = nCk / 2^n"],
                        ["Distribution of n identical to r", "(n + r - 1) C (r - 1)", "Non-negative integer solutions x1+..+xr=n"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "In how many distinct ways can the letters of MISSISSIPPI be arranged?", "solution": "11 letters total: M(1), I(4), S(4), P(2). Ways = 11! / (4! * 4! * 2!) = 34,650.", "answer": "34,650"},
            {"problem": "Arrange 4 boys and 3 girls in a row so no two girls sit together.", "solution": "Place 4 boys in 4! = 24 ways, creating 5 gaps (_B_B_B_B_). Choose & arrange 3 girls in P(5,3) = 60 ways. Total = 24 * 60 = 1,440.", "answer": "1,440"},
            {"problem": "Two dice are rolled. Find probability of getting a sum divisible by 4.", "solution": "Valid sums are 4 {(1,3),(2,2),(3,1)}, 8 {(2,6),(3,5),(4,4),(5,3),(6,2)}, 12 {(6,6)} -> 3 + 5 + 1 = 9 out of 36 = 1/4.", "answer": "1/4"}
        ],
        "common_mistakes": [
            "Using Total - Bundle method for 3+ items 'no two together' (works only for 2 items; 3+ items MUST use Gap Method!).",
            "Overcounting symmetric draws in cards/marbles when drawing simultaneously without replacement."
        ],
        "shortcuts_tips": [
            "Whenever you see 'at least one', compute 1 - P(zero) immediately."
        ],
        "practice_questions": [
            {"question": "Number of diagonals in a regular octagon (8 sides):", "options": ["20", "28", "16", "24"], "answer": "20", "explanation": "nC2 - n = 8*7/2 - 8 = 28 - 8 = 20."},
            {"question": "In how many ways can 6 persons sit around a round table?", "options": ["720", "120", "60", "360"], "answer": "120", "explanation": "(6 - 1)! = 5! = 120."},
            {"question": "A card is drawn from 52 cards. Probability it is either a King or a Heart:", "options": ["4/13", "17/52", "1/4", "16/52"], "answer": "4/13", "explanation": "4 Kings + 13 Hearts - 1 King of Hearts = 16/52 = 4/13."},
            {"question": "Bag has 4 red and 5 blue balls. Probability both drawn (no replacement) are red:", "options": ["1/6", "2/9", "4/9", "1/9"], "answer": "1/6", "explanation": "(4/9) * (3/8) = 12/72 = 1/6."}
        ],
        "revision_summary": [
            "Use Gap Method for 'no two together'; Tie-Bundle Method for 'always together'.",
            "Circular seats = (n-1)!."
        ],
        "references": ["Testora Quiz Combinatorics Guide - https://testoraquiz.com", "NCERT Class 11 Permutations & Probability - https://ncert.nic.in"]
    },
    {
        "slug": "qa_10_data_interpretation_averages_mixtures",
        "title": "Quantitative Aptitude: Data Interpretation, Averages & Alligations",
        "category": "quantitative_aptitude",
        "category_display": "Quantitative Aptitude",
        "subcategory": "DI & Weighted Means",
        "exam_name": "Placements, CAT DILR, SSC & IBPS PO",
        "subject": "Quantitative Aptitude",
        "topic": "DI, Averages & Mixtures",
        "difficulty": "Intermediate",
        "description": "Solve tables, bar/line/pie charts fast using deviation-from-assumed-mean averages, weighted alligation crosses, and replacement milk-water concentration formulas.",
        "prerequisites": "Percentages and ratio skills.",
        "syllabus_weightage": "Major score driver in CAT DILR, Bank PO Mains, and TCS NQT.",
        "diagram_nodes": ["Scan Chart Units", "Estimate Options", "Assumed Mean Deviation", "Alligation Cross", "Verify Percentage Base"],
        "diagram_title": "Data Interpretation & Alligation Speed Workflow",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 10,
        "learning_objectives": [
            "Compute averages of large numbers cleanly using signed deviations around a base.",
            "Apply the Alligation rule (Cheaper vs Dearer cross-difference) in 10 seconds.",
            "Track repeated dilution replacements via Remaining = Initial * (1 - R/Total)^n."
        ],
        "concepts": [
            {
                "heading": "Assumed Mean Deviation & Group Average Shifts",
                "paragraphs": [
                    "Average = Sum / Count. Instead of summing 3-digit chart columns literally, choose a tidy central number M (Assumed Mean), sum signed deviations (x_i - M), and add Sum(dev)/N to M.",
                    "When one member joins or leaves and increases the group average by d, the newcomer's value equals OldAvg + NewCount * d."
                ],
                "formulas": [
                    "Alligation Ratio: (Qty_Cheaper / Qty_Dearer) = (Dearer - Mean) / (Mean - Cheaper)",
                    "Repeated Dilution (n steps drawing R from capacity V): Pure Left = V * (1 - R/V)^n"
                ],
                "table": {
                    "headers": ["Chart Type", "Primary Speed Trick", "Common Trap"],
                    "rows": [
                        ["Pie Chart (360 deg)", "1% = 3.6 deg; compare degrees directly for ratios", "Mixing absolute revenue vs share %"],
                        ["Bar / Line Graph", "Compare visual slopes & option spreads first", "Reading 000s / Crores unit multipliers wrong"],
                        ["Replacement Mixture", "Track the unchanged component or pure ratio directly", "Forgetting total volume resets before step 2"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Average of 10 numbers is 42. If one new number raises the average to 45, find the new number.", "solution": "New number = OldAvg + NewCount * Shift = 42 + 11 * 3 = 75.", "answer": "75"},
            {"problem": "In what ratio must rice at Rs 40/kg be mixed with Rs 60/kg rice to obtain mixture worth Rs 48/kg?", "solution": "Alligation: (60 - 48) : (48 - 40) = 12 : 8 = 3 : 2.", "answer": "3 : 2"},
            {"problem": "A 40L cask of pure milk has 4L removed and replaced with water twice. Find pure milk remaining.", "solution": "40 * (1 - 4/40)^2 = 40 * (0.9)^2 = 40 * 0.81 = 32.4 Liters.", "answer": "32.4 L"}
        ],
        "common_mistakes": [
            "Swapping Cheap and Dear sides on the alligation cross output ratio.",
            "Using arithmetic average on uneven group weights."
        ],
        "shortcuts_tips": [
            "For pie chart ratios between sectors, NEVER convert degrees/percentages to raw values—divide percentages/degrees directly!"
        ],
        "practice_questions": [
            {"question": "Average of first 15 positive multiples of 4 is:", "options": ["30", "32", "34", "28"], "answer": "32", "explanation": "Arithmetic series midpoint = (4 + 60) / 2 = 32."},
            {"question": "Average weight of 8 boys increases by 1.5 kg when a 52 kg boy replaces one. Wait: if a boy weighing 52 kg is replaced and average rises 1.5 kg, new boy weighs:", "options": ["64 kg", "62 kg", "60 kg", "58 kg"], "answer": "64 kg", "explanation": "Total weight increase = 8 * 1.5 = 12 kg -> New = 52 + 12 = 64 kg."},
            {"question": "Mix 20% spirit solution with 50% spirit solution to get 30% spirit. Ratio is:", "options": ["2:1", "1:2", "3:1", "2:3"], "answer": "2:1", "explanation": "(50 - 30) : (30 - 20) = 20 : 10 = 2 : 1."},
            {"question": "In a 360 deg pie chart, a 25% share spans how many degrees?", "options": ["75 deg", "90 deg", "100 deg", "80 deg"], "answer": "90 deg", "explanation": "0.25 * 360 = 90 degrees."}
        ],
        "revision_summary": [
            "Alligation outputs quantity ratio directly from price/concentration distances.",
            "Always trace the pure component fraction (1 - R/V)^n in dilution."
        ],
        "references": ["Testora Quiz Data Interpretation Guide - https://testoraquiz.com"]
    }
]
