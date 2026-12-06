"""Company-Wise Placement Preparation Notes (12 Complete Modules)."""

_EDITORIAL = (
    "Preparation Notice: Official hiring portals and general role structure are referenced from public "
    "company career portals (verified 2026-12-05). Assessment formats evolve per hiring drive; sample "
    "practice questions below are original illustrative exercises for student readiness—never claimed as actual leaked papers."
)


def _company_note(
    slug: str,
    order: int,
    company: str,
    title: str,
    career_url: str,
    roles: str,
    rounds_rows: list,
    aptitude_focus: str,
    tech_focus: str,
    coding_focus: str,
    hr_focus: str,
    code_ex: dict,
    solved: list,
    questions: list,
    difficulty: str = "Intermediate",
    is_paid: bool = False,
    credit_cost: int = 0,
):
    return {
        "slug": slug,
        "title": title,
        "category": "company_notes",
        "category_display": "Company-wise Placement Preparation",
        "subcategory": f"{company} Placement Track",
        "exam_name": f"{company} Campus & Off-Campus Hiring",
        "company_name": company,
        "subject": "Placement Preparation",
        "topic": f"{company} Recruitment & Technical Guide",
        "difficulty": difficulty,
        "description": f"Complete preparation blueprint for {company} covering verified career portal info, typical multi-stage screening structure, aptitude/coding focus areas, HR strategy, and practice problems.",
        "prerequisites": "Core quantitative aptitude, 1 programming language (C++/Java/Python), and CS fundamentals.",
        "syllabus_weightage": f"Designed for {roles} candidates targeting {company} drives.",
        "diagram_nodes": ["Profile & Registration", "Online Aptitude", "Coding / Technical", "Technical Interview", "HR & Final Offer"],
        "diagram_title": f"{company} Typical Campus Hiring Pipeline",
        "editorial_note": _EDITORIAL,
        "is_paid": is_paid,
        "credit_cost": credit_cost,
        "badge_text": "PREMIUM" if is_paid else "POPULAR",
        "badge_color": "purple" if is_paid else "blue",
        "display_order": order,
        "learning_objectives": [
            f"Navigate {company} official hiring channels ({career_url}) and eligibility hygiene cleanly.",
            "Structure time allocation across Foundation Aptitude, Verbal/Communication, and Hands-On Coding rounds.",
            "Prepare role-aligned CS projects, SQL/OOP explanations, and behavioral STAR answers.",
            "Practice illustrative multi-topic placement MCQs and coding templates with step-by-step keys."
        ],
        "concepts": [
            {
                "heading": f"1. Official Career Channels & Typical Assessment Structure ({company})",
                "paragraphs": [
                    f"Always monitor announcements and submit applications directly through {company}'s official portal ({career_url}) or authorized campus placement cells. Eligibility percentages, active-backlog limits, and degree branches vary per drive cycle—verify current drive brochures before registering.",
                    f"Target roles commonly include {roles}. Screening typically filters sequentially through cognitive/aptitude testing, technical/coding problem solving, and structured competency interviews."
                ],
                "table": {
                    "headers": ["Stage", "Focus Areas", "Preparation Strategy"],
                    "rows": rounds_rows,
                },
            },
            {
                "heading": "2. Quantitative, Logical & Verbal Section Strategy",
                "paragraphs": [
                    aptitude_focus,
                    "Maintain strict pacing per question without stalling >75 seconds on an early trap question. Where non-negative navigation applies, prioritize guaranteed 30-second arithmetic/series wins before tackling multi-constraint puzzles."
                ],
                "points": [
                    "Drill Percentages, Profit/Loss, Time-Work, Permutation-Probability, and Data Interpretation.",
                    "Master Blood Relations, Seating Arrangements, Syllogisms, Coding-Decoding, and Grammar Error Spotting."
                ],
            },
            {
                "heading": "3. Technical MCQs, Core CS & Hands-On Coding Focus",
                "paragraphs": [
                    tech_focus,
                    coding_focus
                ],
                "points": [
                    "Revise C/C++/Java/Python output tracing (pointers, loops, recursion, strings).",
                    "Keep crisp SQL (GROUP BY, JOIN, DENSE_RANK) and Normalization (1NF-BCNF) explanations ready.",
                    "Handle empty inputs, single elements, duplicates, and large constraints cleanly in coding submissions."
                ],
            },
            {
                "heading": "4. Technical & HR Interview Playbook",
                "paragraphs": [
                    hr_focus,
                    "Walk interviewers through your capstone project cleanly: Problem Statement -> Architecture/DB Schema -> APIs -> Challenges Resolved -> Measurable Outcomes."
                ],
                "points": [
                    "Use STAR (Situation, Task, Action, Result) for leadership, conflict, and deadline questions.",
                    "Research recent strategic initiatives from the company's public newsroom before HR rounds."
                ],
            },
        ],
        "code_examples": [code_ex],
        "solved_examples": solved,
        "common_mistakes": [
            f"Relying on unofficial rumor blogs instead of verifying current drive rules at {career_url}.",
            "Ignoring time complexity edge cases or failing to flush custom corner cases in coding tests.",
            "Listing buzzword technologies on a resume without being able to explain one project component on whiteboard."
        ],
        "shortcuts_tips": [
            "Complete dry runs using small hand-traced arrays (N=1, N=2, duplicates) before hitting Submit.",
            "Narrate brute-force -> optimized hash/two-pointer transition clearly during live technical interviews."
        ],
        "practice_questions": questions,
        "revision_summary": [
            f"Official recruitment link: {career_url}.",
            "Balance speed across Aptitude, clean CS basics (OOP/DBMS/OS), and bug-free I/O coding."
        ],
        "references": [
            f"{company} Official Careers Portal - {career_url} (Verified 2026-12-05)",
            "Testora Quiz Company Placement Framework - https://testoraquiz.com"
        ],
    }


NOTES = [
    _company_note(
        slug="comp_01_tcs_nqt_digital_guide",
        order=46,
        company="TCS",
        title="TCS NQT, Ninja, Digital & Prime Complete Placement Preparation Guide",
        career_url="https://www.tcs.com/careers (Freshers: https://nextstep.tcs.com)",
        roles="TCS Ninja, TCS Digital, and TCS Prime entry-level technology roles",
        rounds_rows=[
            ["Foundation Section", "Numerical, Verbal & Reasoning Ability", "High speed & accuracy without negative guessing pitfalls"],
            ["Advanced Section", "Advanced Quants, Reasoning & Hands-on Coding", "Deciding tier separator for Digital/Prime shortlisting"],
            ["Technical + MR + HR", "Resume projects, SQL/OOP/DSA, Behavioral Fit", "Explain project end-to-end clearly"]
        ],
        aptitude_focus="TCS NQT places heavy emphasis on Numerical Ability (Number Systems, Statistics Mean/Median/SD, Mensuration, Time & Work, Percentages) and logical reasoning under per-question/sectional timers where skipping back may be restricted.",
        tech_focus="Technical interviewers thoroughly probe C/Java/Python fundamentals, OOP principles, SQL normalization/joins, and every skill/project written on your NextStep profile.",
        coding_focus="Coding prompts typically feature String parsing, Number theory, Matrix traversal, Two-Pointer window arrays, and HashMap frequency counting (1 Foundation easy-medium + 1 Advanced medium problem).",
        hr_focus="MR & HR interviewers evaluate adaptability, relocation readiness, willingness to learn emerging stacks, and integrity during academic project discussions.",
        code_ex={
            "title": "Array Equilibrium Index (Illustrative TCS Coding Pattern)",
            "explanation": "Finds earliest index where left sum equals right sum in O(N) time and O(1) space using total sum.",
            "code": "def equilibrium_index(nums: list[int]) -> int:\n    total = sum(nums)\n    left_sum = 0\n    for idx, val in enumerate(nums):\n        right_sum = total - left_sum - val\n        if left_sum == right_sum:\n            return idx\n        left_sum += val\n    return -1",
            "complexity": "Time: O(N), Extra Space: O(1)."
        },
        solved=[
            {"problem": "Illustrative Quant: Mean of 5 observations is 20 and variance is 9. Every observation increases by 4. Find new variance.", "solution": "Adding a constant shifts Mean (+4 -> 24) cleanly while keeping spread/Variance strictly unchanged = 9.", "answer": "9"},
            {"problem": "Illustrative Coding Trace: Count vowels & consonants ignoring digits cleanly in 'TCS2026'.", "solution": "T, C, S -> 3 consonants, 0 vowels; digits skipped via str.isalpha().", "answer": "Vowels: 0, Consonants: 3"}
        ],
        questions=[
            {"question": "Illustrative Practice: Standard deviation of {10, 10, 10, 10} is:", "options": ["10", "0", "1", "4"], "answer": "0", "explanation": "Zero spread around the mean 10 yields variance and SD equal to 0."},
            {"question": "Illustrative Practice: A sum doubles at Simple Interest in 8 years. Rate p.a. is:", "options": ["10%", "12.5%", "15%", "8%"], "answer": "12.5%", "explanation": "100% / 8 = 12.5% per annum."},
            {"question": "Illustrative Practice: Which SQL clause filters aggregated groups?", "options": ["WHERE", "ORDER BY", "HAVING", "DISTINCT"], "answer": "HAVING", "explanation": "HAVING evaluates after GROUP BY aggregation completes."},
            {"question": "Illustrative Practice: Time complexity of checking whether a sorted array contains a sum pair via Two Pointers:", "options": ["O(N^2)", "O(N log N)", "O(N)", "O(log N)"], "answer": "O(N)", "explanation": "Left and Right pointers converge monotonically in <= N steps."}
        ],
        is_paid=False, credit_cost=0
    ),
    _company_note(
        slug="comp_02_infosys_sp_dse_se_guide",
        order=47,
        company="Infosys",
        title="Infosys Systems Engineer, DSE & Specialist Programmer (SP) Preparation Guide",
        career_url="https://careers.infosys.com",
        roles="Systems Engineer (SE), Digital Specialist Engineer (DSE), and Specialist Programmer (SP)",
        rounds_rows=[
            ["Cognitive Screening", "Reasoning, Mathematical Ability & Verbal", "Puzzles, Cryptarithmetic & Data Sufficiency"],
            ["Pseudocode & Puzzle", "C/OOP pseudocode output + 4-number visual puzzles", "Master bitwise operators (XOR/shifts)"],
            ["SP/DSE Coding", "Greedy, DP, Graphs & Strings", "Clear constraints up to 10^5 in O(N log N)"],
            ["Technical + HR", "SDLC, DBMS, Project Design, Communication", "Clarity & collaborative poise"]
        ],
        aptitude_focus="Infosys aptitude tracks often include Data Sufficiency, Cryptarithmetic/Symbol substitution puzzles, Syllogisms, and Number Series puzzles requiring calm logical deduction.",
        tech_focus="Pseudocode MCQs heavily test Bitwise operators (&, |, ^, <<, >>), recursion call counts, and array index manipulation.",
        coding_focus="For DSE and Specialist Programmer tracks, focus on Greedy intervals, Binary Search on Answer, Dynamic Programming (LCS/Knapsack variants), and BFS/DFS shortest paths.",
        hr_focus="Emphasize structured self-learning, teamwork examples from hackathons/labs, and problem decomposition clarity.",
        code_ex={
            "title": "Bitwise XOR Missing Number & Bit Count Check",
            "explanation": "Illustrative bit-manipulation exercise aligned with Infosys pseudocode/coding fundamentals.",
            "code": "def find_unique(nums: list[int]) -> int:\n    acc = 0\n    for x in nums:\n        acc ^= x\n    return acc",
            "complexity": "O(N) time, O(1) space using x ^ x = 0 property."
        },
        solved=[
            {"problem": "Evaluate bitwise expression: (12 ^ 5) + (12 & 5).", "solution": "12=1100, 5=0101 -> 12^5 = 1001 (9); 12&5 = 0100 (4) -> 9 + 4 = 13.", "answer": "13"}
        ],
        questions=[
            {"question": "Illustrative Practice: Output of `5 ^ 3 ^ 5` in C/Java/Python:", "options": ["5", "3", "0", "8"], "answer": "3", "explanation": "XOR is associative & self-canceling: (5^5)^3 = 0^3 = 3."},
            {"question": "Illustrative Practice: Left shifting integer `7 << 2` produces:", "options": ["14", "28", "3", "9"], "answer": "28", "explanation": "Left shift by 2 multiplies by 2^2 = 4 -> 7 * 4 = 28."},
            {"question": "Illustrative Practice: Which DS helps detect cycle in undirected graph efficiently?", "options": ["Stack", "Disjoint Set Union (Union-Find)", "Trie", "Circular Queue"], "answer": "Disjoint Set Union (Union-Find)", "explanation": "Joining two nodes already sharing same root detects a cycle."}
        ]
    ),
    _company_note(
        slug="comp_03_wipro_nlth_elite_guide",
        order=48,
        company="Wipro",
        title="Wipro Elite / NLTH Placement Preparation Handbook",
        career_url="https://careers.wipro.com",
        roles="Project Engineer / Elite National Talent Hunt roles",
        rounds_rows=[
            ["Aptitude Test", "Quant, Logical & Verbal MCQs", "Fast foundational arithmetic & reading"],
            ["Written Communication", "150-200 word Essay Writing", "Structured intro-body-conclusion without grammar errors"],
            ["Online Coding", "2 Array/String/Number logic problems", "Clean syntax & zero infinite loops"],
            ["Business Discussion", "CS fundamentals + HR fit", "Highlight adaptability & clean basics"]
        ],
        aptitude_focus="Covers Time-Speed-Distance, Ratio-Proportion, Blood Relations, Coding-Decoding, and Sentence Completion alongside timed Verbal essay writing.",
        tech_focus="Expect Java/Python/C core syntax questions, OOP concepts (Encapsulation vs Abstraction), and foundational SQL queries.",
        coding_focus="Master prime/palindrome/GCD utilities, frequency maps, sorting custom strings, and basic 2D matrix rotations.",
        hr_focus="Practice crisp introduction, project role clarity, and calm answers on relocation/shift flexibility.",
        code_ex={
            "title": "Balanced Brackets Validator Using Stack (Python)",
            "explanation": "Clean O(N) stack check standard in Entry-Level coding rounds.",
            "code": "def is_balanced(s: str) -> bool:\n    match = {')': '(', ']': '[', '}': '{'}\n    stk = []\n    for ch in s:\n        if ch in '([{':\n            stk.append(ch)\n        elif ch in match:\n            if not stk or stk.pop() != match[ch]:\n                return False\n    return len(stk) == 0",
            "complexity": "O(N) time and space."
        },
        solved=[
            {"problem": "Compute HCF(84, 126) cleanly using Euclidean steps.", "solution": "126 % 84 = 42; 84 % 42 = 0 -> HCF = 42.", "answer": "42"}
        ],
        questions=[
            {"question": "Illustrative Practice: In essay tests, best paragraph structure follows:", "options": ["Single 300-word block", "Clear Intro + 2 Focused Body Points + Brief Conclusion", "Bullet points only", "SMS abbreviations"], "answer": "Clear Intro + 2 Focused Body Points + Brief Conclusion", "explanation": "Automated/human graders reward clear organization and grammatical accuracy."},
            {"question": "Illustrative Practice: Which data structure handles Undo operations and Balanced Parentheses naturally?", "options": ["Queue", "Stack", "Hash Table", "Min-Heap"], "answer": "Stack", "explanation": "LIFO order matches nested opening/closing scopes."}
        ]
    ),
    _company_note(
        slug="comp_04_accenture_ase_fullstack_guide",
        order=49,
        company="Accenture",
        title="Accenture ASE & Full-Stack Associate Complete Placement Guide",
        career_url="https://www.accenture.com/in-en/careers",
        roles="Associate Software Engineer (ASE) & Advanced ASE roles",
        rounds_rows=[
            ["Cognitive & Technical", "Critical Reasoning, Abstract Puzzles, Common Apps & MS Office/Cloud/Pseudocode", "Accuracy across pseudocode & cloud/networking MCQs"],
            ["Coding Round", "2 Coding Problems (Arrays/Strings/Sorting/Recursion)", "Clean passing of hidden cases"],
            ["Communication Round", "Spoken clarity, listening, repeat & fluency", "Quiet room, steady pacing"],
            ["Final Interview", "Resume walkthrough, cloud/project depth & behavioral", "Confident engineering articulation"]
        ],
        aptitude_focus="Includes Abstract/Visual Pattern Reasoning, Critical Statements, Pseudocode dry-runs, plus practical Computing/Networking/Cloud/Security MCQs.",
        tech_focus="Revise MS Excel/Cloud SaaS/Network layers alongside C/Java pseudocode loops, recursion trace trees, and REST/DB basics.",
        coding_focus="Practice clean string tokenization, array partitioning, binary search, and custom digit transformations.",
        hr_focus="Prepare stories demonstrating teamwork, fast upskilling in new tech stacks, and structured conflict resolution.",
        code_ex={
            "title": "Run-Length Character Compression (String Manipulation)",
            "explanation": "Illustrative coding pattern common in ASE coding assessments.",
            "code": "def rle_compress(s: str) -> str:\n    if not s:\n        return \"\"\n    out, count = [], 1\n    for i in range(1, len(s)):\n        if s[i] == s[i - 1]:\n            count += 1\n        else:\n            out.append(f\"{s[i - 1]}{count}\")\n            count = 1\n    out.append(f\"{s[-1]}{count}\")\n    return \"\".join(out)",
            "complexity": "O(N) linear scan."
        },
        solved=[
            {"problem": "Output of recursive f(n): if n<=1 return 1; return n * f(n-2) for n=5?", "solution": "f(5) = 5 * f(3) = 5 * 3 * f(1) = 15.", "answer": "15"}
        ],
        questions=[
            {"question": "Illustrative Practice: SaaS stands for:", "options": ["Storage as a System", "Software as a Service", "Serverless API Access", "System Access Security"], "answer": "Software as a Service", "explanation": "End-user cloud software hosted/managed centrally by vendor."},
            {"question": "Illustrative Practice: Default port for HTTPS encrypted web traffic is:", "options": ["21", "80", "443", "8080"], "answer": "443", "explanation": "HTTPS wraps HTTP over TLS on TCP port 443."}
        ]
    ),
    _company_note(
        slug="comp_05_cognizant_genc_pro_next_guide",
        order=50,
        company="Cognizant",
        title="Cognizant GenC, GenC Pro & GenC Next Complete Placement Guide",
        career_url="https://careers.cognizant.com",
        roles="GenC, GenC Elevate/Pro (Specialized Cloud/Data/Testing), and GenC Next (Full-Stack)",
        rounds_rows=[
            ["Communication & Aptitude", "Quant, Logical Reasoning, Verbal & SVAR/Communication", "Precision on puzzles & reading"],
            ["Technical Assessment", "Java/Python/SQL/Web UI Coding + MCQs", "Solid SQL joins & clean Java/Python scripts"],
            ["SME Interview", "Deep code review, live SQL queries & framework discussion", "Hands-on debugging fluency"]
        ],
        aptitude_focus="Focus on Quantitative Word Problems, Data Interpretation tables, Syllogisms, Direction Sense, and Sentence Correction.",
        tech_focus="SQL Joins/Subqueries/Aggregations + Core OOP + Java Collections OR Python + HTML/CSS/JS basics for GenC Next.",
        coding_focus="Array sorting, distinct pair counting, SQL grouping queries, and string manipulation.",
        hr_focus="Articulate adaptability across enterprise delivery teams, testing quality mindset, and continuous certification interest.",
        code_ex={
            "title": "Distinct Pair Difference Equal to K (O(N) Hashing)",
            "explanation": "Clean set lookup avoiding nested O(N^2) loops.",
            "code": "def count_pairs_diff_k(nums: list[int], k: int) -> int:\n    uniq = set(nums)\n    return sum(1 for x in uniq if (x + k) in uniq)",
            "complexity": "Time O(N), Space O(N)."
        },
        solved=[
            {"problem": "Write SQL to count students per department showing ONLY departments with > 30 students.", "solution": "SELECT dept_id, COUNT(*) AS cnt FROM students GROUP BY dept_id HAVING COUNT(*) > 30;", "answer": "Use GROUP BY + HAVING"}
        ],
        questions=[
            {"question": "Illustrative Practice: Which SQL keyword filters rows BEFORE grouping?", "options": ["HAVING", "WHERE", "GROUP BY", "ORDER BY"], "answer": "WHERE", "explanation": "WHERE drops non-matching tuples prior to group formation."},
            {"question": "Illustrative Practice: Polymorphism via same method name with different parameter list inside one class is:", "options": ["Method Overriding", "Method Overloading", "Encapsulation", "Abstraction"], "answer": "Method Overloading", "explanation": "Resolved at compile time via signature arity/types."}
        ]
    ),
    _company_note(
        slug="comp_06_capgemini_exceller_guide",
        order=51,
        company="Capgemini",
        title="Capgemini Exceller Recruitment & Pseudocode Placement Guide",
        career_url="https://www.capgemini.com/in-en/careers",
        roles="Software Analyst / Senior Analyst (Exceller Campus Track)",
        rounds_rows=[
            ["Technical MCQs & Pseudocode", "C/DSA/Cloud/Network pseudocode tracing", "Trace loops, bitwise & recursion accurately"],
            ["English Communication", "Grammar, Comprehension & Vocabulary", "Rapid reading & error detection"],
            ["Game-Based Aptitude", "Spatial/Grid/Deductive cognitive mini-games", "Stay calm under visual pattern timers"],
            ["Technical + HR", "Core specialization + Behavioral interview", "Explain DB, OOP & team contributions cleanly"]
        ],
        aptitude_focus="Game-based cognitive rounds evaluate working memory, deductive grid switching, and pattern symmetry—stay calm, learn rules during tutorial slides, and minimize wild clicks.",
        tech_focus="Exceller Pseudocode tracks feature C bitwise shifts, nested `for` loop counters, recursive returns, Stack/Queue properties, and Cloud/Linux basics.",
        coding_focus="Implement clean modular functions for string frequencies, prime ranges, and array leaders.",
        hr_focus="Highlight collaboration, client empathy, structured problem-solving, and learning agility.",
        code_ex={
            "title": "Array Leaders Scan from Right (Capgemini Practice Pattern)",
            "explanation": "Prints elements strictly greater than all elements to their right in one backward pass.",
            "code": "def find_leaders(arr: list[int]) -> list[int]:\n    leaders = []\n    max_right = float('-inf')\n    for x in reversed(arr):\n        if x > max_right:\n            leaders.append(x)\n            max_right = x\n    return leaders[::-1]",
            "complexity": "O(N) single pass, O(1) auxiliary working variables."
        },
        solved=[
            {"problem": "Trace C pseudocode: int a=4, b=6; a = a ^ b; b = a ^ b; a = a ^ b; Find final (a, b).", "solution": "XOR swap exchanges values cleanly without temp variable: a=6, b=4.", "answer": "a = 6, b = 4"}
        ],
        questions=[
            {"question": "Illustrative Practice: Time complexity of reversing an array of size N in-place:", "options": ["O(1) time, O(N) space", "O(N) time, O(1) space", "O(N log N) time", "O(N^2) time"], "answer": "O(N) time, O(1) space", "explanation": "Two pointers swap from both ends meeting at middle."},
            {"question": "Illustrative Practice: Which traversal uses a Queue data structure?", "options": ["DFS", "BFS / Level Order", "Postorder Recursive", "Binary Search"], "answer": "BFS / Level Order", "explanation": "FIFO Queue processes nodes layer by layer by shortest hop distance."}
        ]
    ),
    _company_note(
        slug="comp_07_hcltech_campus_hiring",
        order=52,
        company="HCLTech",
        title="HCLTech Graduate Engineer & Aptitude Placement Preparation Guide",
        career_url="https://www.hcltech.com/careers",
        roles="Graduate Engineer Trainee / Software Engineer",
        rounds_rows=[
            ["Aptitude & Reasoning", "Quant, Logical & English Grammar", "Core formulas + accuracy"],
            ["Technical Basics", "C/Java, OS, DBMS, Networking", "Strong OS/Network fundamentals"],
            ["Technical & HR Interviews", "Projects, debugging & motivation", "Clarity & ownership"]
        ],
        aptitude_focus="Percentages, Ratio, Time & Work, Coding-Decoding, Direction Sense, and Business Comprehension.",
        tech_focus="HCLTech evaluates both Software and Infrastructure engineering tracks—revise Linux commands, TCP/IP, DNS/DHCP, OS threads, and basic C/Java.",
        coding_focus="Basic array transformations, palindrome checks, factorial/Fibonacci recursion vs iteration.",
        hr_focus="Communicate reliability, team spirit, and real enthusiasm for enterprise engineering & cloud operations.",
        code_ex={
            "title": "Iterative vs Recursive Binary Search Check",
            "explanation": "Iterative version uses O(1) stack space avoiding recursion limit issues.",
            "code": "def binary_search(arr: list[int], target: int) -> int:\n    lo, hi = 0, len(arr) - 1\n    while lo <= hi:\n        mid = lo + (hi - lo) // 2\n        if arr[mid] == target:\n            return mid\n        elif arr[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1",
            "complexity": "O(log N) time, O(1) space."
        },
        solved=[
            {"problem": "What Linux command lists running processes along with CPU/MEM filters?", "solution": "`ps aux` prints static snapshot; `top` or `htop` displays interactive live metrics.", "answer": "ps aux / top"}
        ],
        questions=[
            {"question": "Illustrative Practice: Protocol used automatically by hosts on boot to lease a dynamic IPv4 address:", "options": ["DNS", "ARP", "DHCP", "SMTP"], "answer": "DHCP", "explanation": "Dynamic Host Configuration Protocol assigns IP, subnet mask, gateway, and DNS."}
        ]
    ),
    _company_note(
        slug="comp_08_tech_mahindra_prep",
        order=53,
        company="Tech Mahindra",
        title="Tech Mahindra Campus Hiring, Aptitude & Conversational Test Guide",
        career_url="https://careers.techmahindra.com/",
        roles="Associate Software Engineer / Telecom & Digital Services Trainee",
        rounds_rows=[
            ["Aptitude + English", "Quant, Logical, Reading & Essay", "Speed + clear paragraph coherence"],
            ["Technical + Psychometric", "CS MCQs, Coding & Behavioral consistency", "Consistent honest responses"],
            ["Technical / HR Rounds", "Project walk-through & domain clarity", "Clean OOP + SQL + networking"]
        ],
        aptitude_focus="Focus on Simple/Compound Interest, Averages, Mixtures, Number Series, and Para Jumbles.",
        tech_focus="OOP inheritance/interfaces, DBMS keys/normalization, basic Linux & Telecom/Networking basics.",
        coding_focus="Matrix sums, string reversal ignoring punctuation, duplicate removal maintaining order.",
        hr_focus="Prepare concise answers around project teamwork, conflict handling, and willingness to relocate.",
        code_ex={
            "title": "Order-Preserving Deduplication (Python)",
            "explanation": "Preserves first-seen order in O(N) time.",
            "code": "def dedup_preserve_order(items: list[int]) -> list[int]:\n    seen, out = set(), []\n    for x in items:\n        if x not in seen:\n            seen.add(x)\n            out.append(x)\n    return out",
            "complexity": "O(N) time and space."
        },
        solved=[
            {"problem": "Two trains 100m and 150m run towards each other at 40 km/h and 50 km/h. Crossing time?", "solution": "Rel speed = 90 km/h = 25 m/s. Total distance = 250m -> 250 / 25 = 10 seconds.", "answer": "10 seconds"}
        ],
        questions=[
            {"question": "Illustrative Practice: Primary key in a relational database table MUST be:", "options": ["Nullable and duplicate", "Unique and NOT NULL", "Auto-increment integers only", "Indexed strings only"], "answer": "Unique and NOT NULL", "explanation": "Entity integrity guarantees every tuple is uniquely identifiable without NULLs."}
        ]
    ),
    _company_note(
        slug="comp_09_ibm_ase_prep_guide",
        order=54,
        company="IBM",
        title="IBM Associate Systems Engineer & Coding Assessment Preparation Guide",
        career_url="https://www.ibm.com/careers",
        roles="Associate Systems Engineer, Backend & Cloud Developer",
        rounds_rows=[
            ["Coding Assessment", "Array/String/Simulation problems + SQL", "Focus on clean edge-case compliance"],
            ["English / Cognitive", "Grammar & Workplace Comprehension", "Clear reading & precision"],
            ["Technical + Behavioral", "Cloud, Containers, Git, OOP & IBM Growth Mindset", "Showcase CI/CD, Linux & real debugging stories"]
        ],
        aptitude_focus="Number series, time/work, analytical grids, and concise technical English comprehension.",
        tech_focus="IBM strongly values practical engineering craft: Git workflows, Docker basics, REST APIs, Linux CLI, SQL queries, and Java/Python cleanly.",
        coding_focus="String compression, interval merging, JSON/log parsing simulations, and hash map aggregations.",
        hr_focus="Be ready to discuss continuous learning, Red Hat/Cloud ecosystems, open-source teamwork, and ethical engineering decisions.",
        code_ex={
            "title": "Merge Overlapping Time Intervals (Sorting + Linear Scan)",
            "explanation": "Classic scheduling & calendar aggregation pattern.",
            "code": "def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:\n    if not intervals:\n        return []\n    intervals.sort()\n    merged = [intervals[0]]\n    for start, end in intervals[1:]:\n        if start <= merged[-1][1]:\n            merged[-1][1] = max(merged[-1][1], end)\n        else:\n            merged.append([start, end])\n    return merged",
            "complexity": "O(N log N) due to interval start sort."
        },
        solved=[
            {"problem": "What distinguishes `git merge` from `git rebase` when integrating a feature branch?", "solution": "`git merge` joins branches with a merge commit keeping exact chronology; `git rebase` replays local commits cleanly onto target tip creating a linear history.", "answer": "Merge preserves branch topology; Rebase builds linear commit history"}
        ],
        questions=[
            {"question": "Illustrative Practice: Sorting N intervals by start time dominates Merge Intervals runtime at:", "options": ["O(N)", "O(N log N)", "O(N^2)", "O(log N)"], "answer": "O(N log N)", "explanation": "Comparison sorting dominates the subsequent linear merge sweep."}
        ]
    ),
    _company_note(
        slug="comp_10_deloitte_consulting_analyst_guide",
        order=55,
        company="Deloitte",
        title="Deloitte USI & India Campus Recruitment: NLA, Aptitude & Case Prep",
        career_url="https://www2.deloitte.com/in/en/pages/careers/careers.html",
        roles="Analyst, Associate Analyst (Risk, Cloud, Consulting, Tech)",
        rounds_rows=[
            ["Aptitude & Versant", "Quant, Logical Reasoning, Verbal & Spoken English", "Balanced accuracy + business articulation"],
            ["Technical / Coding MCQ", "SQL, Python/Java basics, SDLC & Security", "Strong SQL & SDLC fundamentals"],
            ["Case / Technical + JAM", "Just-A-Minute speaking + Consulting Case & Resume", "Structured communication under gentle pressure"]
        ],
        aptitude_focus="Deloitte NLA assessments combine Quantitative DI/Percentages, Logical Puzzles, and Verbal Reading Comprehension cleanly alongside Versant voice fluency.",
        tech_focus="SQL business queries (joins, retention cohorts), SDLC Agile/QA awareness, Cybersecurity/Cloud fundamentals, and Excel/Data interpretation.",
        coding_focus="Data parsing, aggregate grouping, palindrome/anagram logic, and clean algorithmic narration.",
        hr_focus="Expect client-scenario questions, Just-A-Minute (JAM) speaking exercises, and business value discussions around your college projects.",
        code_ex={
            "title": "Customer Order Cohort Aggregation SQL Query",
            "explanation": "Typical Analyst SQL assessment comparing repeat vs single-order buyers.",
            "code": "SELECT customer_id, COUNT(order_id) AS total_orders, SUM(amount) AS revenue\nFROM orders\nWHERE status = 'completed'\nGROUP BY customer_id\nHAVING COUNT(order_id) >= 2\nORDER BY revenue DESC;",
            "complexity": "Uses WHERE pre-filter + GROUP BY + HAVING cleanly."
        },
        solved=[
            {"problem": "Approach a consulting guesstimate: 'Estimate daily UPI transactions at your college campus canteen.'", "solution": "Structure top-down: Total students (3000) * Daily canteen visit % (40% = 1200) * Avg transactions/visit (1.3) * Digital UPI share (85%) ~= 1,326 transactions/day.", "answer": "Structured assumptions ~1,300/day"}
        ],
        questions=[
            {"question": "Illustrative Practice: In a structured Case/Guesstimate interview, interviewers evaluate primarily:", "options": ["Exact lucky final number", "Logical MECE breakdown & explicit reasonable assumptions", "Fastest random guess", "Technical acronyms only"], "answer": "Logical MECE breakdown & explicit reasonable assumptions", "explanation": "Structured step-by-step reasoning matters far more than memorized trivia."}
        ]
    ),
    _company_note(
        slug="comp_11_faang_sde_product_prep",
        order=56,
        company="Amazon / Microsoft / Google",
        title="Top Product Companies (Amazon, Microsoft, Google) SDE Campus Prep Roadmap",
        career_url="https://www.amazon.jobs | https://careers.microsoft.com | https://careers.google.com",
        roles="Software Development Engineer (SDE-1 / SWE Intern)",
        rounds_rows=[
            ["Online Assessment (OA)", "2 Medium-Hard DSA + Work-Style Simulation", "Clean optimal O(N log N) / DP / Graph solutions"],
            ["DSA Coding Interviews (2-3x)", "Live collaborative coding, Edge Cases & Complexity", "Think aloud, test edge cases before concluding"],
            ["LLD / Core CS / Behavioral", "OOP Design, Concurrency, OS/DB & Leadership Principles", "Prepared STAR metrics + clean extensible classes"]
        ],
        aptitude_focus="Product OAs skip general arithmetic almost entirely (aside from combinatorics/probability math inside coding tasks) and focus deeply on algorithmic efficiency under 10^5-10^6 constraints.",
        tech_focus="Master Trees/Graphs (BFS/DFS/Topo/Dijkstra), Dynamic Programming, Heaps/Tries, Sliding Window, Binary Search on Answer, and Multi-threading/DB locking basics.",
        coding_focus="Always verify brute-force -> bottleneck analysis -> optimal time/space trade-off -> clean readable code -> dry run on empty, 1-element, negative, and duplicate cases.",
        hr_focus="Amazon explicitly interviews against its 16 Leadership Principles (Customer Obsession, Ownership, Dive Deep, Bias for Action) via real concrete STAR stories.",
        code_ex={
            "title": "LRU Cache Design in O(1) Get & Put (OrderedDict / HashMap + DLL)",
            "explanation": "Top product interview LLD + DSA classic testing HashMap + Doubly Linked List.",
            "code": "from collections import OrderedDict\n\nclass LRUCache:\n    def __init__(self, capacity: int):\n        self.cap = capacity\n        self.cache: OrderedDict[int, int] = OrderedDict()\n\n    def get(self, key: int) -> int:\n        if key not in self.cache:\n            return -1\n        self.cache.move_to_end(key)\n        return self.cache[key]\n\n    def put(self, key: int, val: int) -> None:\n        if key in self.cache:\n            self.cache.move_to_end(key)\n        self.cache[key] = val\n        if len(self.cache) > self.cap:\n            self.cache.popitem(last=False)",
            "complexity": "get() and put() execute strictly in O(1) time."
        },
        solved=[
            {"problem": "What data structures combine to build an O(1) LRU Cache from scratch without library helpers?", "solution": "A HashMap (`key -> Node*`) provides O(1) lookup, paired with a Doubly Linked List maintaining recency order in O(1) move-to-front / tail eviction.", "answer": "HashMap + Doubly Linked List"}
        ],
        questions=[
            {"question": "Illustrative Practice: Optimal time complexity to find Kth Largest Element in an unsorted array of size N using a Min-Heap of size K:", "options": ["O(N log N)", "O(N log K)", "O(K log N)", "O(N^2)"], "answer": "O(N log K)", "explanation": "Maintain size-K min-heap across N scans -> O(N log K) time, O(K) space."},
            {"question": "Illustrative Practice: In Behavioral STAR interviews, what does the 'R' stand for?", "options": ["Requirement", "Result (quantified outcome & reflection)", "Role", "Resolution only"], "answer": "Result (quantified outcome & reflection)", "explanation": "Situation, Task, Action, Result—always conclude with measurable impact."}
        ],
        is_paid=True, credit_cost=49
    ),
    _company_note(
        slug="comp_12_zoho_ltimindtree_guide",
        order=57,
        company="Zoho & LTIMindtree",
        title="Zoho & LTIMindtree Technical Coding & System Design Campus Guide",
        career_url="https://www.zoho.com/careers/ | https://www.ltimindtree.com/careers/",
        roles="Member Technical Staff (Zoho) & Graduate Engineer Trainee (LTIMindtree)",
        rounds_rows=[
            ["Aptitude + C/Java Trace", "Output prediction, pointers, nested loops & quant", "Accuracy on dry-run output tracing"],
            ["Short Programming", "5-6 Matrix, String & Pattern coding tasks (no STL shortcuts at Zoho!)", "Implement clean logic using bare arrays & loops"],
            ["Advanced System Application", "Build CLI console app (Ticket Booking, Taxi Dispatch, Railway, Bank)", "Modular OOP, clean state & zero crashes"],
            ["Technical + HR", "Deep project engineering, SQL & problem persistence", "Strong fundamentals & clear thought process"]
        ],
        aptitude_focus="Zoho round 1 tests tricky C pointer/recursion output traces alongside logical aptitude. LTIMindtree combines aptitude, verbal, and technical MCQs.",
        tech_focus="Zoho expects you to write algorithms cleanly from primitives (sorting, custom hashing/parsing without high-level shortcuts) and build interactive OOP console applications cleanly.",
        coding_focus="Practice CLI state machines (Railway Ticket Waitlist/RAC allocation, Matrix word search, Base conversion, Expression parsing).",
        hr_focus="Demonstrate product craftsmanship, persistence when debugging tough edge cases, and genuine passion for clean code.",
        code_ex={
            "title": "In-Place Matrix 90-Degree Clockwise Rotation (Zero Extra Matrix)",
            "explanation": "Transpose matrix then reverse every row in O(N^2) time and O(1) space.",
            "code": "def rotate_90_cw(mat: list[list[int]]) -> None:\n    n = len(mat)\n    for i in range(n):\n        for j in range(i + 1, n):\n            mat[i][j], mat[j][i] = mat[j][i], mat[i][j]\n    for row in mat:\n        row.reverse()",
            "complexity": "O(N^2) time, O(1) in-place auxiliary space."
        },
        solved=[
            {"problem": "What two elementary operations rotate a square NxN matrix 90 deg clockwise in-place?", "solution": "1. Transpose across main diagonal (`mat[i][j] <-> mat[j][i]`). 2. Reverse each horizontal row.", "answer": "Transpose + Reverse each row"}
        ],
        questions=[
            {"question": "Illustrative Practice: Rotating an NxN matrix 90 deg COUNTER-CLOCKWISE in-place requires:", "options": ["Transpose + Reverse rows", "Transpose + Reverse columns", "Reverse rows only", "Double transpose"], "answer": "Transpose + Reverse columns", "explanation": "Transpose followed by column reversal (or reverse rows then transpose) produces 90 deg CCW rotation."}
        ]
    )
]
