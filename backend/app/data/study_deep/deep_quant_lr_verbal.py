"""Deep Textbook Chapters, Theorems, Derivations, Worked Numericals & Formula Matrices
for Quantitative Aptitude (10), Logical Reasoning (8), and Verbal Ability (7)."""

DEEP_QUANT_LR_VA = {
    "qa_01_number_systems_divisibility": {
        "blueprint_table": {
            "headers": ["Exam Tier", "Typical Weightage", "Subtopics Tested Most Frequently"],
            "rows": [
                ["TCS / Infosys / Wipro", "2–3 Qs (High ROI)", "Trailing zeros, unit digit cyclicity, HCF-LCM word problems, basic divisibility"],
                ["SSC CGL / Banking", "3–4 Qs", "Composite divisibility (72, 88, 99), remainder with negative tricks, remainder trees"],
                ["CAT / GATE Aptitude", "2–4 Qs", "Euler's Totient, Chinese Remainder Theorem, Legendre p-adic factorial valuation"],
            ],
        },
        "concepts": [
            {
                "heading": "Euclidean Division Algorithm, HCF Identities & Diophantine Forms",
                "theorems": [
                    {
                        "name": "Bézout's Identity & Euclidean Reduction",
                        "statement": "For any two integers a and b not both zero, HCF(a, b) equals HCF(b, a mod b), and there exist integers x, y such that ax + by = HCF(a, b).",
                        "proof": "Repeated division produces strictly decreasing remainders r_1 > r_2 > ... >= 0. Since integers below |b| cannot decrease indefinitely, the chain terminates at r_{k+1} = 0; backward substitution expresses r_k = HCF(a, b) linearly in a and b.",
                    }
                ],
                "paragraphs": [
                    "The Euclidean Algorithm reduces HCF computation of arbitrarily large numbers into a logarithmic sequence of remainder steps without requiring prime factorization. This becomes essential in competitive exams whenever numbers exceed 10^5 or appear in algebraic forms such as (n² + 5n + 6) and (n + 2).",
                    "Two integers a and b that share HCF(a, b) = g can always be parameterized as a = g·x and b = g·y where HCF(x, y) = 1. Under this co-prime parameterization, a + b = g(x + y) and LCM(a, b) = g·x·y, turning ratio-plus-HCF problems into tiny single-variable equations.",
                    "When finding the largest number leaving specified remainders r_1, r_2, r_3 upon dividing a, b, c, subtract each remainder first and compute HCF(a - r_1, b - r_2, c - r_3). Conversely, when remainders are unequal yet unknown ('leaves the same remainder'), compute HCF(|a - b|, |b - c|, |c - a|), because identical remainders cancel out on subtraction.",
                ],
                "derivation": [
                    "1. Let N leave equal remainder r on dividing a, b, c → a = k₁·d + r, b = k₂·d + r, c = k₃·d + r.",
                    "2. Subtract pairwise: (b - a) = d(k₂ - k₁), (c - b) = d(k₃ - k₂), canceling r completely.",
                    "3. Therefore largest d = HCF(|b - a|, |c - b|, |c - a|).",
                ],
                "table": {
                    "headers": ["Problem Type", "Remainder Condition", "Exact Formula"],
                    "rows": [
                        ["Divisor leaving fixed remainder r", "N mod a = r, N mod b = r", "k·LCM(a, b) + r"],
                        ["Common negative offset (a - r₁) = (b - r₂) = k", "Fixed deficit k below divisor", "m·LCM(a, b) - k"],
                        ["Largest divisor leaving r₁, r₂", "a mod D = r₁, b mod D = r₂", "HCF(a - r₁, b - r₂)"],
                    ],
                },
            },
            {
                "heading": "Chinese Remainder Theorem & Factorial Exponent Valuation (Legendre's Formula)",
                "theorems": [
                    {
                        "name": "Legendre's Formula for Prime Power in n!",
                        "statement": "For any prime p, the exact exponent v_p(n!) of p dividing n! is Sum_{k>=1} floor(n / p^k).",
                        "proof": "Multiples of p contribute 1 factor each (floor(n/p)), multiples of p² contribute 1 extra factor each (floor(n/p²)), and higher powers contribute incrementally until p^k > n.",
                    }
                ],
                "paragraphs": [
                    "Trailing zeros in n! correspond to factors of 10 = 2 × 5. Since multiples of 2 occur far more densely than multiples of 5 inside 1×2×...×n, v_2(n!) always exceeds v_5(n!), making v_5(n!) the sole bottleneck for trailing zeros. For composite divisors like 12^k = (2² × 3)^k, compute min(floor(v_2(n!) / 2), v_3(n!)).",
                    "The Chinese Remainder Theorem (CRT) resolves congruence systems modulo composite bases N = m₁·m₂ where HCF(m₁, m₂) = 1. Instead of computing huge powers modulo 77 directly, reduce modulo 7 and modulo 11 independently, then locate the unique residue in [0, 76] matching both.",
                ],
                "formulas": [
                    "Euler Totient: phi(p^k) = p^k · (1 - 1/p); multiplicative across co-prime factors",
                    "Last two digits of odd base ending in 1: (...A1)^(...B) ends in ((A × B) mod 10)1",
                    "Last two digits of 2^(10k): 2^10 ends in 24; 24^odd -> 24, 24^even -> 76",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Find the largest 4-digit number that when divided by 12, 15, and 18 leaves remainder 7 in each case.", "solution": "LCM(12, 15, 18) = 180. Largest 4-digit number = 9999. Divide 9999 by 180: 180 × 55 = 9900. Adding required remainder 7 gives 9907 (valid 4-digit integer <= 9999).", "answer": "9907"},
            {"level": "Exam Standard", "problem": "Find the highest power of 12 dividing 60!.", "solution": "Factor 12 = 2² × 3¹. Compute v_2(60!) = floor(60/2)+30/2+15/2+7/2+3/2 = 30+15+7+3+1 = 56 → exponent of 2² is floor(56/2) = 28. Compute v_3(60!) = 20+6+2 = 28. Limiting exponent = min(28, 28) = 28.", "answer": "12^28"},
            {"level": "Challenge", "problem": "Find the remainder when 7^103 is divided by 25.", "solution": "phi(25) = 25(1 - 1/5) = 20, and HCF(7, 25) = 1 → 7^20 ≡ 1 (mod 25). Write 103 = 20×5 + 3. Hence 7^103 ≡ 7^3 = 343. Dividing 343 by 25 leaves 343 - 325 = 18.", "answer": "18"},
        ],
        "formula_sheet": [
            ["Sum of factors sigma(N)", "Prod (p_i^(a_i+1) - 1)/(p_i - 1)", "Divisor theory"],
            ["Euler Totient phi(n)", "n · Prod_{p|n} (1 - 1/p)", "Modular exponentiation a^phi(n) ≡ 1 (mod n)"],
            ["Wilson's Theorem", "(p - 1)! ≡ -1 (mod p)", "Prime p remainder shortcuts"],
            ["Sum of first n cubes", "[n(n + 1)/2]²", "Algebraic series & last digit sums"],
        ],
    },
    "qa_02_simplification_surds_approximation": {
        "blueprint_table": {
            "headers": ["Question Family", "Time Target", "Core Trick"],
            "rows": [
                ["BODMAS & Nested Fractions", "15–20 sec", "Solve innermost vinculum/brackets first; keep fractional cancellation symbolic"],
                ["Banking Approximation", "18–25 sec", "Round within ±0.5% only if options separated by >3%; balance upward/downward rounding"],
                ["Surds & Nested Radicals", "25–35 sec", "Convert √(a ± 2√b) using factors (x, y) where x + y = a and x·y = b"],
            ],
        },
        "concepts": [
            {
                "heading": "Rationalization, Nested Surds & Algebraic Factor Shortcuts",
                "theorems": [
                    {
                        "name": "Nested Quadratic Surd Decomposition",
                        "statement": "For positive integers x > y with a = x + y and b = x·y, √(a + 2√b) = √x + √y and √(a - 2√b) = √x - √y.",
                        "proof": "Squaring (√x ± √y)² expands directly to x + y ± 2√(xy) = a ± 2√b; positive root requires √x >= √y.",
                    }
                ],
                "paragraphs": [
                    "Whenever a denominator carries two radicals such as 1 / (√a + √b), multiplying numerator and denominator by its conjugate (√a - √b) transforms the denominator into rational integer (a - b). In telescoping sums like 1/(√1+√2) + 1/(√2+√3) + ... + 1/(√99+√100), every intermediate term cancels in pairs leaving strictly (√100 - √1) = 9.",
                    "Infinite nested radicals follow fixed-point quadratic equations: setting S = √(k + √(k + √(k + ...))) yields S² - S - k = 0 → S = (1 + √(1 + 4k)) / 2. If k factors as m(m + 1) (e.g., 12 = 3 × 4, 20 = 4 × 5), the positive series equals m + 1 immediately while the alternating minus series equals m.",
                ],
                "formulas": [
                    "x + 1/x = k → x² + 1/x² = k² - 2;  x³ + 1/x³ = k³ - 3k",
                    "Componendo & Dividendo: a/b = c/d ⇒ (a + b)/(a - b) = (c + d)/(c - d)",
                ],
            },
            {
                "heading": "Digital Root Verification & Balanced Banking Approximation",
                "paragraphs": [
                    "Digital root computation (repeatedly summing digits, or casting out 9s) preserves addition, subtraction, and multiplication modulo 9. It acts as an instantaneous sanity filter in multi-digit exact multiplication MCQs whenever choice options differ in mod-9 residue.",
                    "In PO/Clerk Prelims approximation problems (`?` ≈ 24.98% of 799.8 + √624.9), track rounding direction explicitly: if two adjacent operands are rounded slightly upward, round a compensating divisor downward slightly or compare whether the exact error delta is smaller than the gap between closest MCQ choices.",
                ],
                "table": {
                    "headers": ["Benchmark Fraction", "Exact Percentage", "Rapid Multiplier"],
                    "rows": [
                        ["1/6, 1/7, 1/8", "16.67%, 14.28%, 12.5%", "Divide directly by 6, 7, 8"],
                        ["1/9, 1/11, 1/12", "11.11%, 9.09%, 8.33%", "Multiply by reciprocal integer"],
                        ["3/8, 5/8, 7/8", "37.5%, 62.5%, 87.5%", "3×12.5%, 5×12.5%, (1 - 1/8)"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Evaluate √(14 + 6√5).", "solution": "Rewrite 6√5 = 2 × 3√5 = 2√45. Seek x + y = 14 and x·y = 45 → (x, y) = (9, 5). Hence √(14 + 6√5) = √9 + √5 = 3 + √5.", "answer": "3 + √5"},
            {"level": "Exam Standard", "problem": "Evaluate S = 1/(√4 + √5) + 1/(√5 + √6) + ... + 1/(√99 + √100).", "solution": "Rationalize k-th term 1/(√k + √(k+1)) = √(k+1) - √k. Summing telescopically cancels √5..√99 leaving √100 - √4 = 10 - 2 = 8.", "answer": "8"},
            {"level": "Challenge", "problem": "If x = 7 + 4√3, compute √x + 1/√x.", "solution": "Recognize x = 7 + 2√12 = (2 + √3)² → √x = 2 + √3. Its reciprocal 1/√x = 1/(2+√3) = 2 - √3. Sum = (2 + √3) + (2 - √3) = 4.", "answer": "4"},
        ],
        "formula_sheet": [
            ["a³ + b³ + c³ - 3abc", "(a+b+c)[(a-b)² + (b-c)² + (c-a)²]/2", "Zero if a+b+c=0 or a=b=c"],
            ["√(a ± 2√b)", "√x ± √y (x+y=a, xy=b, x>=y)", "Nested quadratic surds"],
            ["√(k + √(k + ...∞))", "(1 + √(1 + 4k)) / 2", "Equals m+1 if k = m(m+1)"],
        ],
    },
    "qa_03_percentages_successive": {
        "concepts": [
            {
                "heading": "Multiplicative Factor Calculus & Base-Shift Invariance",
                "theorems": [
                    {
                        "name": "Reciprocal Base-Shift Law",
                        "statement": "If price rises by R% (= p/q), consumption must fall by p/(p+q) × 100% to hold total expenditure constant.",
                        "proof": "Let E = P · C. New P' = P(1 + p/q) = P(q+p)/q. To maintain P'·C' = P·C, we need C'/C = q/(q+p), a fractional drop of 1 - q/(q+p) = p/(p+q).",
                    }
                ],
                "paragraphs": [
                    "Think exclusively in multiplying factors (MF) rather than raw percentages: a +12.5% hike multiplies by 9/8, a -16.67% drop multiplies by 5/6, and sequential changes simply multiply factors together. Because multiplication is commutative, a +20% raise followed by -10% cut yields the exact same result (1.08×) as a -10% cut followed by +20% raise.",
                    "Whenever expenditure = Price × Quantity stays invariant, Price and Quantity move strictly in inverse ratio. Memorizing standard fraction ladders (1/5 ↔ 1/6, 1/4 ↔ 1/5, 1/3 ↔ 1/4) eliminates equation setup completely.",
                ],
                "formulas": [
                    "Net successive % change (a%, b%) = a + b + (a·b)/100",
                    "Equal +x% and -x% changes ALWAYS cause net loss = -(x²/100)%",
                    "Fresh vs Dry Fruit Invariant: Total non-water pulp mass stays constant!",
                ],
                "table": {
                    "headers": ["Rise %", "Factor", "Balancing Drop % to Keep Product Constant"],
                    "rows": [
                        ["+20% (+1/5)", "6/5", "-16.67% (-1/6)"],
                        ["+25% (+1/4)", "5/4", "-20.00% (-1/5)"],
                        ["+33.33% (+1/3)", "4/3", "-25.00% (-1/4)"],
                        ["+50% (+1/2)", "3/2", "-33.33% (-1/3)"],
                    ],
                },
            },
            {
                "heading": "Population Compounding, Election Vote Trees & Venn Percentages",
                "paragraphs": [
                    "Election problems branch cleanly top-down using total enrolled voters = 100u: apply Turnout % → subtract Invalid Votes → split Valid Votes between winner and runner-up. Never subtract Invalid % from Enrolled % before checking which base the problem specifies!",
                    "In 2-set / 3-set pass-fail percentage tables, apply Principle of Inclusion-Exclusion: n(A ∪ B) = n(A) + n(B) - n(A ∩ B). If 70% pass Math, 65% pass English, and 15% fail both, total passing at least one = 85% → passing both = 70 + 65 - 85 = 50%.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "A trader marks a product up 25% and then cuts price 25% on clearance. Find net % change.", "solution": "Apply equal +25% and -25%: -(25²)/100 = -6.25% loss.", "answer": "6.25% decrease"},
            {"level": "Exam Standard", "problem": "Fresh grapes contain 80% water by weight, whereas dry grapes contain 20% water. How many kg of dry grapes come from 40 kg fresh grapes?", "solution": "Pulp fraction invariant: 20% of 40 kg = 8 kg dry pulp. In dry grapes, pulp forms 80% of weight → 0.80 × W_dry = 8 → W_dry = 10 kg.", "answer": "10 kg"},
            {"level": "Challenge", "problem": "Sugar price rises by 20%. A household cuts budget allowance growth to +8% only. Find % reduction in quantity consumed.", "solution": "Original P·Q = 100. New Price = 120, New Budget = 108. New Quantity = 108/120 = 0.90 → 10% drop in consumption.", "answer": "10% reduction"},
        ],
    },
    "qa_04_profit_loss_discount": {
        "concepts": [
            {
                "heading": "CP–SP–MP Three-Anchor Chain & Dishonest Weight Calculus",
                "theorems": [
                    {
                        "name": "CP / MP Fundamental Ratio Identity",
                        "statement": "Whenever discount d% on Marked Price (MP) still earns profit p% on Cost Price (CP), CP / MP = (100 - d) / (100 + p).",
                        "proof": "SP = MP(1 - d/100) = CP(1 + p/100). Dividing both sides yields CP / MP = (100 - d) / (100 + p) immediately.",
                    }
                ],
                "paragraphs": [
                    "Every commercial arithmetic question balances just three prices: Cost Price (CP), Selling Price (SP), and Marked Price (MP). Profit/Loss% ALWAYS anchors on CP unless stated otherwise; Discount% ALWAYS anchors on MP. Linking MP and CP directly via CP/MP = (100 - d)/(100 + p) collapses two-step problems into one single line.",
                    "Dishonest dealer problems work by tracking ACTUAL money paid out (CP) vs ACTUAL goods handed over (SP). If a shopkeeper uses an 800g weight instead of 1000g and claims to sell at CP, they pay for 800g and collect money for 1000g → Profit = (1000 - 800)/800 = 25% (NOT 20%!). When combined with markup/cheating on buying too, multiply the factor ratios!",
                ],
                "table": {
                    "headers": ["Scenario", "Condition", "Net Result"],
                    "rows": [
                        ["Two items, SAME SP, +x% and -x%", "SP₁ = SP₂, one +x% gain, one -x% loss", "ALWAYS Net Loss = (x²/100)%"],
                        ["Two items, SAME CP, +x% and -x%", "CP₁ = CP₂, +x% gain and -x% loss", "Break-Even (0% gain/loss)"],
                        ["Buy m, Get n free", "Customer takes m+n, pays m", "Effective Discount = n / (m + n) × 100%"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "A shopkeeper announces 'Buy 3 Get 2 Free'. Find effective discount percentage.", "solution": "Total items handed over = 3 + 2 = 5. Free items = 2. Discount = (2 / 5) × 100% = 40%.", "answer": "40%"},
            {"level": "Exam Standard", "problem": "After allowing 20% discount, a seller still gains 20%. Find markup percentage above CP.", "solution": "CP/MP = (100 - 20)/(100 + 20) = 80/120 = 2/3. Hence MP is 1/2 higher than CP → 50% markup.", "answer": "50% markup"},
            {"level": "Challenge", "problem": "A dishonest merchant cheats by 20% while buying and weighs 20% less while selling, while selling at CP. Find total profit%.", "solution": "Paying for 100 units fetches 120 units (factor 120/100). Selling 80 units charges for 100 units (factor 100/80). Net factor = (120/100) × (100/80) = 1.50 → 50% profit.", "answer": "50%"},
        ],
    },
    "qa_05_ratio_proportion_partnership": {
        "concepts": [
            {
                "heading": "Ratio Merging, Mean-Proportional Theorems & Time-Weighted Partnerships",
                "theorems": [
                    {
                        "name": "Active Capital Equivalence Theorem",
                        "statement": "In multi-investor partnerships with variable entry/withdrawal dates, Profit Share_i is proportional to Sum_k (Capital_{i,k} × Duration_{i,k}).",
                        "proof": "Each rupee-month earns identical return rate r; integrating capital C_i(t) across active tenure yields effective invested capital-time C_i·T_i.",
                    }
                ],
                "paragraphs": [
                    "When combining chains such as A:B = 2:3, B:C = 4:5, C:D = 6:7, align bridging elements via LCM or horizontal zig-zag multiplication cleanly in one matrix before touching any equation. Remember a ratio a:b remains scale-free only under proportional scaling — adding or subtracting a constant K shifts the ratio non-linearly, which is solvable quickly via the Cross-Multiplication Difference Method.",
                    "In coin-bag and age problems, identify the INVARIANT quantity: across any two people, their age difference (Y - X) stays fixed forever regardless of how many years shift past. Scaling two age ratios so their difference unit matches immediately solves the problem in mental arithmetic.",
                ],
                "formulas": [
                    "Mean Proportional between a, b = √(ab); Third Proportional = b²/a; Fourth Proportional = (bc)/a",
                    "If A:B = x:y and both increase by K → compare ratio gap and scale unit difference cleanly",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Find third proportional to 12 and 30.", "solution": "Third proportional x satisfies 12/30 = 30/x → x = 900/12 = 75.", "answer": "75"},
            {"level": "Exam Standard", "problem": "Five years ago A:B = 3:4. Five years hence A:B = 5:6. Find present ages.", "solution": "Age difference stays 1 unit in both (4-3=1, 6-5=1). Shift over 10 years = 5 - 3 = 2 units → 1 unit = 5 yrs. 5 yrs ago A=15, B=20 → Present ages = 20 and 25.", "answer": "A = 20 yrs, B = 25 yrs"},
            {"level": "Challenge", "problem": "A starts with Rs 40,000. After 4 months B joins with Rs 60,000; 2 months later A withdraws Rs 10,000. Find annual profit ratio.", "solution": "A's unit-months = 40×6 + 30×6 = 420. B's unit-months = 60×8 = 480. Ratio 420:480 = 7:8.", "answer": "7 : 8"},
        ],
    },
    "qa_06_time_work_pipes_cisterns": {
        "concepts": [
            {
                "heading": "LCM Unit-Work Architecture, Alternating Cycles & Man-Day Scaling",
                "theorems": [
                    {
                        "name": "Reciprocal Rate Superposition",
                        "statement": "If agents have individual work durations T_1, T_2, ..., T_k, setting Total Work W = LCM(T_1,...,T_k) produces pure integer rates R_i = W/T_i, and combined rate equals Sum R_i.",
                        "proof": "Work equals Rate × Time. Since fraction per day 1/T_i sums linearly across independent workers, scaling by LCM clears all denominators permanently.",
                    }
                ],
                "paragraphs": [
                    "Avoid fractions (1/12 + 1/15) on exams—set Total Work = LCM(durations) so daily output is clean integers! For negative-work pipe leaks, represent emptying pipes as negative efficiency (-R_leak). Always verify in 'left before completion' problems vs 'left after k days': if B leaves 3 days before completion, pretend B stayed those final 3 days (add 3×R_B to total work) and divide by total combined rate!",
                    "In alternating-hour pump or worker problems, find 1 full cycle work W_cycle first, jump to floor(W / W_cycle) complete cycles carefully, and ALWAYS reserve the final partial step BEFORE peak positive fill reaches W so a leak at the end of the cycle isn't wrongly included once the tank hits 100%!",
                ],
                "formulas": [
                    "Chain Rule: (M₁ · D₁ · H₁) / (W₁) = (M₂ · D₂ · H₂) / (W₂)",
                    "Wage Distribution Ratio = Work Completed Ratio (NOT merely daily rate if durations differ!)",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "A does a job in 12 days, B in 15 days. Working together, how long do they take?", "solution": "Total W = LCM(12, 15) = 60 units. R_A = 5/day, R_B = 4/day. Combined = 9/day → 60/9 = 6⅔ days.", "answer": "6⅔ days (6 days 16 hrs)"},
            {"level": "Exam Standard", "problem": "A fills tank in 6 hrs, B fills in 8 hrs, C empties in 12 hrs. All open alternately 1 hr each (A, B, C...). Time to fill?", "solution": "W = LCM(6,8,12) = 24. Rates: A=+4, B=+3, C=-2. Cycle (3 hrs) net = +5. Watch peak! After 4 cycles (12 hrs): 20 units filled. Next hr A adds +4 → reaches 24 exactly at hour 13!", "answer": "13 hours"},
            {"level": "Challenge", "problem": "4 men or 6 women complete work in 14 days. How long will 2 men and 4 women take?", "solution": "4M = 6W → 1M = 1.5W. Total W = 6W × 14 = 84 woman-days. Team = 2(1.5W) + 4W = 7W → Time = 84 / 7 = 12 days.", "answer": "12 days"},
        ],
    },
    "qa_07_time_speed_distance_trains_boats": {
        "concepts": [
            {
                "heading": "Average Speed, Relative Velocity Frames & Linear/Circular Races",
                "theorems": [
                    {
                        "name": "Cross-Meeting Time Formula",
                        "statement": "If two travelers depart P and Q simultaneously, meet en route, and require t₁ and t₂ more hours respectively to reach Q and P, meeting time t = √(t₁·t₂) and speed ratio S₁/S₂ = √(t₂/t₁).",
                        "proof": "Distance ratio before meeting equals S₁·t = S₂·t₂ and after meeting S₂·t = S₁·t₁. Multiplying eliminates S₁, S₂: t² = t₁·t₂.",
                    }
                ],
                "paragraphs": [
                    "Average speed is Total Distance divided by Total Time—NEVER the arithmetic mean of speeds unless travel TIMES are equal! When two equal distances are traversed at v₁ and v₂, Average Speed equals Harmonic Mean 2·v₁·v₂ / (v₁ + v₂).",
                    "In Circular Track races of perimeter L: two runners moving in the SAME direction meet every L / |v₁ - v₂| seconds, giving |r₁ - r₂| distinct meeting points when speeds reduce to co-prime ratio r₁ : r₂. Running in OPPOSITE directions yields meeting period L / (v₁ + v₂) and (r₁ + r₂) distinct points!",
                ],
                "formulas": [
                    "1 km/h = 5/18 m/s;  1 m/s = 18/5 km/h",
                    "Downstream D = u + v, Upstream U = u - v → Still Water u = (D + U)/2, Stream v = (D - U)/2",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "A 180m train passes a signal post in 9 sec and a platform in 24 sec. Find platform length.", "solution": "Speed = 180 / 9 = 20 m/s. Total distance on platform = 20 × 24 = 480m → Platform = 480 - 180 = 300m.", "answer": "300 m"},
            {"level": "Exam Standard", "problem": "A boy walks at 4/5 of usual speed and arrives 12 min late. Find usual time.", "solution": "Speed ratio 5:4 → Time ratio 4:5. Gap 1 unit = 12 min → Usual time = 4 × 12 = 48 min.", "answer": "48 minutes"},
            {"level": "Challenge", "problem": "Two trains start from A and B simultaneously; after crossing, they take 4 hrs and 9 hrs to reach B and A. If first runs at 60 km/h, find speed of second.", "solution": "S₁/S₂ = √(t₂/t₁) = √(9/4) = 3/2 → 60/S₂ = 3/2 → S₂ = 40 km/h.", "answer": "40 km/h"},
        ],
    },
    "qa_08_simple_compound_interest": {
        "concepts": [
            {
                "heading": "Exponential Growth, SI–CI Differences & Present Value Installments",
                "theorems": [
                    {
                        "name": "3-Year CI minus SI Identity",
                        "statement": "For Principal P and annual rate r = R/100, (CI - SI)_2yr = P·r² and (CI - SI)_3yr = P·r²·(3 + r).",
                        "proof": "Expanding (1 + r)³ - 1 - 3r produces 3r² + r³ = r²(3 + r).",
                    }
                ],
                "paragraphs": [
                    "Compound interest creates exponential doubling cycles: any amount P multiplying by factor k every T years reaches k^m · P after m·T years. This geometric scaling solves doubling/tripling problems mentally without touching logarithms.",
                    "Under semi-annual or quarterly compounding, divide nominal annual rate R by k periods per year and multiply duration years n by k periods. Installment problems equate Principal to sum of discounted Present Values: P = X/(1+r) + X/(1+r)² + ... (NOT X·n/(1+nr)!).",
                ],
                "formulas": [
                    "Tree Method for 3 Years CI: Year1=[a], Year2=[a, b], Year3=[a, 2b, c] where a=Pr, b=ar, c=br",
                    "Equal CI Installments over 2 years at r = p/q: P/X = q/(q+p) + q²/(q+p)²",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "A sum at CI doubles in 5 years. In how many years does it become 16 times?", "solution": "16 = 2^4 → requires 4 cycles of 5 years = 20 years.", "answer": "20 years"},
            {"level": "Exam Standard", "problem": "Difference between CI and SI on a sum for 2 years at 10% p.a. is Rs 150. Find Principal.", "solution": "P·(10/100)² = 150 → 0.01·P = 150 → P = Rs 15,000.", "answer": "Rs 15,000"},
            {"level": "Challenge", "problem": "Difference between CI and SI for 3 years at 10% is Rs 620. Find Principal.", "solution": "P · (0.1)² · (3 + 0.1) = 0.031·P = 620 → P = Rs 20,000.", "answer": "Rs 20,000"},
        ],
    },
    "qa_09_permutations_combinations_probability": {
        "concepts": [
            {
                "heading": "Fundamental Counting Principle, Distribution (Stars & Bars) & Bayes Theorem",
                "theorems": [
                    {
                        "name": "Beggar's / Stars & Bars Theorem",
                        "statement": "The number of non-negative integer solutions to x₁ + x₂ + ... + x_r = n is C(n + r - 1, r - 1); positive integer solutions count C(n - 1, r - 1).",
                        "proof": "Arrange n identical stars and r - 1 dividers along (n + r - 1) slots; choosing divider slots partitions n uniquely into r buckets.",
                    }
                ],
                "paragraphs": [
                    "Distinguish Selection (Combinations C(n,r) — order irrelevant) from Arrangement (Permutations P(n,r) = C(n,r)·r! — order significant). In gap/non-adjacent placement problems ('no two girls sit together'), arrange the unrestricted group first and insert the restricted items into the (m + 1) gaps.",
                    "Circular permutations anchor 1 element as reference frame reducing n! to (n - 1)!; reversible necklaces halve further to (n - 1)!/2. Conditional probability P(A|B) = P(A∩B)/P(B) shrinks the sample space strictly to event B, forming the foundation for Bayes Theorem updates.",
                ],
                "formulas": [
                    "Derangements D_n = n! (1 - 1/1! + 1/2! - ... + (-1)^n/n!) → D_3 = 2, D_4 = 9, D_5 = 44",
                    "Bayes Theorem: P(H_i|E) = [P(E|H_i)·P(H_i)] / Sum_k [P(E|H_k)·P(H_k)]",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "How many distinct permutations exist of the word 'ASSASSINATION'?", "solution": "Total 13 letters: A×3, S×4, I×2, N×2, T×1, O×1 → 13! / (3!·4!·2!·2!) = 10,810,800.", "answer": "10,810,800"},
            {"level": "Exam Standard", "problem": "In how many ways can 10 identical coins be distributed among 4 beggars so each gets at least 1?", "solution": "Positive solutions to x₁+x₂+x₃+x₄=10 = C(10-1, 4-1) = C(9, 3) = (9×8×7)/6 = 84.", "answer": "84"},
            {"level": "Challenge", "problem": "4 letters and 4 addressed envelopes exist. Find ways NO letter lands in its correct envelope.", "solution": "Derangement D_4 = 9 ways (and probability = 9/24 = 3/8).", "answer": "9 ways"},
        ],
    },
    "qa_10_data_interpretation_averages_mixtures": {
        "concepts": [
            {
                "heading": "Weighted Means, Assumed Mean Deviations & Repeated Replacement Law",
                "theorems": [
                    {
                        "name": "Successive Dilution / Replacement Theorem",
                        "statement": "Starting with V liters of pure liquid A, repeatedly withdrawing x liters and refilling with liquid B k times leaves Pure A = V · (1 - x/V)^k.",
                        "proof": "Each operation preserves identical mixture proportions, scaling pure concentration by factor (V - x)/V per step.",
                    }
                ],
                "paragraphs": [
                    "Averages simplify instantaneously via Signed Deviations from a guessed base M: Average = M + (Sum of deviations) / N. When a new member joins a group of n raising average by +d, the newcomer brings the old average PLUS (n + 1)·d!",
                    "Alligation balances weighted averages visually on a cross diagram: placing cheaper C₁, dearer C₂, and mean M yields mixing ratio Q₁/Q₂ = (C₂ - M) : (M - C₁). Notice the ratio always outputs proportions of the DENOMINATOR quantities (weights/costs per kg, time if mixing speeds!).",
                ],
                "formulas": [
                    "Weighted Mean = Sum(w_i · x_i) / Sum(w_i)",
                    "Alligation Ratio Q₁ : Q₂ = (C₂ - M) : (M - C₁)",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Average weight of 24 students is 50 kg. Adding teacher raises average by 1 kg. Find teacher weight.", "solution": "Old avg 50 + total increment (25 × 1) = 75 kg.", "answer": "75 kg"},
            {"level": "Exam Standard", "problem": "Vessel holds 40L pure milk. 4L taken out and replaced with water thrice. Find remaining milk.", "solution": "Milk = 40 × (1 - 4/40)³ = 40 × (0.9)³ = 40 × 0.729 = 29.16 liters.", "answer": "29.16 liters"},
            {"level": "Challenge", "problem": "In what ratio must Rs 60/kg tea mix with Rs 90/kg tea so selling at Rs 84/kg gives 20% profit?", "solution": "First convert SP to CP! CP_mix = 84 / 1.20 = Rs 70/kg. Alligation between 60 and 90 around 70 gives ratio (90-70):(70-60) = 20:10 = 2:1.", "answer": "2 : 1"},
        ],
    },
    "lr_01_number_alphabet_series": {
        "concepts": [
            {
                "heading": "Finite Differences Calculus, Exponential Hybrid Patterns & EJOTY Mapping",
                "paragraphs": [
                    "Every numeric sequence splits diagnostically via consecutive ratios vs differences: if adjacent terms grow 2×–5× per step, test geometric/factorial combinations (T_n = k·T_{n-1} ± offset, or ×1+1, ×2+2, ×3+3). If adjacent differences grow slowly (polynomially), take First Differences Delta¹ and Second Differences Delta² — constant second differences uniquely characterize a quadratic formula a·n² + b·n + c!",
                    "Alternating series mask two independent sequences on odd positions (1, 3, 5...) and even positions (2, 4, 6...). Suspect alternation immediately whenever sequence direction oscillates up-down-up-down.",
                ],
                "table": {
                    "headers": ["Series Pattern Signature", "Diagnostic Test", "Example"],
                    "rows": [
                        ["Sudden rapid surge", "Inspect T_{n} / T_{n-1}", "3, 7, 23, 95, 479 (×2+1, ×3+2, ×4+3, ×5+4)"],
                        ["Oscillating values", "Split odd vs even indices", "10, 15, 13, 18, 16, 21 (+3 / +3 parallel)"],
                        ["Slow smooth rise", "Compute 2nd/3rd finite differences", "n³ ± n or Prime² ± 1 (3, 8, 24, 48, 120)"],
                    ],
                },
            },
            {
                "heading": "Alphabetical EJOTY Positions, Opposite Pairs & Cyclic Shifts",
                "paragraphs": [
                    "Convert letters instantly to indices 1..26 using anchor positions E(5), J(10), O(15), T(20), Y(25). Opposite letter pairs always sum strictly to 27 (A↔Z: 1+26, B↔Y: 2+25, ..., M↔N: 13+14).",
                    "Wrong-number series require checking ONE gap longer than suspected errors: a single corrupted term breaks BOTH its preceding and succeeding difference!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Find missing term: 4, 18, 48, 100, ?, 294.", "solution": "Notice n³ - n² pattern: 2³-2²=4, 3³-3²=18, 4³-4²=48, 5³-5²=100, 6³-6² = 216 - 36 = 180, 7³-7² = 294.", "answer": "180"},
            {"level": "Exam Standard", "problem": "Spot wrong number: 12, 13, 28, 87, 350, 1765.", "solution": "12×1+1=13, 13×2+2=28, 28×3+3=87, next MUST be 87×4+4 = 352 (not 350!), then 352×5+5 = 1765!", "answer": "350 (should be 352)"},
        ],
    },
    "lr_02_coding_decoding_ciphers": {
        "concepts": [
            {
                "heading": "Positional Shift Ciphers, Reverse-Opposite Transforms & Fictitious Language Decoding",
                "paragraphs": [
                    "Decode letter ciphers systematically in 3 passes: (1) Equal-length shift per character (+k or alternating +1,-2,+3,-4), (2) Half-word reversal / criss-cross block pairing (first half reversed, second half +1), and (3) Vowel vs Consonant differential rule (e.g., vowels mapped to index 1..5 or +2, consonants opposite-paired to 27 - x).",
                    "In Chinese / Fictitious Statement coding ('sky is blue' = 'pa ki la', 'blue sea water' = 'ki mo tu'), NEVER guess positionally (`first word = first code` is FALSE in ~90% of questions!). Eliminate solely via multi-sentence intersection sets.",
                ],
                "table": {
                    "headers": ["Cipher Family", "Recognition Cue", "Solving Step"],
                    "rows": [
                        ["Opposite-Sum Pair", "No uniform +k shift fits", "Check if code_i + plain_i == 27"],
                        ["Consonant/Vowel Split", "Two subsets behave differently", "Verify A,E,I,O,U ordinal values (1..5)"],
                        ["Matrix Row-Col Code", "2-digit codes per letter in 5×5 grids", "Confirm convention: ROW-first or COL-first"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "If SYSTEM = SYSMET and NEARER = AENRER, decode FRACTION.", "solution": "Even-length words split into halves and reverse each half! FRAC → CARF; TION → NOIT → CARFNOIT.", "answer": "CARFNOIT"},
            {"level": "Exam Standard", "problem": "In a code, MACHINE = 19-7-9-14-15-20-11. Find DANGER.", "solution": "Ordinal positions of MACHINE = 13,1,3,8,9,14,5. Add +6 to every letter: M(13)+6=19, A(1)+6=7 ... For DANGER (4,1,14,7,5,18) +6 = 10-7-20-13-11-24.", "answer": "10-7-20-13-11-24"},
        ],
    },
    "lr_03_blood_relations_family_trees": {
        "concepts": [
            {
                "heading": "Generational Pedigree Notation, Pronoun Anchors & Coded Kinship Parsing",
                "paragraphs": [
                    "Draw every blood relation problem using strict visual glyphs: `[+]` / Box for Male, `[-]` / Circle for Female, `===` horizontal double bond for Married Couple, single horizontal `--` for Siblings, vertical `|` downward for Child. Never assume gender from a person's name ('Krishna', 'Suman', 'Alex' could be either gender unless explicitly linked via spouse/parent/sibling roles!).",
                    "Coded relation expressions (`P + Q * R - S`) evaluate cleanly Left-to-Right OR Right-to-Left depending on the arrow direction (`A @ B means B is mother of A` reverses reading direction!). Always verify whether the prompt defines A→B or B→A before substituting!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Pointing to a photograph, Rohan says, 'He is the son of the only daughter of my father's mother.' How is the boy related to Rohan?", "solution": "Rohan's father's mother = Rohan's paternal grandmother. Her only daughter = Rohan's paternal aunt (Bua). Her son = Rohan's cousin.", "answer": "Cousin"},
        ],
    },
    "lr_04_direction_sense_spatial": {
        "concepts": [
            {
                "heading": "Cartesian Vector Displacements, Right-Triangle Shortcuts & Solar Shadow Geometry",
                "paragraphs": [
                    "Model multi-turn walks using orthogonal coordinates (East = +x, West = -x, North = +y, South = -y) and Pythagorean triples (3-4-5, 5-12-13, 8-15-17, 7-24-25). To track final facing after numerous Left (-90 deg) and Right (+90 deg) turns, sum net angle turns rather than redrawing every bend.",
                    "Sunrise casts all shadows strictly WEST; Sunset casts all shadows strictly EAST. If two persons converse face-to-face at sunrise and person A's shadow falls directly to A's RIGHT, West = Right of A → A faces SOUTH (and B faces NORTH).",
                ],
                "formulas": [
                    "Shortest straight displacement = √((Delta x)² + (Delta y)²)",
                    "Clockwise rotation R = +90 deg; Counterclockwise L = -90 deg",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Ravi walks 12m North, turns right 9m, turns left 8m, then turns left 24m. Find straight distance from start.", "solution": "Net y = +12 + 8 = +20m (North). Net x = +9 - 24 = -15m (West). Straight distance = √(15² + 20²) = √(225+400) = 25m.", "answer": "25 m North-West"},
        ],
    },
    "lr_05_seating_arrangements_linear_circular": {
        "concepts": [
            {
                "heading": "Facing Orientation Matrices, Fixed Anchors & Parallel Cases Elimination",
                "paragraphs": [
                    "In Circular seating: Facing CENTER puts Left clockwise and Right counterclockwise; Facing OUTWARD reverses Left/Right symmetrically! Always seat the person with the HIGHEST number of connecting clues (or explicit absolute orientation) at the 6 o'clock anchor, then fork at most two clean parallel diagrams (`Case 1`, `Case 2`) rather than guessing prematurely.",
                    "Notice the classic connector trap: in 'A sits second to left of B, WHO sits third to right of C', 'WHO/WHICH' attaches strictly to immediate predecessor B, whereas 'AND/WHILE/BUT' attaches back to the clause subject A!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "8 friends sit facing center around a circle. P is opposite T. Q sits 2nd right of P. R sits adjacent to T and opposite S. If Q is adjacent to U, find all facing directions.", "solution": "Fix T at 6 o'clock, P at 12 o'clock. 2nd right of P (center-facing = CCW from top) lands Q at 9 o'clock? Careful: looking downward from 12 o'clock facing center, right hand points to 9 o'clock (west/left side of paper)! Anchor carefully to avoid mirror errors.", "answer": "Center-facing right = CCW; verify hand orientation on paper"},
        ],
    },
    "lr_06_syllogisms_venn_logic": {
        "concepts": [
            {
                "heading": "Standard Syllogism Euler-Venn Logic, Complementary 'Either-Or' & 'Only a Few' Rules",
                "theorems": [
                    {
                        "name": "Either-Or Complementary Pair Conditions",
                        "statement": "Two conclusions form an 'Either I or II follows' pair iff: (1) BOTH are individually uncertain (neither definitely true nor definitely false), (2) BOTH share identical subject-predicate terms (with All+No exception handled for order), and (3) They form a complementary pair: {Some + No}, {Some + Some Not}, or {All + Some Not}.",
                        "proof": "In minimal overlapping Venn models, either A∩B = ∅ ('No A is B') holds or A∩B ≠ ∅ ('Some A is B') must hold—never both false simultaneously.",
                    }
                ],
                "paragraphs": [
                    "Distinguish 'DEFINITE' truth (must hold in EVERY valid Venn diagram obeying the premises) from 'POSSIBILITY' truth (holds in AT LEAST ONE non-contradicting Venn diagram). A definite conclusion fails immediately if any single valid counter-example diagram violates it!",
                    "Modern banking/placement syllogisms heavily test `'Only A are B'` (meaning `All B are A` with B restricted exclusively inside A!) and `'Only a few A are B'` (requiring BOTH `Some A are B` AND `Some A are NOT B` to hold simultaneously!).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Statements: All pens are books. Some books are blue. Evaluate: I. Some pens are blue. II. No pen is blue.", "solution": "Pen circle lies inside Book circle; Blue overlaps Book possibly avoiding Pen. Individually both I and II fail definitely; together {Some + No} share {Pen, Blue} → Either I or II follows!", "answer": "Either I or II follows"},
        ],
    },
    "lr_07_analytical_puzzles_order_ranking": {
        "concepts": [
            {
                "heading": "Linear Rank Formulas, Leap-Year Odd Days & Clock Angle Kinematics",
                "paragraphs": [
                    "Order-Ranking centers around T = Left + Right - 1. When two candidates A and B swap seats and A's new left rank becomes L_new, total persons = L_new + R_old - 1, while candidates strictly between them = |L_new - L_old| - 1.",
                    "In Clock Kinematics, minute hand advances 6 deg/min while hour hand advances 0.5 deg/min → relative angular speed = 5.5 deg/min = 11/2 deg/min. Angle between hands at H:M equals |30·H - 5.5·M| (take `360 - theta` if reflex angle exceeds 180 deg). In Calendar Odd-Days: 100 yrs = 5 odd days, 200 = 3, 300 = 1, 400 = 0.",
                ],
                "formulas": [
                    "Clock Angle = |30H - 11M/2|; 0 deg & 180 deg occur 11 times in 12 hrs (22/day); 90 deg occurs 22 times in 12 hrs (44/day)",
                    "Identical Calendar Year repeats after +6 or +11 (+28 for Leap years)",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Find the acute angle between clock hands at 3:40.", "solution": "theta = |30(3) - 5.5(40)| = |90 - 220| = 130 deg.", "answer": "130°"},
        ],
    },
    "lr_08_statement_conclusion_data_sufficiency": {
        "concepts": [
            {
                "heading": "Data Sufficiency Non-Leakage Protocol & Assumption Validation Criteria",
                "paragraphs": [
                    "In Data Sufficiency (DS), NEVER combine Statement I and II before testing Statement I completely alone and Statement II completely alone! In 'Yes/No' DS questions, a statement giving a definite 'NO' (e.g., proving x != 5 unambiguously) IS STILL 100% SUFFICIENT! Conversely, a value DS prompt (`Find x`) finding two roots x ∈ {2, -2} is INSUFFICIENT unless sign is constrained.",
                    "Critical Reasoning assumptions represent unstated premises REQUIRED for the author's conclusion to survive. Apply the Negation Test: negate the candidate choice—if negating it collapses the author's argument completely, that statement is a valid Implicit Assumption.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Find integer x: I. x² = 25. II. x > 0.", "solution": "I alone yields x ∈ {5, -5} (not unique). II alone infinitely many values. Together x = +5 uniquely → Both together required.", "answer": "Both I and II together are necessary"},
        ],
    },
    "va_01_grammar_subject_verb_tenses": {
        "concepts": [
            {
                "heading": "Subject-Verb Agreement Traps, Collective/Indefinite Nouns & Tense Sequencing",
                "paragraphs": [
                    "Isolate the grammatical Head Subject by stripping parenthetical prepositional phrases ('along with', 'together with', 'as well as', 'in addition to')—the verb agrees strictly with the FIRST subject! Conversely, with correlative pairs ('neither...nor', 'either...or', 'not only...but also'), apply Proximity Rule: verb agrees with the CLOSER noun.",
                    "Subjunctive mood expresses counterfactual hypotheses or formal mandates (`If I were...`, `The committee recommended that he submit [NOT submits] the report`). Present Perfect (`has worked since 2022`) must NEVER take past-finished time stamps like `yesterday`, `in 2021`, or `last week` (which require Simple Past!).",
                ],
                "table": {
                    "headers": ["Connector / Determiner", "Verb Rule", "Correct Usage Example"],
                    "rows": [
                        ["Each / Everyone / Either of", "Strictly Singular", "Each of the three reports IS verified."],
                        ["A number of vs The number of", "'A number' → Plural; 'The number' → Singular", "The number of applicants HAS doubled."],
                        ["No sooner ... than / Hardly ... when", "Inverted Past Perfect auxiliary", "No sooner HAD he arrived THAN it rained."],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Spot error: 'The CEO, accompanied by his three directors, are attending the summit tomorrow.'", "solution": "'accompanied by...' is parenthetical. Head subject = 'The CEO' (singular) → change 'are' to 'is'.", "answer": "Change 'are' to 'is'"},
        ],
    },
    "va_02_vocabulary_roots_synonyms_antonyms": {
        "concepts": [
            {
                "heading": "Greek-Latin Etymology Matrix & Contextual Polarity Elimination",
                "paragraphs": [
                    "Decoding unfamiliar GRE/CAT/placement vocabulary relies on morphological deconstruction: Prefix (orientation/negation) + Root (core meaning) + Suffix (part of speech). Recognizing 40 high-frequency Greek/Latin roots unlocks over 1,500 academic words without brute rote memorization.",
                    "In Fill-in-the-Blanks and Synonym pairs, verify BOTH tone polarity (+/-) AND exact part-of-speech match before reading definitions: a verb target can only match a verb option.",
                ],
                "table": {
                    "headers": ["Root", "Core Meaning", "High-Frequency Words"],
                    "rows": [
                        ["Bene / Mal", "Good / Bad", "Benevolent, Benign / Malevolent, Malign"],
                        ["Loq / Loc", "Speak", "Eloquent, Loquacious, Circumlocution"],
                        ["Greg / Luc / Spec", "Flock / Light / Look", "Gregarious, Lucid, Circumspect, Perspicacious"],
                        ["Eu / Dys", "Good / Bad-Difficult", "Euphemism, Eulogy / Dysfunctional"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Choose closest meaning to 'EQUIVOCAL':", "solution": "'Equi' (equal) + 'voc' (voice) → literally speaking with equal weight to both sides = Ambiguous / unclear.", "answer": "Ambiguous"},
        ],
    },
    "va_03_reading_comprehension_inference": {
        "concepts": [
            {
                "heading": "Paragraph Role Mapping, Author Tone Detection & Inference Boundaries",
                "paragraphs": [
                    "Active RC reading compresses each paragraph into an 8-word structural summary tracking ONLY two questions: (1) WHAT claim is asserted? (2) WHY does the author include it relative to the thesis (evidence, counter-argument, concession, or synthesis)? Skip tedious peripheral numeric lists on initial skim and map paragraph anchors cleanly.",
                    "Distinguish valid INFERENCE (must logically hold given ONLY passage facts without outside assumptions) from EXTREME traps (`always`, `never`, `solely`, `all`) and OUT-OF-SCOPE distortions.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Why do wrong RC choices often fail via 'True in real world, False in passage'?", "solution": "RC evaluates textual fidelity strictly: an outside scientific truth never explicitly implied by the passage text must be rejected.", "answer": "Never inject outside assumptions into Inference items"},
        ],
    },
    "va_04_sentence_correction_error_spotting": {
        "concepts": [
            {
                "heading": "Dangling Modifiers, Faulty Parallelism & Pronoun Reference Clarity",
                "paragraphs": [
                    "Opening participial phrases (`Walking down the street, ...`, `Driven by declining margins, ...`) MUST immediately precede the grammatical DOER performing that action! `Walking down the street, the building caught my eye` wrongly asserts the building walked!",
                    "Parallelism requires symmetrical grammatical structures around coordinating conjunctions (`and`, `or`) and comparisons (`more X than Y`, `not only A but also B`): nouns compare with nouns, gerunds with gerunds (`running and swimming`, not `to run and swimming`), and populations with populations (`Delhi's population is larger than THAT OF Pune`, never `than Pune`).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Correct: 'The climate of Bengaluru is milder than Mumbai.'", "solution": "Faulty comparison compares 'climate' directly with 'city (Mumbai)'. Correct form compares like-with-like using 'that of'.", "answer": "...milder than that of Mumbai."},
        ],
    },
    "va_05_para_jumbles_coherence": {
        "concepts": [
            {
                "heading": "Mandatory-Pair Chaining, Pronoun Anchors & Acronym Expansion Sequencing",
                "paragraphs": [
                    "Solve TITA and MCQ Para Jumbles systematically using Mandatory Pairs rather than guessing full 4-5 sentence permutations: (1) Indefinite article ('a startup') ALWAYS precedes Definite repetition ('the startup'); (2) Full noun/acronym definition ('World Health Organization (WHO)') ALWAYS precedes standalone abbreviation ('WHO'); (3) Chronological dates and Cause→Effect connectives (`therefore`, `consequently`) lock sequence order deterministically.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Order: (A) This shift caused friction. (B) In 2020 remote hiring surged. (C) However, hybrid mandates stabilized retention by 2024.", "solution": "Chronology 2020 → 'This shift' → 'However' 2024 mandates sequence B-A-C.", "answer": "B - A - C"},
        ],
    },
    "va_06_business_communication_email_writing": {
        "concepts": [
            {
                "heading": "BLUF Executive Structure, Subject-Line Standards & Actionable Follow-Ups",
                "paragraphs": [
                    "Modern engineering & consulting correspondence obeys Bottom Line Up Front (BLUF): state the exact Decision / Ask / Blocker in the very first two sentences before supplying background context. Actionable subject lines specify `[Category] Concise Topic — Owner / Deadline` rather than vague headers like `Urgent query`.",
                    "Close every client or cross-team email with clear numbered next steps identifying Owner + Concrete Deliverable Date (`Action Item 1 — Rohit — By Thu 5 PM IST`). Avoid passive blame language (`You failed to...`) in favor of objective issue resolution (`To unblock deployment by Friday, could your team confirm...?`).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Rewrite vague subject: 'Need help with project'", "solution": "Specify module, urgency, and action requested unambiguously.", "answer": "[Action Required] Auth API Staging Timeout — Need Config Review by Wed 4 PM"},
        ],
    },
    "va_07_spoken_english_fluency_presentations": {
        "concepts": [
            {
                "heading": "Signposting, Chunked Delivery, Breath Control & Q&A Bridging",
                "paragraphs": [
                    "Clear spoken fluency correlates far higher with structured pacing (130–150 words/minute with intentional 0.5-second pauses after key numbers) than with rushed speed. Replace hesitation fillers (`um`, `like`, `basically`) cleanly with silent breaths while transitioning across verbal signposts (`First...`, `Turning next to trade-offs...`, `To summarize...`).",
                    "Handle tough interview/stakeholder Q&A using PREP (Point → Reason → Evidence/Example → Point summary) so answers never ramble past 90 seconds.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Structure a 60-second slide pitch on test latency reduction.", "solution": "Point: Cut p95 API latency 42%. Reason: Eliminated N+1 DB queries via batch loading. Example: Catalog endpoint dropped 480ms -> 275ms across 116 items. Takeaway: Safe to scale 5x traffic.", "answer": "PREP keeps pitch crisp, data-backed, and under 60 seconds"},
        ],
    },
}
