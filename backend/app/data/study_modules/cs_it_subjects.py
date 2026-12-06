"""Computer Science & IT Core Subjects (10 Complete Modules)."""

NOTES = [
    {
        "slug": "cs_01_dbms_normalization_acid",
        "title": "DBMS: ER Modeling, Keys, Functional Dependencies, Normalization & ACID",
        "category": "cs_it",
        "category_display": "Computer Science & IT",
        "subcategory": "Databases",
        "exam_name": "GATE CS, Infosys, TCS, Cognizant & Backend Interviews",
        "subject": "Database Management Systems",
        "topic": "DBMS & Normalization",
        "difficulty": "Intermediate",
        "description": "Master super/candidate keys via attribute closure (X+), 1NF to BCNF & 4NF decomposition rules, lossless join tests, ACID transaction isolation, and 2PL locking.",
        "prerequisites": "Relational table concepts.",
        "syllabus_weightage": "Top technical subject in placements & 7-9 marks in GATE CS.",
        "diagram_nodes": ["Compute X+ Closure", "Find Candidate Keys", "Check Partial FD (2NF)", "Check Transitive (3NF)", "Enforce Superkey LHS (BCNF)"],
        "diagram_title": "Relational Normalization Escalation Ladder",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "CORE",
        "badge_color": "blue",
        "display_order": 36,
        "learning_objectives": [
            "Determine ALL candidate keys of any relation schema systematically via Attribute Closure.",
            "Classify tables accurately into 1NF, 2NF, 3NF, or BCNF without guesswork.",
            "Explain ACID properties and transaction anomalies (Dirty Read, Phantom Read)."
        ],
        "concepts": [
            {
                "heading": "Normal Forms Hierarchy (1NF -> BCNF)",
                "paragraphs": [
                    "A Prime Attribute belongs to AT LEAST ONE candidate key. In any non-trivial FD X -> Y: 2NF forbids partial dependencies (Proper subset of Candidate Key -> Non-prime attribute). 3NF allows X -> Y iff X is a Superkey OR Y is Prime. BCNF is strictest: X MUST be a Superkey for every non-trivial FD!",
                    "Notice every BCNF schema is automatically 3NF, 2NF, and 1NF, and lossless decomposition into BCNF always exists (though dependency preservation isn't always guaranteed as in 3NF)."
                ],
                "table": {
                    "headers": ["Normal Form", "Eliminates", "Exact Condition on X -> Y (non-trivial)"],
                    "rows": [
                        ["1NF", "Multivalued / repeating groups", "All attribute domains atomic"],
                        ["2NF", "Partial key dependency", "No proper subset of CK -> Non-prime"],
                        ["3NF", "Transitive dependency", "X is Superkey OR Y is Prime"],
                        ["BCNF", "All non-superkey determinants", "X MUST be Superkey unconditionally"]
                    ]
                }
            },
            {
                "heading": "ACID Properties & Isolation Anomalies",
                "paragraphs": [
                    "Atomicity (all-or-nothing via Undo log), Consistency (integrity constraints hold), Isolation (concurrent transactions appear serializable via MVCC/Locks), and Durability (committed writes survive crash via WAL Redo log)."
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Given R(A,B,C,D) with FDs AB -> C, C -> D, D -> A. Find candidate keys.", "solution": "B appears on NO RHS so B is mandatory in every CK. Closures: (AB)+={A,B,C,D}; (BC)+={B,C,D,A}; (BD)+={B,D,A,C}. Keys: AB, BC, BD.", "answer": "Candidate Keys: {AB, BC, BD}"}
        ],
        "common_mistakes": [
            "Testing 2NF partial dependency against just ONE chosen Primary Key instead of checking ALL Candidate Keys!"
        ],
        "shortcuts_tips": [
            "Any attribute missing from ALL right-hand sides of FDs MUST belong to EVERY candidate key."
        ],
        "practice_questions": [
            {"question": "Which normal form allows a prime attribute on RHS when LHS is NOT a superkey?", "options": ["BCNF", "3NF", "4NF", "Only 1NF"], "answer": "3NF", "explanation": "3NF permits X->Y if Y is prime; BCNF forbids it unless X is a superkey."},
            {"question": "Dirty Read anomaly occurs when Transaction T1 reads uncommitted data rolled back by T2. Which minimum isolation level blocks Dirty Reads?", "options": ["Read Uncommitted", "Read Committed", "Chaos", "None"], "answer": "Read Committed", "explanation": "Read Committed strictly reads committed snapshots/locks."}
        ],
        "revision_summary": [
            "Check Candidate Keys using attribute closure first.",
            "3NF guarantees lossless + dependency-preserving decomposition."
        ],
        "references": ["Silberschatz Database System Concepts", "Testora Quiz CS Core - https://testoraquiz.com"]
    },
    {
        "slug": "cs_02_sql_joins_window_indexing",
        "title": "SQL Mastery: Joins, Subqueries, Window Functions & B+ Tree Indexing",
        "category": "cs_it",
        "category_display": "Computer Science & IT",
        "subcategory": "SQL & Query Tuning",
        "exam_name": "Placements (TCS, Accenture, Deloitte, Amazon DE) & GATE",
        "subject": "SQL & Databases",
        "topic": "SQL Queries & Indexing",
        "difficulty": "Intermediate",
        "description": "Write production SQL cleanly: INNER/LEFT/FULL/SELF joins, GROUP BY vs HAVING execution order, ROW_NUMBER/RANK/DENSE_RANK window functions, and B+ Tree index design.",
        "prerequisites": "Basic SELECT/WHERE SQL familiarity.",
        "syllabus_weightage": "Top practical assessment task in Deloitte, TCS, Cognizant, and Analyst coding tests.",
        "diagram_nodes": ["FROM / JOIN", "WHERE (Rows)", "GROUP BY", "HAVING (Groups)", "SELECT -> ORDER BY -> LIMIT"],
        "diagram_title": "SQL Logical Execution Pipeline Order",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "POPULAR",
        "badge_color": "blue",
        "display_order": 37,
        "learning_objectives": [
            "Recall logical SQL execution order (FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY).",
            "Solve Nth Highest Salary using both correlated subqueries and DENSE_RANK() OVER().",
            "Distinguish Clustered vs Non-Clustered B+ Tree indexes and avoid function-wrapping index killers."
        ],
        "concepts": [
            {
                "heading": "SQL Execution Order, Window Functions & Index Traps",
                "paragraphs": [
                    "SQL executes FROM/JOIN first, then WHERE filters individual rows BEFORE grouping, GROUP BY aggregates buckets, HAVING filters aggregated groups, SELECT projects aliases & window functions, and finally ORDER BY/LIMIT sorts and caps results—explaining why column aliases from SELECT fail inside WHERE!",
                    "DENSE_RANK() assigns consecutive ranks without gaps on ties (1, 2, 2, 3), whereas RANK() leaves gaps (1, 2, 2, 4) and ROW_NUMBER() forces unique numbers (1, 2, 3, 4)."
                ],
                "table": {
                    "headers": ["Clause / Concept", "Key Purpose", "Important Subtlety"],
                    "rows": [
                        ["WHERE vs HAVING", "WHERE filters pre-group rows; HAVING filters groups", "Aggregates (COUNT/SUM) belong in HAVING/SELECT"],
                        ["UNION vs UNION ALL", "UNION removes duplicates (slow sort); UNION ALL keeps all", "Prefer UNION ALL when sets disjoint"],
                        ["TRUNCATE vs DELETE", "TRUNCATE DDL resets pages fast; DELETE DML row-by-row", "DELETE supports WHERE + Triggers cleanly"]
                    ]
                }
            }
        ],
        "code_examples": [
            {
                "title": "Top-2 Earners Per Department Using DENSE_RANK() Window Function",
                "explanation": "Common SQL interview query avoiding slow O(N^2) correlated subqueries.",
                "code": "WITH RankedSalaries AS (\n    SELECT emp_id, name, dept_id, salary,\n           DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk\n    FROM employees\n)\nSELECT emp_id, name, dept_id, salary\nFROM RankedSalaries\nWHERE rnk <= 2;",
                "complexity": "Single partition sort scan; handles salary ties accurately without skipping ranks."
            }
        ],
        "solved_examples": [
            {"problem": "Table A has rows (1, 1, NULL) and Table B has (1, NULL). How many rows return from A INNER JOIN B ON A.id = B.id?", "solution": "In SQL three-valued logic, NULL = NULL evaluates to UNKNOWN (never TRUE!), so only the two 1s match Table B's 1 -> 2 rows.", "answer": "2 rows (NULL never joins with NULL via =)"}
        ],
        "common_mistakes": [
            "Writing `WHERE COUNT(*) > 5` instead of `HAVING COUNT(*) > 5`.",
            "Wrapping indexed columns like `WHERE YEAR(created_at) = 2026` which disables B+ Tree range seek!"
        ],
        "shortcuts_tips": [
            "Rewrite `YEAR(dt) = 2026` as `dt >= '2026-01-01' AND dt < '2027-01-01'` (SARGable query!)."
        ],
        "practice_questions": [
            {"question": "Given salaries [100, 90, 90, 80], what DENSE_RANK() value does 80 receive (ORDER BY salary DESC)?", "options": ["4", "3", "2", "1"], "answer": "3", "explanation": "Ranks are 1 (100), 2 (90), 2 (90), 3 (80)."},
            {"question": "Which command removes all rows cleanly while keeping table structure and typically cannot use a WHERE clause?", "options": ["DELETE", "TRUNCATE", "DROP", "ALTER"], "answer": "TRUNCATE", "explanation": "TRUNCATE deallocates table data pages globally while preserving schema."}
        ],
        "revision_summary": [
            "Logical order: FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY.",
            "DENSE_RANK leaves zero gaps across ties; NULL != NULL in SQL joins."
        ],
        "references": ["PostgreSQL & SQL Standard Reference - https://www.postgresql.org/docs/", "Testora Quiz SQL Guide - https://testoraquiz.com"]
    },
    {
        "slug": "cs_03_operating_systems_scheduling_deadlocks",
        "title": "Operating Systems: Processes, Threads, CPU Scheduling, Deadlocks & Virtual Memory",
        "category": "cs_it",
        "category_display": "Computer Science & IT",
        "subcategory": "Systems Core",
        "exam_name": "GATE CS, Placements (Amazon, Cisco, TCS, HCL)",
        "subject": "Operating Systems",
        "topic": "OS Processes & Memory",
        "difficulty": "Intermediate",
        "description": "Master PCB vs Thread context switch, FCFS/SJF/SRTF/Round-Robin scheduling metrics, Semaphores vs Mutex, Coffman deadlock conditions, Banker's safety, Paging & TLB calculations.",
        "prerequisites": "Binary memory addressing basics.",
        "syllabus_weightage": "8-10 marks in GATE CS and core round 1/2 across systems roles.",
        "diagram_nodes": ["New -> Ready Queue", "CPU Scheduler Dispatch", "Running / Preempt", "Blocked (I/O Wait)", "Terminated"],
        "diagram_title": "5-State Process Transition Model",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "CORE",
        "badge_color": "blue",
        "display_order": 38,
        "learning_objectives": [
            "Compare process isolation vs lightweight threads sharing Heap/Code/FD tables.",
            "Compute Turnaround Time, Waiting Time, and TLB Effective Memory Access Time (EMAT).",
            "Identify all 4 Coffman deadlock conditions and apply Page Fault / Thrashing control."
        ],
        "concepts": [
            {
                "heading": "Process Scheduling, Deadlocks & Virtual Memory Formulas",
                "paragraphs": [
                    "Processes own independent virtual address spaces, while sibling Threads within one process share Code, Data, Heap, and Open Files—keeping private Stack & Registers only. Hence thread switching avoids flushing page tables/TLB.",
                    "Deadlock requires all four Coffman conditions simultaneously: (1) Mutual Exclusion, (2) Hold and Wait, (3) No Preemption, and (4) Circular Wait. Breaking ANY one prevents deadlock structurally."
                ],
                "formulas": [
                    "Turnaround Time (TAT) = Completion Time - Arrival Time",
                    "Waiting Time (WT) = TAT - Burst Time",
                    "TLB EMAT = HitRatio * (TLB_time + Mem_time) + (1 - HitRatio) * (TLB_time + 2 * Mem_time)"
                ],
                "table": {
                    "headers": ["Scheduling Policy", "Preemptive?", "Key Trait"],
                    "rows": [
                        ["FCFS", "No", "Convoy effect when long CPU burst precedes short I/O jobs"],
                        ["SRTF", "Yes", "Provably minimizes Average Waiting Time (risk: starvation)"],
                        ["Round Robin", "Yes", "Time-sliced fairness; high context-switch overhead if quantum tiny"],
                        ["LRU Page Repl.", "Stack Alg.", "Never suffers Belady's Anomaly (unlike FIFO!)"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Compute TLB EMAT given 90% TLB hit rate, TLB lookup 10 ns, main memory access 100 ns (single-level page table).", "solution": "EMAT = 0.90*(10 + 100) + 0.10*(10 + 2*100) = 99 + 21 = 120 ns.", "answer": "120 ns"},
            {"problem": "32-bit virtual address with 4 KB page size: split into VPN bits and Page Offset bits.", "solution": "4 KB = 2^12 bytes -> Offset = 12 bits; Virtual Page Number = 32 - 12 = 20 bits.", "answer": "20-bit VPN, 12-bit Offset"}
        ],
        "common_mistakes": [
            "Using Waiting Time = Start - Arrival on Preemptive schedulers (SRTF/RR)—ALWAYS compute WT = Completion - Arrival - Burst!"
        ],
        "shortcuts_tips": [
            "Belady's Anomaly (more RAM frames causing MORE page faults) occurs ONLY in non-stack algorithms like FIFO/Random, never LRU or Optimal."
        ],
        "practice_questions": [
            {"question": "Which component do sibling threads inside the SAME process NOT share?", "options": ["Heap Memory", "Global Variables", "Call Stack & Registers", "Open File Descriptors"], "answer": "Call Stack & Registers", "explanation": "Each execution thread needs independent execution stack and CPU register state."},
            {"question": "Which page replacement algorithm minimizes page faults theoretically?", "options": ["FIFO", "LRU", "Optimal (Belady MIN)", "Clock"], "answer": "Optimal (Belady MIN)", "explanation": "Replacing page unused farthest into future achieves minimum possible faults."}
        ],
        "revision_summary": [
            "TAT = Completion - Arrival; WT = TAT - Burst.",
            "Break any 1 of 4 Coffman conditions to prevent deadlocks."
        ],
        "references": ["Silberschatz Operating System Concepts", "Testora Quiz Systems Track - https://testoraquiz.com"]
    },
    {
        "slug": "cs_04_computer_networks_tcpip_tls",
        "title": "Computer Networks: OSI & TCP/IP, Subnetting, TCP Congestion & HTTP/HTTPS",
        "category": "cs_it",
        "category_display": "Computer Science & IT",
        "subcategory": "Networking",
        "exam_name": "GATE CS, Cisco, Placements & DevOps",
        "subject": "Computer Networks",
        "topic": "CN & Protocols",
        "difficulty": "Intermediate",
        "description": "Master 7-layer OSI vs 4-layer TCP/IP protocols, CIDR subnetting (/24 to /30), ARP/DNS lookup path, TCP 3-way handshake & AIMD congestion control, and TLS 1.3 HTTPS lifecycle.",
        "prerequisites": "Binary powers of 2.",
        "syllabus_weightage": "Core interview topic for Backend/DevOps/Cloud + 7-9 marks in GATE CS.",
        "diagram_nodes": ["DNS Resolution", "TCP 3-Way SYN/ACK", "TLS Handshake Keys", "HTTP Request/Response", "TCP FIN Teardown"],
        "diagram_title": "Browser-to-Server HTTPS Connection Lifecycle",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 39,
        "learning_objectives": [
            "Calculate CIDR network ID, broadcast IP, and usable host count (2^(32-p) - 2) effortlessly.",
            "Contrast TCP reliability & congestion control against UDP low-latency datagrams.",
            "Explain DNS -> TCP -> TLS -> HTTP status codes (2xx, 3xx, 4xx, 5xx) cleanly."
        ],
        "concepts": [
            {
                "heading": "OSI Layers, Key Ports & CIDR Subnetting",
                "paragraphs": [
                    "In CIDR notation A.B.C.D/p, the first p bits define the Network Prefix and remaining h = 32 - p bits address hosts. All-zero host bits yield Network ID; all-ones yield Broadcast IP, leaving 2^h - 2 usable hosts.",
                    "TCP achieves reliable in-order byte delivery via Sequence/ACK numbers, Sliding Window Flow Control (rwnd), and Congestion Control (cwnd via Slow Start + AIMD), whereas UDP skips connection setup and retransmission for VoIP, DNS, and QUIC."
                ],
                "table": {
                    "headers": ["Protocol", "Port", "Transport", "Role"],
                    "rows": [
                        ["DNS", "53", "UDP (TCP >512B)", "Domain name to IP resolution"],
                        ["HTTP / HTTPS", "80 / 443", "TCP (HTTP/3 QUIC UDP)", "Web transport (TLS 1.3 encrypted on 443)"],
                        ["SSH", "22", "TCP", "Encrypted remote shell & SCP"],
                        ["SMTP / IMAP", "25 / 143", "TCP", "Email relay & mailbox retrieval"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Find usable host count and subnet mask for CIDR /26.", "solution": "Host bits = 32 - 26 = 6 -> Total IPs = 64 -> Usable = 64 - 2 = 62. Mask last octet = 256 - 64 = 192 -> 255.255.255.192.", "answer": "62 usable hosts; Mask 255.255.255.192"}
        ],
        "common_mistakes": [
            "Confusing Flow Control (protecting receiver buffer via rwnd) with Congestion Control (protecting network routers via cwnd)."
        ],
        "shortcuts_tips": [
            "HTTP 401 = Unauthenticated (missing/bad token); HTTP 403 = Authenticated but Forbidden by role permissions."
        ],
        "practice_questions": [
            {"question": "Usable IP addresses in an IPv4 /27 subnet:", "options": ["32", "30", "62", "14"], "answer": "30", "explanation": "2^(32-27) - 2 = 32 - 2 = 30 usable hosts."},
            {"question": "Which protocol resolves a known IPv4 address on a LAN into a MAC address?", "options": ["DNS", "DHCP", "ARP", "ICMP"], "answer": "ARP", "explanation": "Address Resolution Protocol broadcasts LAN-wide to map IP -> MAC."}
        ],
        "revision_summary": [
            "Usable hosts = 2^(32-prefix) - 2.",
            "TCP guarantees reliable ordered delivery; UDP favors low latency."
        ],
        "references": ["Kurose & Ross Computer Networking", "Testora Quiz Network Core - https://testoraquiz.com"]
    },
    {
        "slug": "cs_05_software_engineering_agile_testing",
        "title": "Software Engineering: SDLC Models, Agile/Scrum & Testing Pyramid",
        "category": "cs_it",
        "category_display": "Computer Science & IT",
        "subcategory": "Software Process",
        "exam_name": "Placements (Accenture, Capgemini, Cognizant, Deloitte) & UGC NET",
        "subject": "Software Engineering",
        "topic": "SDLC & Testing",
        "difficulty": "Beginner",
        "description": "Compare Waterfall, Spiral, and Agile Scrum ceremonies, master Black-Box/White-Box testing, Boundary Value Analysis, Cyclomatic Complexity, and Regression Suites.",
        "prerequisites": "Basic software project exposure.",
        "syllabus_weightage": "Frequently asked in Capgemini, Accenture, Deloitte, and QA interviews.",
        "diagram_nodes": ["Product Backlog", "Sprint Planning", "Daily 15m Standup", "CI Test & Review", "Sprint Retro"],
        "diagram_title": "Agile Scrum 2-Week Iteration Cycle",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 40,
        "learning_objectives": [
            "Choose correctly between Waterfall (stable specs), Spiral (high risk), and Agile (evolving feedback).",
            "Design Unit, Integration, E2E, Boundary Value, and Equivalence Partition test cases.",
            "Compute McCabe Cyclomatic Complexity V(G) = E - N + 2P cleanly."
        ],
        "concepts": [
            {
                "heading": "Testing Pyramid, Black/White-Box & Agile Ceremonies",
                "paragraphs": [
                    "Agile Scrum divides delivery into 1-to-4 week Sprints led by Product Owner (prioritizes backlog), Scrum Master (removes blockers), and Development Team. Testing follows the Pyramid: fast isolated Unit Tests at base, API Integration tests in middle, and slow brittle Browser E2E tests at the narrow apex.",
                    "Boundary Value Analysis targets edges (`min-1, min, min+1, max-1, max, max+1`) because off-by-one bugs cluster around range boundaries."
                ],
                "formulas": [
                    "McCabe Cyclomatic Complexity V(G) = Edges - Nodes + 2 = Number_of_Predicates + 1"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Compute Cyclomatic Complexity of a control flow graph with 12 edges, 9 nodes, single component (P=1).", "solution": "V(G) = 12 - 9 + 2*1 = 5 independent basis paths.", "answer": "5"}
        ],
        "common_mistakes": [
            "Confusing Verification ('Are we building the product right?' - static checks/unit tests) with Validation ('Are we building the RIGHT product?' - UAT)."
        ],
        "shortcuts_tips": [
            "Cyclomatic complexity directly tells the MINIMUM number of test cases needed for 100% branch coverage."
        ],
        "practice_questions": [
            {"question": "Testing performed to ensure newly merged code has NOT broken existing features is called:", "options": ["Smoke Testing", "Regression Testing", "Alpha Testing", "Mutation Testing"], "answer": "Regression Testing", "explanation": "Regression verification guards unaffected modules after changes."},
            {"question": "For input range 1..100, Boundary Value Analysis tests primarily around:", "options": ["50 only", "0, 1, 2, 99, 100, 101", "Random primes", "Negative infinity"], "answer": "0, 1, 2, 99, 100, 101", "explanation": "Off-by-one defects cluster at min/max edges."}
        ],
        "revision_summary": [
            "Verification = specs compliance; Validation = user needs.",
            "V(G) = E - N + 2."
        ],
        "references": ["Pressman Software Engineering", "Testora Quiz SE Notes - https://testoraquiz.com"]
    },
    {
        "slug": "cs_06_fullstack_web_react_rest",
        "title": "Web Development: REST APIs, React Rendering, JWT Auth & Performance",
        "category": "cs_it",
        "category_display": "Computer Science & IT",
        "subcategory": "Web Engineering",
        "exam_name": "Full-Stack Placements, MERN/Next.js & Startups",
        "subject": "Web Development",
        "topic": "React, REST & Auth",
        "difficulty": "Intermediate",
        "description": "Design idempotent RESTful endpoints, understand React Virtual DOM/Hooks (useEffect/useMemo), CORS preflight, JWT vs Cookie sessions, and Core Web Vitals.",
        "prerequisites": "HTML/CSS/JS fundamentals.",
        "syllabus_weightage": "Evaluated heavily in full-stack & project walkthrough interviews.",
        "diagram_nodes": ["Next.js UI Client", "Preflight CORS", "JWT Auth Guard", "Pydantic Validation", "SQLite/SQL DB"],
        "diagram_title": "Full-Stack Request Authorization Path",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "POPULAR",
        "badge_color": "blue",
        "display_order": 41,
        "learning_objectives": [
            "Explain idempotency across GET, PUT, DELETE vs non-idempotent POST.",
            "Avoid stale closure & infinite re-render traps in React `useEffect` dependency arrays.",
            "Compare stateless JWT headers cleanly against HttpOnly SameSite cookies."
        ],
        "concepts": [
            {
                "heading": "REST Semantics, CORS & Stateless JWT Security",
                "paragraphs": [
                    "HTTP GET, HEAD, PUT, and DELETE are idempotent: repeating an identical request multiple times produces the same server resource state. POST creates new resources on each invocation unless guarded by an idempotency key.",
                    "CORS is a BROWSER security enforcement (not a server firewall!): cross-origin calls with custom headers (like Authorization: Bearer) trigger an OPTIONS preflight asking the server for `Access-Control-Allow-Origin`."
                ],
                "table": {
                    "headers": ["HTTP Method", "Idempotent?", "Safe?", "Typical Status Codes"],
                    "rows": [
                        ["GET", "Yes", "Yes", "200 OK, 304 Not Modified, 404"],
                        ["POST", "No", "No", "201 Created, 400 Bad Request, 422"],
                        ["PUT", "Yes", "No", "200 OK, 204 No Content"],
                        ["DELETE", "Yes", "No", "200 OK, 204 No Content"]
                    ]
                }
            }
        ],
        "code_examples": [
            {
                "title": "Clean React Fetch Hook with AbortController Cleanup",
                "explanation": "Prevents race conditions and memory leaks when users switch tabs rapidly.",
                "code": "useEffect(() => {\n  const ctrl = new AbortController();\n  fetch('/api/v1/study-materials', { signal: ctrl.signal })\n    .then(r => r.json())\n    .then(setItems)\n    .catch(err => { if (err.name !== 'AbortError') setError(err.message); });\n  return () => ctrl.abort();\n}, [category]);",
                "complexity": "Eliminates stale-response overwrites cleanly."
            }
        ],
        "solved_examples": [
            {"problem": "Why MUST JWT secrets never live in `NEXT_PUBLIC_*` env variables?", "solution": "Next.js inlines every `NEXT_PUBLIC_` variable into public browser JS bundles—exposing any secret to anyone inspecting page sources.", "answer": "Client bundles are public; secrets must stay strictly server-side."}
        ],
        "common_mistakes": [
            "Treating JWT payloads as encrypted—standard JWT header.payload.signature is Base64URL-encoded plaintext signed against tampering, NOT encrypted!"
        ],
        "shortcuts_tips": [
            "Always return 401 when unauthenticated and 403 when authenticated lacks role/ownership permission."
        ],
        "practice_questions": [
            {"question": "Which HTTP method is BOTH Safe (read-only) and Idempotent?", "options": ["POST", "PUT", "GET", "PATCH"], "answer": "GET", "explanation": "GET neither mutates server state nor changes outcome on retries."},
            {"question": "Why does a JWT payload NOT hide sensitive user secrets by default?", "options": ["It uses MD5", "It is Base64URL-encoded, not encrypted", "Browsers strip headers", "TLS removes claims"], "answer": "It is Base64URL-encoded, not encrypted", "explanation": "Signed JWS guarantees integrity via HMAC/RSA signature, not confidentiality (use JWE or omit sensitive secrets)."}
        ],
        "revision_summary": [
            "JWT guarantees integrity via signature, not payload secrecy.",
            "Always clean up React effects (AbortController / timers)."
        ],
        "references": ["MDN HTTP & CORS Docs - https://developer.mozilla.org/", "Testora Quiz Web Notes - https://testoraquiz.com"]
    },
    {
        "slug": "cs_07_cloud_computing_aws_containers",
        "title": "Cloud Computing Fundamentals: IaaS/PaaS/SaaS, AWS Core, VPC & Containers",
        "category": "cs_it",
        "category_display": "Computer Science & IT",
        "subcategory": "Cloud & DevOps",
        "exam_name": "AWS Cloud Practitioner, Accenture, Cognizant & DevOps",
        "subject": "Cloud Computing",
        "topic": "AWS & Cloud Architecture",
        "difficulty": "Intermediate",
        "description": "Master Shared Responsibility Model, AWS EC2/S3/RDS/Lambda/IAM least privilege, VPC Public/Private subnets, Load Balancing vs Auto Scaling, and Docker container architecture.",
        "prerequisites": "Basic Linux and networking awareness.",
        "syllabus_weightage": "Frequently tested across cloud-track interviews and Cloud Practitioner prep.",
        "diagram_nodes": ["Route53 DNS", "HTTPS Load Balancer", "Auto-Scaled Containers", "Managed DB + Backups", "S3 Object Storage"],
        "diagram_title": "Production Cloud Multi-Tier Architecture",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "POPULAR",
        "badge_color": "purple",
        "display_order": 42,
        "learning_objectives": [
            "Distinguish AWS Shared Responsibility ('Security OF the cloud' vs 'Security IN the cloud').",
            "Choose Compute & Storage tiers cleanly (EC2 vs Lambda; S3 vs EBS vs EFS).",
            "Contrast Virtual Machines (Hypervisor + Full Guest OS) against Docker Containers (Shared Host Kernel)."
        ],
        "concepts": [
            {
                "heading": "Cloud Service Models & Core Infrastructure",
                "paragraphs": [
                    "IaaS (EC2/Compute Engine) grants VM/network control while user patches Guest OS; PaaS (App Engine/Elastic Beanstalk) manages OS/runtime so developers deploy code; SaaS (Testora Quiz / Gmail) handles entire application & backups.",
                    "Docker Containers share the host Linux kernel isolated via cgroups (CPU/RAM caps) and namespaces (PID/Net), booting in milliseconds vs minutes for full Hypervisor VMs."
                ],
                "table": {
                    "headers": ["Storage Type", "AWS Service", "Access Pattern", "Use Case"],
                    "rows": [
                        ["Object Storage", "Amazon S3", "HTTP/HTTPS API (11 9s durability)", "PDFs, static assets, DB backups"],
                        ["Block Storage", "Amazon EBS", "Single AZ attached virtual disk", "Database volumes & root disks"],
                        ["File Storage", "Amazon EFS", "Multi-AZ shared NFS filesystem", "Shared uploads across multiple servers"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "A startup needs event-driven thumbnail generation running 20 seconds/day. Choose EC2 always-on vs AWS Lambda.", "solution": "Serverless Lambda charges strictly per millisecond execution and scales to zero when idle.", "answer": "AWS Lambda"}
        ],
        "common_mistakes": [
            "Placing root credentials into app `.env` files instead of IAM Roles with Least-Privilege scoping."
        ],
        "shortcuts_tips": [
            "Security Group = Stateful instance firewall; Network ACL = Stateless subnet firewall."
        ],
        "practice_questions": [
            {"question": "Which storage provides S3-style 99.999999999% (11 9s) durability for static backups/media?", "options": ["EBS", "S3 Object Storage", "Instance Store Ephemeral", "Swap RAM"], "answer": "S3 Object Storage", "explanation": "S3 replicates objects across multiple Availability Zones automatically."},
            {"question": "Under the Cloud Shared Responsibility Model for EC2 (IaaS), who patches the Guest OS and manages firewall Security Groups?", "options": ["Cloud Provider only", "Customer", "ISP", "DNS Registrar"], "answer": "Customer", "explanation": "Provider secures physical hosts/hypervisor; customer secures OS, data, and IAM."}
        ],
        "revision_summary": [
            "S3 = Object (HTTP); EBS = Block (1 VM); EFS = Shared POSIX File.",
            "Security Groups are stateful; NACLs are stateless."
        ],
        "references": ["AWS Well-Architected Docs - https://docs.aws.amazon.com/", "Testora Quiz Cloud Notes - https://testoraquiz.com"]
    },
    {
        "slug": "cs_08_cybersecurity_owasp_crypto",
        "title": "Cybersecurity Fundamentals: Cryptography, OWASP Top 10 & Zero Trust",
        "category": "cs_it",
        "category_display": "Computer Science & IT",
        "subcategory": "Security Engineering",
        "exam_name": "Cybersecurity Tracks, Deloitte, IBM & Backend Roles",
        "subject": "Cybersecurity",
        "topic": "Cryptography & AppSec",
        "difficulty": "Intermediate",
        "description": "Learn CIA Triad, Symmetric AES vs Asymmetric RSA/ECDSA, bcrypt vs SHA-256 hashing, OWASP Top 10 defenses (SQLi, XSS, CSRF, IDOR, Path Traversal), and MFA.",
        "prerequisites": "Basic web & networking familiarity.",
        "syllabus_weightage": "High-value interview topic for Backend, IBM, Deloitte Cyber, and Cloud roles.",
        "diagram_nodes": ["CIA Triad", "TLS Public-Key Handshake", "Symmetric AES Session", "Parameterized SQL", "Ownership Check (IDOR)"],
        "diagram_title": "Defense-in-Depth Web Security Layers",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 43,
        "learning_objectives": [
            "Differentiate Encryption (reversible with key) vs Hashing (one-way integrity) vs Salted Password KDFs (bcrypt/Argon2).",
            "Prevent SQL Injection, XSS, CSRF, Path Traversal, and IDOR systematically.",
            "Design Zero-Trust authentication using short-lived tokens, RBAC, and ownership checks."
        ],
        "concepts": [
            {
                "heading": "Applied Cryptography & OWASP Mitigations",
                "paragraphs": [
                    "Fast hashes like SHA-256 verify file integrity cleanly, but MUST NEVER store passwords—GPUs compute billions of SHA-256 guesses/second! Passwords require deliberately slow memory-hard/cost-tuned salted hashes like bcrypt or Argon2id.",
                    "TLS uses Asymmetric encryption (RSA/ECDHE) solely during handshake to authenticate the server & agree on a shared secret, then switches to ultra-fast Symmetric AES-GCM for bulk payload encryption."
                ],
                "table": {
                    "headers": ["OWASP Vulnerability", "Attack Mechanism", "Mandatory Engineering Fix"],
                    "rows": [
                        ["SQL Injection (SQLi)", "Unsanitized user input mutates query AST", "Parameterized queries / ORM bindings strictly"],
                        ["Stored/Reflected XSS", "Malicious JS runs inside victim browser", "Context HTML escaping, CSP headers, HttpOnly cookies"],
                        ["IDOR / Broken AuthZ", "Swapping `?id=102` reads someone else's data", "Enforce `owner == current_user` server-side ALWAYS"],
                        ["Path Traversal", "Filename `../../etc/passwd` escapes dir", "Use `os.path.basename` + verify `Path.resolve().is_relative_to(BASE)`"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Why does verifying ONLY file `.pdf` extension fail against malicious uploads?", "solution": "Attackers rename executable scripts to `shell.pdf`; server MUST validate magic header bytes (`%PDF-`), enforce max byte cap, and generate a fresh UUID filename.", "answer": "Validate magic headers, size limits, and sanitize/UUID filename"}
        ],
        "common_mistakes": [
            "Using Base64 encoding as 'security' or hiding authorization checks solely in Frontend UI buttons."
        ],
        "shortcuts_tips": [
            "Remember Password Hashing vs Data Encryption: Passwords use salted slow one-way hash (bcrypt/Argon2), Credit Card/API tokens use authenticated symmetric encryption (AES-GCM)."
        ],
        "practice_questions": [
            {"question": "Most effective primary defense against SQL Injection:", "options": ["Removing spaces from input", "Parameterized / Prepared Statements", "Client-side JS validation", "Base64 encoding SQL"], "answer": "Parameterized / Prepared Statements", "explanation": "Prepared statements bind data strictly as values, never executable SQL grammar."},
            {"question": "Why is bcrypt preferred over SHA-256 for user password storage?", "options": ["bcrypt is reversible", "bcrypt has adaptive work factor + automatic per-user salt", "SHA-256 cannot hash strings", "bcrypt produces shorter URLs"], "answer": "bcrypt has adaptive work factor + automatic per-user salt", "explanation": "Built-in salt defeats rainbow tables and cost factor throttles brute-force cracking."}
        ],
        "revision_summary": [
            "Never build SQL strings via f-strings/concatenation.",
            "Always authorize object ownership server-side (prevent IDOR)."
        ],
        "references": ["OWASP Top 10 Documentation - https://owasp.org/", "Testora Quiz Security Notes - https://testoraquiz.com"]
    },
    {
        "slug": "cs_09_ai_machine_learning_foundations",
        "title": "Artificial Intelligence & Machine Learning: Supervised Models, Metrics & RAG",
        "category": "cs_it",
        "category_display": "Computer Science & IT",
        "subcategory": "AI & Data Science",
        "exam_name": "GATE DA, TCS Digital, Infosys AI & ML Interviews",
        "subject": "AI & Machine Learning",
        "topic": "ML & LLM Foundations",
        "difficulty": "Intermediate",
        "description": "Master Bias-Variance trade-off, Regression vs Tree Ensembles, Precision/Recall/F1/ROC-AUC on imbalanced data, Gradient Descent, Neural Networks, and RAG vector grounding.",
        "prerequisites": "Linear algebra matrices and probability.",
        "syllabus_weightage": "Fast-growing core subject across GATE DA and product engineering.",
        "diagram_nodes": ["Clean & Split Data", "Prevent Leakage", "Fit Baseline Model", "Tune Bias vs Variance", "Evaluate F1 / AUC"],
        "diagram_title": "Leak-Free Machine Learning Pipeline",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "NEW",
        "badge_color": "purple",
        "display_order": 44,
        "learning_objectives": [
            "Diagnose High Bias (Underfitting) vs High Variance (Overfitting) from Train/Validation error curves.",
            "Choose Precision, Recall, F1, or PR-AUC over Accuracy on skewed fraud/medical datasets.",
            "Explain Retrieval-Augmented Generation (RAG) chunking, embeddings, and hallucination reduction."
        ],
        "concepts": [
            {
                "heading": "Bias-Variance, Classification Metrics & Modern LLM RAG",
                "paragraphs": [
                    "If 99% of transactions are legitimate and 1% fraud, a dumb classifier always guessing 'legitimate' scores 99% Accuracy while missing 100% of fraud! Therefore imbalanced datasets rely on Precision = TP/(TP+FP), Recall = TP/(TP+FN), and their harmonic mean F1 = 2*P*R/(P+R).",
                    "Scaling/imputation parameters MUST be fitted strictly on X_train ONLY and applied to X_val/X_test cleanly to avoid Data Leakage."
                ],
                "formulas": [
                    "Precision = TP / (TP + FP);   Recall = TP / (TP + FN)",
                    "F1 Score = 2 * Precision * Recall / (Precision + Recall)"
                ],
                "table": {
                    "headers": ["Diagnosis", "Train Error", "Val Error", "Remedies"],
                    "rows": [
                        ["Underfitting (High Bias)", "High", "High", "Add features, reduce L2 regularization, richer model"],
                        ["Overfitting (High Variance)", "Very Low", "Much Higher", "More training data, Dropout/L2, Bagging (Random Forest)"],
                        ["RAG Grounding", "Hallucination risk", "Vector Top-K + Context", "Embed chunks + cite source passages cleanly"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Compute F1 score when Precision = 0.80 and Recall = 0.50.", "solution": "F1 = 2 * 0.80 * 0.50 / (0.80 + 0.50) = 0.80 / 1.30 = 0.615.", "answer": "0.615"}
        ],
        "common_mistakes": [
            "Fitting StandardScaler on the full dataset BEFORE train_test_split()—leaks test mean/std into training!"
        ],
        "shortcuts_tips": [
            "Random Forest (Bagging) cuts Variance; Gradient Boosting / XGBoost cuts Bias sequentially."
        ],
        "practice_questions": [
            {"question": "For cancer screening where missing a positive patient is far costlier than a follow-up retest, prioritize maximizing:", "options": ["Accuracy", "Recall (Sensitivity)", "Specificity only", "Training R2"], "answer": "Recall (Sensitivity)", "explanation": "High Recall minimizes False Negatives (missed disease cases)."},
            {"question": "Why does Random Forest reduce overfitting relative to one deep Decision Tree?", "options": ["Uses 1 feature globally", "Averages decorrelated trees across bootstrap samples + feature subsets", "Removes labels", "Drops validation sets"], "answer": "Averages decorrelated trees across bootstrap samples + feature subsets", "explanation": "Bagging + random feature subsampling cuts prediction variance dramatically."}
        ],
        "revision_summary": [
            "Fit scalers/imputers strictly on train fold only.",
            "Accuracy misleads on class imbalance; use F1 / PR-AUC."
        ],
        "references": ["scikit-learn User Guide - https://scikit-learn.org/", "Testora Quiz AI & ML Track - https://testoraquiz.com"]
    },
    {
        "slug": "cs_10_system_design_git_devops",
        "title": "System Design, Git Workflows & CI/CD DevOps Fundamentals",
        "category": "cs_it",
        "category_display": "Computer Science & IT",
        "subcategory": "Architecture & Tooling",
        "exam_name": "Product Companies, Accenture, IBM & Backend Interviews",
        "subject": "System Design & DevOps",
        "topic": "System Design, Git & CI/CD",
        "difficulty": "Intermediate",
        "description": "Design scalable architectures with Caching (Redis), Load Balancers, Rate Limiting, DB Sharding vs Replication, CAP Theorem, Git Branching/Rebase, and GitHub Actions CI/CD.",
        "prerequisites": "Backend API and database basics.",
        "syllabus_weightage": "Differentiating system-thinking topic in 7+ LPA product & digital interviews.",
        "diagram_nodes": ["CDN Edge Static", "Load Balancer", "Stateless API + Cache", "Primary Write DB", "Read Replicas & Queue"],
        "diagram_title": "Scalable Horizontal Web System Design",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 45,
        "learning_objectives": [
            "Apply Caching (Cache-Aside TTL), Read Replicas, and Async Message Queues to scale 10x.",
            "Explain CAP Theorem (CP vs AP during network partitions) cleanly.",
            "Use Git merge vs rebase, worktrees, and off-VPS Docker build CI/CD pipelines safely."
        ],
        "concepts": [
            {
                "heading": "Scalability Building Blocks, CAP & Git Discipline",
                "paragraphs": [
                    "Scale reads before writes: serve static bundles from CDN, add Redis Cache-Aside with TTL + Rate Limiting (`Token Bucket / Sliding Window`), then add Database Read Replicas. When writes bottleneck, partition (shard) tables horizontally or offload slow work onto message queues.",
                    "During a network Partition (P), distributed systems trade off Consistency (CP — every read reflects latest write, rejecting stale nodes) vs Availability (AP — every healthy node answers, potentially slightly stale)."
                ],
                "table": {
                    "headers": ["Component", "Solves Which Bottleneck", "Key Trade-Off"],
                    "rows": [
                        ["Redis Cache-Aside", "High read latency / DB CPU load", "Cache invalidation / stale TTL window"],
                        ["Read Replicas", "Read-heavy queries (90:10 ratio)", "Replication lag (eventual consistency)"],
                        ["Message Queue (RabbitMQ/Kafka)", "Traffic bursts / slow emails/PDFs", "Eventual async processing, idempotent consumers"],
                        ["Git Merge vs Rebase", "Integrate feature branch to main", "Merge preserves history; Rebase creates linear history (never rebase shared main!)"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "A quiz platform faces 5,000 simultaneous students starting an exam at 10:00 AM sharp. How do you prevent DB lockups?", "solution": "Cache read-only exam question payload in Redis/memory, use short atomic transactions only on answer submission, add unique constraints + row/atomic checks against double-submit, and enable WAL mode on SQLite or pooled Postgres connections.", "answer": "Read-cache static exam data + atomic submission locking + connection pooling"}
        ],
        "common_mistakes": [
            "Running `git reset --hard` or force-pushing shared branches without isolating a worktree or backing up state first."
        ],
        "shortcuts_tips": [
            "Always open System Design answers cleanly in 4 steps: Requirements + Scale math -> High-level API/DB -> Bottlenecks & Caching -> Reliability/Monitoring."
        ],
        "practice_questions": [
            {"question": "Under CAP Theorem, when a network partition happens between nodes, a distributed database must choose between:", "options": ["Consistency and Availability", "CPU and RAM", "SQL and HTTP", "Vertical and Horizontal"], "answer": "Consistency and Availability", "explanation": "Network partitions (P) happen in real networks, forcing either CP or AP behavior."},
            {"question": "Which Git command creates a clean second working directory on a separate branch without disturbing uncommitted files in your main folder?", "options": ["git reset --hard", "git worktree add", "git clean -fd", "git stash drop"], "answer": "git worktree add", "explanation": "Worktrees allow simultaneous isolated checkouts sharing the repository store safely."}
        ],
        "revision_summary": [
            "Cache hot reads; Queue async slow tasks; Enforce idempotency.",
            "Never force-push or rebase public shared branches."
        ],
        "references": ["Designing Data-Intensive Applications Concepts", "Pro Git Official Book - https://git-scm.com/book"]
    }
]
