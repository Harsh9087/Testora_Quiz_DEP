"""Deep Textbook Chapters, Memory Models, Asymptotic Proofs, Walkthroughs & Numericals
for Programming & Coding (10) and Computer Science & IT Core (10)."""

DEEP_PROG_CS = {
    "prog_01_c_pointers_memory_structs": {
        "concepts": [
            {
                "heading": "Virtual Address Space Layout, Stack Frames & Pointer Arithmetic",
                "theorems": [
                    {
                        "name": "Pointer Scaling Identity",
                        "statement": "For pointer p of type T*, adding integer k advances the physical address by k × sizeof(T) bytes, and array indexing arr[k] compiles identically to *(arr + k).",
                        "proof": "Because arr[k] is syntactic sugar for *(arr + k) = *(k + arr), commutative addition even permits k[arr] in standard C.",
                    }
                ],
                "paragraphs": [
                    "A compiled C process divides virtual memory into four regions: Text (read-only executable machine code), Data/BSS (global/static initialized and zero-initialized variables persisting for process lifetime), Heap (dynamic allocations via malloc/calloc/realloc managed downward-up), and Stack (LIFO local variables, return addresses, and saved registers growing high-to-low addresses).",
                    "Returning a pointer to a local automatic variable produces Undefined Behavior (Dangling Pointer) because its stack frame unwinds immediately upon return! Conversely, allocating on Heap without calling free() leaks memory until process exit, and dereferencing freed memory triggers Use-After-Free corruption.",
                ],
                "table": {
                    "headers": ["Concept", "Exact Semantics", "Common Bug / Trap"],
                    "rows": [
                        ["malloc(N) vs calloc(k, sz)", "malloc leaves garbage bytes; calloc zero-initializes", "Forgetting NULL check on OOM return"],
                        ["const int *p vs int *const p", "Pointer-to-const value vs Constant-pointer address", "Read declarations inside-out from identifier"],
                        ["Struct Padding / Alignment", "Members align to k·sizeof(member); struct size rounds to max align", "Ordering char-int-char wastes 6+ bytes vs int-char-char"],
                    ],
                },
            },
            {
                "heading": "Bitwise Manipulation Idioms, Function Pointers & Endianness",
                "paragraphs": [
                    "Low-level embedded and campus tests test bit-level mastery directly: checking power-of-2 with `(n > 0 && (n & (n - 1)) == 0)`, Brian Kernighan set-bit counting by clearing the lowest set bit repeatedly (`n &= (n - 1)`), and XOR swap without overflow (`a^=b; b^=a; a^=b` only when `&a != &b`!).",
                    "Endianness dictates multi-byte storage order: Little Endian (x86/ARM default) stores the Least Significant Byte (LSB) at the lowest memory address, while Big Endian (Network Byte Order) places MSB first.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Compute sizeof(struct S { char a; double b; char c; }) on 64-bit LP64.", "solution": "char a at offset 0 (1B) + 7B padding → double b at offset 8..15 (8B) → char c at offset 16 (1B) + 7B trailing padding (multiple of max align 8) = 24 bytes.", "answer": "24 bytes"},
            {"level": "Exam Standard", "problem": "Evaluate `int a[]={10,20,30,40}; int *p=a; printf(\"%d\", *p++ + ++*p);` trace pitfall.", "solution": "Evaluating two unsequenced side effects (`p++` and `*p`) on the same variable inside one expression invokes UNDEFINED BEHAVIOR in C99/C11!", "answer": "Undefined Behavior (never rely on argument eval order)"},
        ],
    },
    "prog_02_cpp_stl_competitive": {
        "concepts": [
            {
                "heading": "RAII, Move Semantics, Virtual Dispatch (vtable) & Iterator Invalidation",
                "paragraphs": [
                    "C++ Resource Acquisition Is Initialization (RAII) binds heap/lock/socket lifetime strictly to deterministic stack destructors, avoiding garbage-collection pauses while guaranteeing leak-free unwinding during exceptions. `std::unique_ptr` provides zero-overhead exclusive ownership (movable, non-copyable), while `std::shared_ptr` maintains an atomic reference control block.",
                    "Runtime polymorphism works via hidden `vptr` pointers inside objects referencing per-class `vtable` arrays. Always mark base-class destructors `virtual` whenever deleting derived instances through a base pointer (`Base* b = new Derived(); delete b;`); omitting `virtual` invokes UB and leaks Derived members!",
                ],
                "table": {
                    "headers": ["STL Container", "Underlying Structure", "Lookup / Insert Complexity & Trap"],
                    "rows": [
                        ["vector<T>", "Contiguous dynamic array", "O(1) random, O(1) amort push_back; reallocation invalidates ALL iterators!"],
                        ["map<K,V> / set<K>", "Red-Black Balanced BST", "O(log N) guaranteed; `mp[k]` silently inserts default V if key missing!"],
                        ["unordered_map<K,V>", "Open-bucket Hash Table", "O(1) avg, O(N) worst-case hash collision (use custom splitmix64 on CF)"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Find first element >= target using STL cleanly in sorted vector `v`.", "solution": "`auto it = std::lower_bound(v.begin(), v.end(), target);` Notice `std::lower_bound` returns first `>=`, while `std::upper_bound` returns first strictly `>`. Complexity: O(log N).", "answer": "std::lower_bound(v.begin(), v.end(), target)"},
        ],
    },
    "prog_03_python_problem_solving": {
        "concepts": [
            {
                "heading": "Python Data Model, Mutable Default Traps, GIL & Generator Memory Calculus",
                "paragraphs": [
                    "Every value in Python is a heap-allocated `PyObject` with reference count and type pointer. Lists hold dynamic arrays of object references, NOT contiguous unboxed values! Slicing (`a[:]`), shallow `list.copy()`, and `[[0]*3]*3` share inner references — replicating `[ [0]*3 ] * 3` points all 3 rows to the EXACT same inner list object!",
                    "Default function parameters (`def f(x, acc=[]):`) evaluate ONCE at `def` definition time, persisting state across calls! Generators (`yield`) suspend execution stack frames lazily in O(1) auxiliary space, powering streaming ETL and infinite sequences cleanly.",
                ],
                "table": {
                    "headers": ["Construct", "Behavior", "Production Fix"],
                    "rows": [
                        ["def add(v, buf=[]):", "Shared mutable list across all calls", "Use `buf=None` and initialize inside body"],
                        ["a is b vs a == b", "Identity (`id`) vs Value equality", "Always use `==` for values; `is None` for None"],
                        ["CPython GIL", "One bytecode thread active per process", "Use `asyncio`/`ThreadPool` for I/O; `multiprocessing` for CPU"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Predict output of `funcs = [lambda: i for i in range(3)]; [f() for f in funcs]`.", "solution": "Late-binding closure captures variable `i` by reference, not value at loop step! After loop finishes, `i == 2` for all lambdas → `[2, 2, 2]`. Fix with default arg: `lambda i=i: i`.", "answer": "[2, 2, 2]"},
        ],
    },
    "prog_04_java_core_collections": {
        "concepts": [
            {
                "heading": "JVM Memory Architecture, String Pool, HashMap Internal Buckets & Streams",
                "paragraphs": [
                    "Java compiles source into platform-independent bytecode executed by the JVM (JIT Hotspot tier compiles hot paths into native assembly). Runtime memory partitions into Metaspace (class metadata), Heap (Young Eden/Survivor spaces + Old Tenured Gen collected by G1/ZGC), and per-thread JVM Stacks.",
                    "String literals intern inside the String Constant Pool; comparing strings with `==` tests object reference identity (`new String(\"a\") == \"a\"` is `false`!), whereas `.equals()` checks character sequence equality. Inside `HashMap<K,V>` (Java 8+), hash collisions within a single bucket convert linked lists of length >= 8 into balanced Red-Black Trees (`O(log N)` worst-case bound) whenever table capacity >= 64!",
                ],
                "table": {
                    "headers": ["Contract / Keyword", "Rule", "Consequence if Violated"],
                    "rows": [
                        ["equals() & hashCode()", "Equal objects MUST return equal hashCode", "HashMap/HashSet lookups fail silently!"],
                        ["Fail-Fast Iterator", "Tracks modCount on ArrayList/HashMap", "ConcurrentModificationException on mid-loop remove"],
                        ["ConcurrentHashMap", "CAS + per-bucket synchronized lock (Java 8+)", "Thread-safe without global HashTable lock"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Why must HashMap keys be immutable (e.g., String, Integer)?", "solution": "Mutating a field used in `hashCode()` after insertion places the entry in an unreachable bucket on subsequent `get()`, leaking memory and failing lookup!", "answer": "Bucket hash mismatch causes lookup failure"},
        ],
    },
    "prog_05_javascript_es6_async": {
        "concepts": [
            {
                "heading": "JS Runtime Architecture: Call Stack, Microtask Queue, Macrotask Queue & Closures",
                "paragraphs": [
                    "JavaScript runs single-threaded inside the Call Stack, offloading timers (`setTimeout`), DOM events, and network I/O to Web APIs / libuv. Once the Call Stack clears, the Event Loop drains the ENTIRE Microtask Queue (`Promise.then`, `queueMicrotask`, `await` continuations) BEFORE popping even ONE task from the Macrotask Queue (`setTimeout`, `setInterval`, I/O callbacks)!",
                    "A Closure binds a function permanently to its lexical scope environment even after its outer function returns—enabling private encapsulated state, debouncing (`clearTimeout`), throttling, and React hooks.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Output order: `console.log(1); setTimeout(()=>console.log(2), 0); Promise.resolve().then(()=>console.log(3)); console.log(4);`", "solution": "Synchronous `1` and `4` run on Call Stack first → Microtask `3` drains BEFORE Macrotask `2`.", "answer": "1, 4, 3, 2"},
        ],
    },
    "prog_06_oop_solid_design": {
        "concepts": [
            {
                "heading": "SOLID Architecture Matrix & Core GoF Patterns (Strategy, Factory, Observer, Singleton)",
                "paragraphs": [
                    "Solid object-oriented systems favor Composition over Deep Inheritance (`has-a` delegates behavior dynamically at runtime instead of brittle subclass explosions). Each SOLID rule directly mitigates real coupling failures across growing codebases.",
                ],
                "table": {
                    "headers": ["Principle", "Formal Definition", "Violation Smell & Fix"],
                    "rows": [
                        ["S — Single Responsibility", "One reason/actor to change per class", "Split InvoicePersistence + InvoicePrinter from InvoiceCalc"],
                        ["O — Open/Closed", "Open for extension, closed for modification", "Use Strategy interface instead of editing huge `if/elif` chains"],
                        ["L — Liskov Substitution", "Subtypes substitutable without breaking invariants", "Square inheriting Rectangle violates independent width/height mutators"],
                        ["I — Interface Segregation", "Clients never forced onto unused methods", "Split Printer/Scanner rather than bloated Machine interface"],
                        ["D — Dependency Inversion", "Depend on abstractions, not concrete classes", "Inject `PaymentGateway` interface into CheckoutService"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Which pattern replaces an expanding `switch(paymentType)` block in checkout?", "solution": "Define `PaymentStrategy.pay(amount)` implementations (`RazorpayStrategy`, `WalletStrategy`) injected dynamically via Factory.", "answer": "Strategy + Factory Pattern"},
        ],
    },
    "prog_07_linear_ds_arrays_stacks_queues": {
        "concepts": [
            {
                "heading": "Sliding Window, Kadane's DP, Prefix Sums & Monotonic Stacks",
                "paragraphs": [
                    "Subarray problems split into two clear regimes: strictly non-negative elements allow Variable Two-Pointer / Sliding Window in O(N) time (`expand right, shrink left while sum > target`); negative elements break monotonicity, requiring Prefix Sum + HashMap (`prefix[j] - prefix[i] == k`) in O(N) time and O(N) space!",
                    "Monotonic Stacks track strictly increasing/decreasing candidates in O(N) amortized time (each element pushed once and popped at most once!), solving Next Greater Element, Stock Span, and Largest Rectangle in Histogram cleanly.",
                ],
                "formulas": [
                    "Kadane Max Subarray: cur = max(a[i], cur + a[i]); best = max(best, cur)",
                    "Slow-Fast Linked List Cycle Entry: reset slow=head on collision; advance both +1 until meeting",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Find subarrays summing to K when array contains negatives `[1, -1, 5, -2, 3], K=3`.", "solution": "Store `seen_prefix_count[0]=1`. Scan cumulative sums `pref` and add `seen_prefix_count[pref - K]` at each index in O(N) time.", "answer": "4 subarrays via Prefix-Sum HashMap"},
        ],
    },
    "prog_08_nonlinear_ds_trees_heaps_graphs": {
        "concepts": [
            {
                "heading": "Tree Traversals, BST Validation Bounds, Priority Queues & Graph Shortest Paths",
                "paragraphs": [
                    "BST validation CANNOT merely check `left.val < node.val < right.val` locally—every node in the entire right subtree must exceed ancestors! Pass min/max recursive bounds `(low, high)` down top-to-bottom in O(N).",
                    "Graph traversal divides cleanly: Unweighted Shortest Path → BFS O(V + E); Positive-Weighted Shortest Path → Dijkstra with Min-Heap O((V + E) log V); Negative Edges / Cycle Check → Bellman-Ford O(V·E); All-Pairs Small V → Floyd-Warshall O(V³); Topological Ordering → Kahn's In-Degree BFS (detects directed cycles if processed < V).",
                ],
                "table": {
                    "headers": ["Graph Algorithm", "Data Structure", "Exact Time Complexity & Constraint"],
                    "rows": [
                        ["BFS / DFS", "Queue / Recursion Stack", "O(V + E); unweighted shortest paths / components"],
                        ["Dijkstra", "Binary Min-Heap", "O((V + E) log V); FAILS on negative edge weights!"],
                        ["Kruskal MST", "Sorted Edges + DSU", "O(E log E); Union by Rank + Path Compression O(alpha(N))"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Why does building a Binary Heap bottom-up (`heapify`) run in O(N) rather than O(N log N)?", "solution": "N/2 leaves sit at height 0 (0 swaps), N/4 at height 1, etc. Sum_{h=0}^{log N} (N / 2^{h+1})·h converges strictly to O(N)!", "answer": "O(N) via geometric series convergence"},
        ],
    },
    "prog_09_searching_sorting_recursion_backtracking": {
        "concepts": [
            {
                "heading": "Binary Search on Answer Space, Sorting Stability & Backtracking Pruning",
                "theorems": [
                    {
                        "name": "Comparison Sorting Lower Bound",
                        "statement": "Any comparison-based sorting algorithm requires Omega(N log N) comparisons in the worst case.",
                        "proof": "A decision tree of h comparisons has <= 2^h leaves, which must cover all N! permutations: 2^h >= N! ⇒ h >= log₂(N!) = Theta(N log N).",
                    }
                ],
                "paragraphs": [
                    "Binary Search applies not just to sorted arrays, but to ANY monotonic predicate `P(x)` ('can workers finish within x days?', 'can K cows sit at >= x separation?'). Pinpoint feasible range `[lo, hi]`, check `can_achieve(mid)` greedily in O(N), yielding total complexity O(N log(Range)).",
                    "Merge Sort guarantees O(N log N) worst-case stability (useful for external/linked-list sorting), whereas Quicksort offers cache-friendly in-place O(N log N) average performance (degrading to O(N²) only under poor pivot choice on already-sorted input).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Find inversion count in an array efficiently.", "solution": "Augment Merge Sort merge step: whenever `right[j] < left[i]`, add `(mid - i + 1)` inversions in O(N log N) total time.", "answer": "O(N log N) via augmented Merge Sort"},
        ],
    },
    "prog_10_dp_greedy_interview": {
        "concepts": [
            {
                "heading": "Greedy Exchange Arguments vs DP Optimal Substructure & State Compression",
                "paragraphs": [
                    "Greedy succeeds ONLY when Greedy Choice Property + Optimal Substructure hold simultaneously (Activity Selection sorted by EARLIEST finish time, Huffman Coding, Fractional Knapsack sorted by value/weight). Whenever greedy fails counter-examples (like 0/1 Knapsack or Coin Change `{1, 3, 4}` summing to `6`), switch immediately to Dynamic Programming!",
                    "Optimize 2D DP memory (`dp[i][w]`) down to 1D `dp[w]` cleanly: for **0/1 Knapsack** (each item usable at most once) iterate capacity `w` BACKWARDS (`W -> wt[i]`); for **Unbounded Knapsack** (unlimited reuse) iterate `w` FORWARDS (`wt[i] -> W`)!",
                ],
                "formulas": [
                    "LCS Transition: s1[i]==s2[j] -> 1 + dp[i-1][j-1]; else max(dp[i-1][j], dp[i][j-1])",
                    "LIS Length: Patience Sorting binary search tail array achieves O(N log N)",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Challenge", "problem": "Contrast Coin Change `{1,3,4}` for target `6`: Greedy vs DP.", "solution": "Greedy picks largest coin 4 first → 4 + 1 + 1 = 3 coins. DP discovers 3 + 3 = 2 coins!", "answer": "DP optimal = 2 coins (3 + 3); Greedy fails at 3 coins"},
        ],
    },
    "cs_01_dbms_normalization_acid": {
        "concepts": [
            {
                "heading": "Armstrong's Axioms, Canonical Cover & Lossless Decomposition Verification",
                "theorems": [
                    {
                        "name": "Lossless Join Binary Decomposition Test",
                        "statement": "Decomposing R into R₁ and R₂ is lossless iff (R₁ ∩ R₂) → R₁ OR (R₁ ∩ R₂) → R₂ holds in F+.",
                        "proof": "Equivalently, the common join columns R₁ ∩ R₂ must form a superkey for at least one decomposed fragment to avoid spurious tuple cross-products.",
                    }
                ],
                "paragraphs": [
                    "Computing a Minimal (Canonical) Cover transforms messy FD sets into compact non-redundant dependencies: (1) split composite RHS (`A → BC` becomes `A → B, A → C`), (2) drop extraneous LHS attributes whenever closure without them still derives the RHS, and (3) eliminate redundant FDs derivable from remaining FDs.",
                    "3NF Bernstein Synthesis ALWAYS achieves both Lossless Join AND Dependency Preservation simultaneously (by creating one relation per canonical FD and adding a candidate key table if absent), whereas BCNF removes ALL redundancy at the occasional cost of losing dependency preservation (`AB→C, C→B` has no BCNF split preserving `AB→C`).",
                ],
            },
            {
                "heading": "Conflict Serializability, Strict 2PL & Isolation Matrix",
                "paragraphs": [
                    "Test Conflict Serializability by drawing a Precedence Graph: add directed edge T_i → T_j whenever T_i executes Read/Write on item X BEFORE T_j executes a conflicting operation (at least one Write) on X. A schedule is conflict-serializable iff its precedence graph is acyclic (DAG)! Strict 2PL holds ALL Exclusive (X) write locks until transaction COMMIT/ABORT, eliminating Cascading Rollbacks completely.",
                ],
                "table": {
                    "headers": ["SQL Isolation Level", "Dirty Read", "Non-Repeatable Read", "Phantom Read"],
                    "rows": [
                        ["Read Uncommitted", "Possible", "Possible", "Possible"],
                        ["Read Committed (PG Default)", "Prevented", "Possible", "Possible"],
                        ["Repeatable Read (MySQL InnoDB)", "Prevented", "Prevented", "Prevented via Gap Locks"],
                        ["Serializable", "Prevented", "Prevented", "Prevented"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Check whether R(A,B,C) with AB→C and C→B decomposes losslessly into R₁(A,C) and R₂(B,C) in BCNF.", "solution": "R₁ ∩ R₂ = {C}. Check C+ = {B, C}, so C → BC covers R₂ cleanly → Lossless! Keys in R₁={C,A}, R₂={C} satisfy BCNF, though FD AB→C spans across tables (not dep-preserving).", "answer": "Lossless BCNF decomposition; AB->C not dependency-preserving"},
        ],
    },
    "cs_02_sql_joins_window_indexing": {
        "concepts": [
            {
                "heading": "B+ Tree Mechanics, Composite Leftmost Indexes & Query Plan Anti-Patterns",
                "paragraphs": [
                    "Databases index tables predominantly using Balanced B+ Trees: internal routing nodes store keys ONLY (maximizing fanout 100–500 per 8KB disk page so billion-row tables resolve in 3–4 disk seeks!), while ALL data pointers and doubly-linked leaf chains reside strictly at leaf level, accelerating `BETWEEN` range scans effortlessly.",
                    "Composite indexes `(col_a, col_b, col_c)` obey the Leftmost Prefix Rule: queries filtering `(col_a)` or `(col_a, col_b)` hit the index cleanly, whereas filtering `(col_b)` alone triggers a slow Full Table Scan! Similarly, wrapping indexed columns in functions (`WHERE YEAR(created_at) = 2026` or `LOWER(email)`) blinds the query optimizer; rewrite as range bounds (`created_at >= '2026-01-01' AND created_at < '2027-01-01'`).",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Compare `LEFT JOIN` with `WHERE right.status='active'` vs `ON ... AND right.status='active'`.", "solution": "Filtering `right` inside `WHERE` turns `LEFT JOIN` silently into `INNER JOIN` because NULL right rows fail `NULL = 'active'`! Keep right-table filters inside `ON` to preserve unmatched left rows.", "answer": "Keep right-side filter in ON clause to preserve outer rows"},
        ],
    },
    "cs_03_operating_systems_scheduling_deadlocks": {
        "concepts": [
            {
                "heading": "CPU Scheduling Quantitative Metrics, Banker's Safety & Page Fault Calculus",
                "theorems": [
                    {
                        "name": "Effective Memory Access Time (EMAT)",
                        "statement": "EMAT = h·(c + m) + (1 - h)·(c + 2m) without page fault; with page fault probability p and fault service S: EAT = (1 - p)·m + p·S.",
                        "proof": "A TLB hit rate h pays TLB lookup c plus 1 RAM access m; a TLB miss pays c plus page-table walk m plus final data fetch m.",
                    }
                ],
                "paragraphs": [
                    "In CPU scheduling: Turnaround Time (TAT) = Completion - Arrival; Waiting Time (WT) = TAT - Burst. Shortest Remaining Time First (preemptive SJF) provably minimizes average waiting time, while Round Robin prevents starvation by capping response latency via Time Quantum `q`.",
                    "Deadlock arises iff ALL four Coffman conditions hold simultaneously: Mutual Exclusion, Hold & Wait, No Preemption, and Circular Wait. Breaking just ONE (e.g., ordering lock IDs monotonically breaks Circular Wait!) prevents deadlocks deterministically. Notice Belady's Anomaly (more frames causing MORE page faults) occurs only in FIFO—NEVER in LRU or Optimal stack algorithms!",
                ],
                "table": {
                    "headers": ["Page Replacement Policy", "Belady Anomaly Safe?", "Implementation Cost"],
                    "rows": [
                        ["Optimal (Belady MIN)", "Yes (theoretical best)", "Requires future oracle"],
                        ["LRU (Least Recently Used)", "Yes (stack property)", "Doubly-linked list + HashMap / Counter"],
                        ["FIFO / Second-Chance Clock", "FIFO vulnerable; Clock safe-ish", "Minimal pointer overhead (Linux kernel)"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "In a 32-bit virtual address space with 4 KB pages (2^12 bytes) and 4-byte PTEs, compute single-level Page Table size per process.", "solution": "Number of pages = 2^32 / 2^12 = 2^20 entries (1 Million). Size = 2^20 × 4 bytes = 4 MB per process.", "answer": "4 MB"},
        ],
    },
    "cs_04_computer_networks_tcpip_tls": {
        "concepts": [
            {
                "heading": "CIDR Subnetting Calculus, TCP Congestion (AIMD) & TLS 1.3 Handshake",
                "paragraphs": [
                    "Under CIDR `/n`, the first `n` bits identify the Network Prefix and `(32 - n)` bits remain for Host IDs—providing `2^(32 - n) - 2` usable hosts (excluding all-zeros Network ID and all-ones Directed Broadcast Address). Splitting a `/24` network into 4 equal subnets borrows `2` bits → `/26` masks (`255.255.255.192`) of 64 addresses (62 hosts each).",
                    "TCP prevents network collapse via Additive Increase Multiplicative Decrease (AIMD): Slow Start doubles `cwnd` exponentially each RTT up to `ssthresh`; Congestion Avoidance grows `cwnd += 1` linearly per RTT; 3 Duplicate ACKs trigger Fast Retransmit halving `cwnd`, whereas Timeout resets `ssthresh = cwnd/2, cwnd = 1 MSS`!",
                ],
                "formulas": [
                    "Link Utilization U (Stop & Wait) = T_tx / (T_tx + 2·T_prop) = 1 / (1 + 2a), where a = T_prop / T_tx",
                    "DNS uses UDP port 53 (TCP if >512B/zone transfer); HTTPS uses TCP 443; SSH TCP 22",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Find usable host IP range for `192.168.10.75/28`.", "solution": "`/28` leaves 4 host bits → block size 16. Block containing .75 is 64..79. Network=.64, Broadcast=.79, Usable=.65 to .78 (14 hosts).", "answer": "192.168.10.65 – 192.168.10.78 (14 usable hosts)"},
        ],
    },
    "cs_05_software_engineering_agile_testing": {
        "concepts": [
            {
                "heading": "Cyclomatic Complexity McCabe Bounds, Testing Pyramid & Risk Trade-Offs",
                "paragraphs": [
                    "McCabe Cyclomatic Complexity `V(G) = E - N + 2P` (or `Predicate Nodes + 1` for a single function) establishes the exact minimum number of linearly independent control-flow paths required for 100% branch testing coverage.",
                    "A healthy Testing Pyramid concentrates 70%+ fast deterministic Unit Tests (mocking external I/O cleanly), ~20% Integration Tests (real DB/API serialization), and <=10% slower E2E browser journeys—inverting into an 'Ice Cream Cone' breaks CI speed and reliability.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "A flow graph has 12 nodes, 15 edges, 1 connected component. Compute Cyclomatic Complexity.", "solution": "V(G) = E - N + 2 = 15 - 12 + 2 = 5 independent basis paths.", "answer": "5"},
        ],
    },
    "cs_06_fullstack_web_react_rest": {
        "concepts": [
            {
                "heading": "React Reconciliation Fiber, REST Idempotency, CORS & JWT Security Boundaries",
                "paragraphs": [
                    "REST methods classify strictly by Safety and Idempotency: `GET/HEAD` are safe and idempotent; `PUT/DELETE` are idempotent (repeating identical PUT updates state identically); `POST` is NEITHER safe NOR idempotent unless protected by an `Idempotency-Key` header!",
                    "Browser CORS enforcement blocks cross-origin JavaScript responses lacking matching `Access-Control-Allow-Origin` headers, triggering `OPTIONS` preflight checks whenever non-simple headers (`Authorization: Bearer ...`, `Content-Type: application/json`) are sent. Never store long-lived refresh tokens in XSS-accessible `localStorage` where `HttpOnly; Secure; SameSite=Lax` cookies belong!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Why does using array index `key={idx}` break React dynamic lists on prepend/delete?", "solution": "Fiber matches components across renders by `key`! Inserting at index 0 shifts every item's index, causing React to mismatch old DOM/input state onto wrong items.", "answer": "Use stable unique domain IDs (`item.id`) as React keys"},
        ],
    },
    "cs_07_cloud_computing_aws_containers": {
        "concepts": [
            {
                "heading": "VPC Public/Private Subnets, Shared Responsibility & Docker Image Layering",
                "paragraphs": [
                    "Inside AWS VPC: Public Subnets attach a Route Table targeting an Internet Gateway (`0.0.0.0/0 -> igw-...`) for load balancers, while Databases and Application Workers belong strictly in Private Subnets reaching outbound updates solely through a NAT Gateway.",
                    "Docker images build UnionFS read-only layers sequentially from Dockerfile instructions—placing volatile source code (`COPY . .`) AFTER `COPY requirements.txt` + `pip install` maximizes layer cache reuse across CI builds!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Foundation", "problem": "Distinguish AWS Security Group vs Network ACL.", "solution": "Security Groups are stateful (return traffic auto-allowed) at ENI/Instance level supporting Allow rules only; NACLs are stateless at Subnet level evaluating explicit Allow & Deny rules in number order.", "answer": "SG = Stateful ENI-level; NACL = Stateless Subnet-level"},
        ],
    },
    "cs_08_cybersecurity_owasp_crypto": {
        "concepts": [
            {
                "heading": "OWASP Top-10 Exploits & Symmetric vs Asymmetric + Password Hashing",
                "paragraphs": [
                    "Symmetric encryption (`AES-256-GCM`) encrypts bulk payloads rapidly with shared keys; Asymmetric cryptography (`RSA / ECDHE`) exchanges session keys and authenticates digital signatures (`Sign with Private Key, Verify with Public Key`).",
                    "NEVER store user passwords encrypted or hashed with fast hashes (`MD5/SHA-256`)—GPUs crack billions/sec! Use purposefully slow memory-hard adaptive KDFs (`Argon2id` or `bcrypt`) with per-user unique cryptographic salts.",
                ],
                "table": {
                    "headers": ["OWASP Vulnerability", "Attack Mechanism", "Engineering Remediation"],
                    "rows": [
                        ["SQL Injection (A03)", "Concatenated user SQL alters AST", "Strictly use Parameterized / Prepared Statements"],
                        ["Broken Access Control (A01)", "IDOR modifying `?id=42` accesses peer row", "Enforce `row.owner_id == current_user.id` server-side"],
                        ["XSS (A03)", "Malicious `<script>` executes in victim browser", "Context-aware escaping + CSP + HttpOnly cookies"],
                    ],
                },
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "How is a Digital Signature created & verified?", "solution": "Sender hashes message `H(m)` and encrypts digest with SENDER'S PRIVATE KEY; receiver decrypts with SENDER'S PUBLIC KEY and compares `H(m)` — proving authenticity & non-repudiation.", "answer": "Sign with Sender Private Key; Verify with Sender Public Key"},
        ],
    },
    "cs_09_ai_machine_learning_foundations": {
        "concepts": [
            {
                "heading": "Bias–Variance Decomposition, Precision–Recall ROC & Production RAG Pipelines",
                "paragraphs": [
                    "Generalization error decomposes into `Bias² + Variance + Irreducible Noise`: Underfitting displays high training AND high validation error (fix with richer features or lower regularization); Overfitting exhibits tiny training error alongside high validation error (fix via more data, L2 Ridge/L1 Lasso regularization, Dropout, or shallower trees).",
                    "In imbalanced classification (1% fraud detection), Accuracy of 99% is meaningless—optimize `PR-AUC` and `F1 = 2·P·R / (P + R)`! Retrieval-Augmented Generation (RAG) mitigates LLM hallucination by chunking domain corpora into dense vector embeddings, running hybrid BM25 + Cosine retrieval, and grounding generation strictly inside retrieved citations.",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "A classifier detects 80 frauds correctly out of 100 true frauds and flags 20 legitimate txns as fraud. Compute Precision & Recall.", "solution": "TP=80, FN=20, FP=20. Precision = TP/(TP+FP) = 80/100 = 0.80. Recall = TP/(TP+FN) = 80/100 = 0.80.", "answer": "Precision = 0.80, Recall = 0.80, F1 = 0.80"},
        ],
    },
    "cs_10_system_design_git_devops": {
        "concepts": [
            {
                "heading": "CAP Theorem Trade-Offs, Consistent Hashing & Zero-Downtime CI/CD",
                "paragraphs": [
                    "Brewer's CAP Theorem forces distributed stores experiencing a Network Partition (`P`, unavoidable in multi-node WAN/LAN clusters) to pick either Linearizable Consistency (`CP` — e.g., banking ledgers, Zookeeper/etcd, rejecting writes on split) OR High Availability (`AP` — e.g., Cassandra/DNS/Dynamo, returning stale reads).",
                    "Consistent Hashing maps both servers and keys onto a `[0, 2^32 - 1]` ring with `K` Virtual Nodes per physical server so adding/removing a node remaps only `O(K_keys / N_nodes)` keys instead of invalidating 100% of cached entries!",
                ],
            },
        ],
        "solved_examples": [
            {"level": "Exam Standard", "problem": "Why does `git merge --ff-only` protect shared `main` while `git rebase` risks rewriting published history?", "solution": "`rebase` generates brand-new commit SHA hashes; force-pushing rebased commits onto shared branches desynchronizes peers' trees.", "answer": "Rebase local feature branches ONLY; merge/PR cleanly onto shared main"},
        ],
    },
}
