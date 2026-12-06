"""Programming & Coding Study Notes (10 Complete Modules)."""

NOTES = [
    {
        "slug": "prog_01_c_pointers_memory_structs",
        "title": "Programming in C: Pointers, Dynamic Memory, Strings & Structures",
        "category": "programming_coding",
        "category_display": "Programming & Coding",
        "subcategory": "C Programming",
        "exam_name": "TCS NQT, GATE CS, Infosys & Systems Interviews",
        "subject": "Programming & Coding",
        "topic": "C Pointers & Memory",
        "difficulty": "Intermediate",
        "description": "Deep dive into C pointer arithmetic, call-by-reference, stack vs heap (malloc/calloc/free), dangling pointers, structs vs unions, and output-prediction MCQs.",
        "prerequisites": "Basic loops, arrays, and C syntax.",
        "syllabus_weightage": "Heavily tested in TCS, Capgemini pseudocode, HCL, Zoho, and GATE CS.",
        "diagram_nodes": ["Code / Text", "Initialized Data", "BSS Static Zero", "Heap (malloc/free)", "Stack (Frames)"],
        "diagram_title": "C Program Process Memory Layout",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "CORE",
        "badge_color": "blue",
        "display_order": 26,
        "learning_objectives": [
            "Trace double pointers (**p), array decay, and scaled pointer arithmetic (+1 steps sizeof(*p)).",
            "Prevent memory leaks, buffer overflows, and dangling/wild pointer bugs.",
            "Compare struct padding alignment cleanly against memory-shared unions."
        ],
        "concepts": [
            {
                "heading": "Pointer Arithmetic & Array Decay Rules",
                "paragraphs": [
                    "A pointer stores a virtual memory address. Adding integer k to pointer ptr advances it by k * sizeof(*ptr) bytes—not k single bytes! When an integer array arr[5] passes into a function, it decays to int * pointing to &arr[0], so sizeof(arr) inside the callee reports pointer size (4 or 8 bytes) rather than array size.",
                    "Precedence trips many output questions: *p++ dereferences current address THEN advances pointer p, whereas (*p)++ increments the integer value stored at *p."
                ],
                "formulas": [
                    "arr[i] is syntactic sugar for *(arr + i) == i[arr]",
                    "malloc(n * sizeof(T)) uninitialized heap; calloc(n, sizeof(T)) zero-initialized heap"
                ],
                "table": {
                    "headers": ["Feature", "struct", "union"],
                    "rows": [
                        ["Memory Allocation", "Separate offset per member (+ padding)", "All members share max member size"],
                        ["Active Fields", "All members accessible concurrently", "Only last-written member holds valid state"],
                        ["Use Case", "Records / Linked list nodes", "Variant tags / Protocol packet overlays"]
                    ]
                }
            },
            {
                "heading": "Storage Classes & Undefined Behavior Pitfalls",
                "paragraphs": [
                    "C defines four primary storage durations: auto (stack local, garbage initial), register (CPU hint), static (persistent across calls, zero-initialized in BSS/Data, internal linkage if file-scope), and extern (global declaration without allocation)."
                ]
            }
        ],
        "code_examples": [
            {
                "title": "Safe Dynamic Array Allocation & Pointer Swap in C",
                "explanation": "Demonstrates calloc allocation, boundary checking, void-safe swap, and explicit free + NULL nullification to eliminate dangling pointers.",
                "code": "#include <stdio.h>\n#include <stdlib.h>\n\nvoid swap_int(int *a, int *b) {\n    int tmp = *a;\n    *a = *b;\n    *b = tmp;\n}\n\nint main(void) {\n    int n = 4;\n    int *arr = (int *)calloc(n, sizeof(int));\n    if (!arr) return 1;\n    for (int i = 0; i < n; ++i) arr[i] = (i + 1) * 10;\n    swap_int(&arr[0], &arr[n - 1]);\n    printf(\"First=%d Last=%d\\n\", *arr, *(arr + n - 1));\n    free(arr);\n    arr = NULL;\n    return 0;\n}",
                "complexity": "Time: O(n), Heap Space: O(n), Zero leaks or dangling pointer references."
            }
        ],
        "solved_examples": [
            {"problem": "If int arr[] = {10, 20, 30, 40}; int *p = arr; printf(\"%d\", *p++); what prints and where does p point?", "solution": "Postfix ++ binds to pointer p AFTER yielding original value of p for dereference: prints 10, and p now points to arr[1] (20).", "answer": "Prints 10; p points to 20"},
            {"problem": "Calculate sizeof(union U { char c; int x; double d; }) on 64-bit platform.", "solution": "Union size equals largest member aligned to strictest requirement: max(1, 4, 8) = 8 bytes.", "answer": "8 bytes"}
        ],
        "common_mistakes": [
            "Returning address of a local stack array from a function (dangling pointer UB).",
            "Forgetting +1 byte for '\\0' NUL terminator when calling malloc(strlen(s))."
        ],
        "shortcuts_tips": [
            "Read complex C declarations inside-out starting from identifier name (Right-Left spiral rule)."
        ],
        "practice_questions": [
            {"question": "Which standard C function allocates memory initialized to all zeros?", "options": ["malloc", "calloc", "realloc", "alloc"], "answer": "calloc", "explanation": "calloc(num, size) zeroes every byte in allocated block."},
            {"question": "Value of 2[arr] if int arr[] = {5, 10, 15, 20}?", "options": ["10", "15", "Compile Error", "20"], "answer": "15", "explanation": "2[arr] = *(2 + arr) = arr[2] = 15."},
            {"question": "Default initial value of an uninitialized local 'static int x;' inside a C function is:", "options": ["Garbage", "0", "-1", "Undefined"], "answer": "0", "explanation": "Static storage variables default to zero automatically."}
        ],
        "revision_summary": [
            "Pointer + k steps by k * sizeof(*ptr).",
            "Always match malloc/calloc with free() and set pointer = NULL."
        ],
        "references": ["ISO/IEC 9899 C Language Standard Reference", "Testora Quiz Programming Notes - https://testoraquiz.com"]
    },
    {
        "slug": "prog_02_cpp_stl_competitive",
        "title": "C++ Programming & STL: Vectors, Maps, Sets, Iterators & Competitive Tricks",
        "category": "programming_coding",
        "category_display": "Programming & Coding",
        "subcategory": "C++ & STL",
        "exam_name": "TCS Digital, Amazon, Zoho, Infosys SP & GATE",
        "subject": "Programming & Coding",
        "topic": "C++ & STL",
        "difficulty": "Intermediate",
        "description": "Leverage modern C++ references, smart pointers, vector/deque/priority_queue, map vs unordered_map hash performance, lower_bound/upper_bound binary search, and custom comparators.",
        "prerequisites": "C/C++ syntax, pointers, and basic Big-O complexity.",
        "syllabus_weightage": "Top preferred language in coding rounds at TCS Digital, Amazon, Microsoft, and Zoho.",
        "diagram_nodes": ["Choose Container", "Vector / Map / PQ", "Sort O(N log N)", "lower_bound O(log N)", "Fast I/O"],
        "diagram_title": "C++ STL Selection Architecture",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "POPULAR",
        "badge_color": "blue",
        "display_order": 27,
        "learning_objectives": [
            "Pick optimal STL container (vector, set, unordered_map, priority_queue) by Big-O guarantee.",
            "Apply lower_bound, upper_bound, sort with lambda comparators cleanly.",
            "Avoid iterator invalidation and unordered_map O(N^2) hash-collision TLE traps."
        ],
        "concepts": [
            {
                "heading": "STL Container Complexity & Ordered vs Hash Trade-Offs",
                "paragraphs": [
                    "std::map and std::set back onto balanced Red-Black Trees guaranteeing worst-case O(log N) lookup in sorted order. std::unordered_map averages O(1) via hashing but degrades to O(N) under adversarial hash collisions unless guarded with custom splitmix64 hash.",
                    "std::priority_queue defaults to a max-heap; pass std::greater<T> as third template parameter for a min-heap (essential for Dijkstra & K-smallest problems)."
                ],
                "table": {
                    "headers": ["Container", "Underlying Structure", "Insert / Lookup / Delete", "Ordered?"],
                    "rows": [
                        ["vector<T>", "Contiguous dynamic array", "O(1) amort push_back / O(1) index", "Index order"],
                        ["set<T> / map<K,V>", "Red-Black Binary Search Tree", "O(log N) guaranteed", "Sorted keys"],
                        ["unordered_map<K,V>", "Hash Table + Buckets", "O(1) avg / O(N) worst", "No"],
                        ["priority_queue<T>", "Binary Max Heap over vector", "O(log N) push/pop, O(1) top", "Max on top"]
                    ]
                }
            }
        ],
        "code_examples": [
            {
                "title": "Two-Sum + Min-Heap Frequency Pattern in C++17",
                "explanation": "Uses fast I/O, custom lambda sorting, and lower_bound binary search.",
                "code": "#include <bits/stdc++.h>\nusing namespace std;\n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n    vector<int> nums = {9, 2, 7, 4, 2};\n    sort(nums.begin(), nums.end());\n    auto it = lower_bound(nums.begin(), nums.end(), 4);\n    cout << \"First >= 4 at index: \" << (it - nums.begin()) << \"\\n\";\n    priority_queue<int, vector<int>, greater<int>> minHeap(nums.begin(), nums.end());\n    cout << \"Min element: \" << minHeap.top() << \"\\n\";\n    return 0;\n}",
                "complexity": "Sorting O(N log N), lower_bound O(log N), Heapify O(N)."
            }
        ],
        "solved_examples": [
            {"problem": "What is the difference between lower_bound(v, x) and upper_bound(v, x)?", "solution": "lower_bound returns iterator to first element >= x; upper_bound returns first element strictly > x. Frequency of x = upper_bound - lower_bound.", "answer": "Frequency of x = upper_bound - lower_bound"}
        ],
        "common_mistakes": [
            "Passing large std::vector by value inside recursion (copies O(N) every frame -> always pass const vector<int>&)."
        ],
        "shortcuts_tips": [
            "Always put ios::sync_with_stdio(false); cin.tie(nullptr); when reading >10^5 integers."
        ],
        "practice_questions": [
            {"question": "Worst-case time complexity of std::map::find(key) for N keys is:", "options": ["O(1)", "O(log N)", "O(N)", "O(N log N)"], "answer": "O(log N)", "explanation": "Red-black tree keeps height balanced at <= 2 log2(N+1)."},
            {"question": "Which header initializes priority_queue<int, vector<int>, greater<int>> to pop smallest element first?", "options": ["Max-Heap", "Min-Heap", "Deque", "Stack"], "answer": "Min-Heap", "explanation": "std::greater reverses default less<int> ordering so minimum rises to top()."}
        ],
        "revision_summary": [
            "Pass vectors/strings by const reference (&).",
            "lower_bound = >= x; upper_bound = > x."
        ],
        "references": ["cppreference.com C++ Standard Library Reference", "Testora Quiz C++ Track - https://testoraquiz.com"]
    },
    {
        "slug": "prog_03_python_problem_solving",
        "title": "Python Programming: Data Model, Comprehensions, Generators & Interview Patterns",
        "category": "programming_coding",
        "category_display": "Programming & Coding",
        "subcategory": "Python",
        "exam_name": "Placements, Backend/AI Interviews & GATE DA",
        "subject": "Programming & Coding",
        "topic": "Python Programming",
        "difficulty": "Beginner",
        "description": "Master Python mutable vs immutable traps, list/dict comprehensions, collections (Counter, defaultdict, deque), decorators, generators (yield), and interview coding idioms.",
        "prerequisites": "Basic Python loops and functions.",
        "syllabus_weightage": "Top rapid-coding & Data Science/AI language across startups, Infosys, and GATE DA.",
        "diagram_nodes": ["Built-in Collections", "Dict / Set Hashing O(1)", "Generators (O(1) Mem)", "Decorators & Closures", "Pythonic Clean Code"],
        "diagram_title": "Python Interview Engineering Stack",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 28,
        "learning_objectives": [
            "Prevent Python's mutable default argument bug (def f(x=[]):) cleanly.",
            "Choose collections.deque (O(1) popleft) instead of list.pop(0) (O(N)).",
            "Write memory-constant streaming pipelines using generator functions (yield)."
        ],
        "concepts": [
            {
                "heading": "Mutability, Hashing & High-Performance Collections",
                "paragraphs": [
                    "In Python, integers, floats, strings, tuples (containing immutables), and frozensets are immutable and hashable (usable as dict keys or set elements). Lists, dicts, and sets are mutable and unhashable.",
                    "Default arguments evaluate ONCE at function definition time (def add(v, bucket=[]): mutates shared state across calls!). Always default to None and initialize inside."
                ],
                "table": {
                    "headers": ["Type / Module", "Internal Mechanism", "Key Complexity Note"],
                    "rows": [
                        ["list", "Dynamic array of object pointers", "append/pop() O(1); pop(0)/insert(0,x) O(N)"],
                        ["collections.deque", "Doubly linked blocks", "appendleft/popleft() O(1) strictly"],
                        ["dict / set", "Open-addressing hash table", "Average O(1) membership ('x in set' vs list O(N))"],
                        ["Generator (yield)", "Lazy state-machine iterator", "O(1) extra memory even for 10M items"]
                    ]
                }
            }
        ],
        "code_examples": [
            {
                "title": "Frequency Anagram Grouping & Lazy Fibonacci Generator",
                "explanation": "Combines defaultdict(list) with sorted tuple signatures and lazy yield.",
                "code": "from collections import defaultdict, Counter\n\ndef group_anagrams(words: list[str]) -> list[list[str]]:\n    groups = defaultdict(list)\n    for w in words:\n        groups[tuple(sorted(w))].append(w)\n    return list(groups.values())\n\ndef fib_stream(limit: int):\n    a, b = 0, 1\n    for _ in range(limit):\n        yield a\n        a, b = b, a + b\n\nprint(group_anagrams([\"eat\", \"tea\", \"tan\", \"ate\", \"nat\"]))\nprint(list(fib_stream(6)))",
                "complexity": "group_anagrams Time: O(N * K log K); fib_stream Extra Space: O(1)."
            }
        ],
        "solved_examples": [
            {"problem": "What outputs: a = [1, 2]; b = a; b += [3]; print(a)?", "solution": "In-place += mutates list object in memory shared by both references a and b.", "answer": "[1, 2, 3]"}
        ],
        "common_mistakes": [
            "Using 'x in my_list' inside a loop (O(N^2)) instead of converting my_list to a set first (O(N)).",
            "Writing [[0]*3]*3 which creates 3 references to the SAME inner row!"
        ],
        "shortcuts_tips": [
            "Always build 2D DP grids using [[0]*cols for _ in range(rows)]."
        ],
        "practice_questions": [
            {"question": "Time complexity of `list.pop(0)` in Python for a list of size N is:", "options": ["O(1)", "O(log N)", "O(N)", "O(N log N)"], "answer": "O(N)", "explanation": "Remaining N-1 pointers must shift left by 1 slot."},
            {"question": "What does `[[0]*2]*3` do when `m[0][0] = 5`?", "options": ["Sets only row 0 col 0", "Sets col 0 across all 3 rows to 5", "Raises TypeError", "Copies rows"], "answer": "Sets col 0 across all 3 rows to 5", "explanation": "*3 repeats shallow reference to the identical inner list object."}
        ],
        "revision_summary": [
            "Use None for mutable default params.",
            "Use set/dict for O(1) lookups and deque for BFS queues."
        ],
        "references": ["Official Python 3 Documentation - https://docs.python.org/3/", "Testora Quiz Python Track - https://testoraquiz.com"]
    },
    {
        "slug": "prog_04_java_core_collections",
        "title": "Java Core & Collections Framework: JVM, Generics, HashMap & Streams",
        "category": "programming_coding",
        "category_display": "Programming & Coding",
        "subcategory": "Java Engineering",
        "exam_name": "Placements (TCS, Cognizant, Accenture, Infosys) & Backend",
        "subject": "Programming & Coding",
        "topic": "Java & Collections",
        "difficulty": "Intermediate",
        "description": "Master JVM Heap/Stack architecture, String Pool immutability, equals()/hashCode() contract, ArrayList vs LinkedList, HashMap Java 8 treeification, and Java 8 Streams.",
        "prerequisites": "Basic Java OOP syntax.",
        "syllabus_weightage": "Primary enterprise interview stack across Cognizant GenC, Accenture, Infosys, and Deloitte.",
        "diagram_nodes": ["Source .java", "javac Bytecode", "JVM ClassLoader", "Heap / Metaspace / Stack", "JIT Native"],
        "diagram_title": "Java Compilation & JVM Memory Architecture",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "POPULAR",
        "badge_color": "blue",
        "display_order": 29,
        "learning_objectives": [
            "Explain String literal pool vs heap new String() reference equality (== vs .equals()).",
            "Respect the equals()/hashCode() contract inside HashMap & HashSet.",
            "Understand Java 8 HashMap bucket transition from LinkedList to Red-Black Tree at threshold 8."
        ],
        "concepts": [
            {
                "heading": "JVM Internals, String Immutability & HashMap Architecture",
                "paragraphs": [
                    "Java Strings are immutable for security, thread safety, String Pool deduplication, and cached hashCode values. Calling == compares object memory references, while .equals() checks character content.",
                    "In Java 8+, HashMap stores colliding keys as a linked list up to bucket threshold 8 (if table >= 64), automatically treeifying into a balanced Red-Black tree so worst-case bucket scan improves from O(N) to O(log N)."
                ],
                "table": {
                    "headers": ["Collection", "Ordering & Nulls", "Thread Safe?", "Complexity"],
                    "rows": [
                        ["ArrayList", "Insertion order, allows nulls", "No", "O(1) get, O(1) amort add"],
                        ["HashMap", "Unordered, 1 null key allowed", "No (use ConcurrentHashMap)", "O(1) avg get/put"],
                        ["TreeMap", "Sorted by Comparable/Comparator, no null key", "No", "O(log N) get/put"],
                        ["HashSet", "Backed by HashMap internally", "No", "O(1) avg add/contains"]
                    ]
                }
            }
        ],
        "code_examples": [
            {
                "title": "Java 8+ Frequency Counting & Custom Comparator Sorting",
                "explanation": "Uses Map.merge() and Comparator.comparing() cleanly.",
                "code": "import java.util.*;\n\npublic class WordRank {\n    public static void main(String[] args) {\n        List<String> words = Arrays.asList(\"tcs\", \"java\", \"tcs\", \"api\");\n        Map<String, Integer> freq = new HashMap<>();\n        for (String w : words) freq.merge(w, 1, Integer::sum);\n        words.stream()\n             .distinct()\n             .sorted(Comparator.comparingInt(freq::get).reversed())\n             .forEach(w -> System.out.println(w + \" -> \" + freq.get(w)));\n    }\n}",
                "complexity": "O(N log N) sorting distinct tokens."
            }
        ],
        "solved_examples": [
            {"problem": "What outputs: String a = \"hi\"; String b = new String(\"hi\"); System.out.println((a == b) + \" \" + a.equals(b));", "solution": "'a' lives in String Pool; 'b' allocates a distinct Heap object -> a==b is false, while a.equals(b) compares contents -> true.", "answer": "false true"}
        ],
        "common_mistakes": [
            "Overriding equals() on a custom class used as HashMap key WITHOUT overriding hashCode()—causes lookup misses!"
        ],
        "shortcuts_tips": [
            "Remember equals-hashCode law: equal objects MUST produce identical hashCodes; identical hashCodes do NOT guarantee equality (collision)."
        ],
        "practice_questions": [
            {"question": "When two unequal keys in Java 8 HashMap share an index and bucket count reaches 8 (with capacity >= 64), the bucket turns into a:", "options": ["Doubly Linked List", "Red-Black Tree", "B+ Tree", "Priority Queue"], "answer": "Red-Black Tree", "explanation": "Java 8 introduced TREEIFY_THRESHOLD = 8 to cap worst-case bucket lookup to O(log N)."},
            {"question": "Which keyword prevents a Java class from being subclassed?", "options": ["static", "final", "abstract", "volatile"], "answer": "final", "explanation": "Marking a class final disallows inheritance (e.g., java.lang.String)."}
        ],
        "revision_summary": [
            "Use .equals() for value equality and always override hashCode() alongside equals().",
            "Prefer StringBuilder inside loops rather than String concatenation (+)."
        ],
        "references": ["Oracle Java SE Documentation - https://docs.oracle.com/en/java/", "Testora Quiz Java Notes - https://testoraquiz.com"]
    },
    {
        "slug": "prog_05_javascript_es6_async",
        "title": "JavaScript ES6+ Internals: Event Loop, Closures, Promises & Async/Await",
        "category": "programming_coding",
        "category_display": "Programming & Coding",
        "subcategory": "JavaScript & Frontend",
        "exam_name": "Web Developer & Full-Stack Interviews",
        "subject": "Programming & Coding",
        "topic": "JavaScript & Async",
        "difficulty": "Intermediate",
        "description": "Understand Call Stack, Web APIs, Microtask Queue (Promises) vs Macrotask Queue (setTimeout), lexical closures, hoisting (var/let/const TDZ), this binding, and debouncing.",
        "prerequisites": "Basic HTML/JS syntax.",
        "syllabus_weightage": "Core round 1/2 topic in Frontend, MERN, Next.js, and Accenture Full-Stack hiring.",
        "diagram_nodes": ["Call Stack Empty", "Drain Microtasks (Promise)", "Run 1 Macrotask (Timer)", "Render UI Frame", "Loop Continues"],
        "diagram_title": "JavaScript Event Loop Execution Order",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 30,
        "learning_objectives": [
            "Predict exact console output order across sync code, Promise.then(), and setTimeout(0).",
            "Explain var hoisting vs let/const Temporal Dead Zone (TDZ) and lexical scope closures.",
            "Implement debounce, throttle, and Promise.allSettled safely."
        ],
        "concepts": [
            {
                "heading": "Event Loop: Microtasks Strictly Beat Macrotasks",
                "paragraphs": [
                    "JavaScript executes single-threaded via a Call Stack. Synchronous calls finish completely first; next, the Event Loop drains the ENTIRE Microtask Queue (Promise .then/await continuations, queueMicrotask) BEFORE dequeuing a single Macrotask (setTimeout, setInterval, I/O).",
                    "Arrow functions do NOT possess their own 'this' or 'arguments'; they capture 'this' lexically from the enclosing function."
                ],
                "table": {
                    "headers": ["Declaration", "Scope", "Hoisting Behavior", "Reassignable?"],
                    "rows": [
                        ["var", "Function scoped", "Hoisted & initialized to undefined", "Yes"],
                        ["let", "Block scoped", "Hoisted in TDZ (ReferenceError before init)", "Yes"],
                        ["const", "Block scoped", "Hoisted in TDZ", "Binding fixed (object props mutable)"]
                    ]
                }
            }
        ],
        "code_examples": [
            {
                "title": "Event Loop Microtask Order & Closure Debounce Utility",
                "explanation": "Shows async output ordering and practical search-input debounce closure.",
                "code": "console.log('1 Sync');\nsetTimeout(() => console.log('4 Macrotask'), 0);\nPromise.resolve().then(() => console.log('3 Microtask'));\nconsole.log('2 Sync');\n\nfunction debounce(fn, delayMs) {\n  let timer;\n  return (...args) => {\n    clearTimeout(timer);\n    timer = setTimeout(() => fn(...args), delayMs);\n  };\n}",
                "complexity": "Output strictly prints: 1 Sync -> 2 Sync -> 3 Microtask -> 4 Macrotask."
            }
        ],
        "solved_examples": [
            {"problem": "What happens if `for (var i = 0; i < 3; i++) setTimeout(() => console.log(i), 0);` runs?", "solution": "'var' shares a single function-scoped binding; by the time callbacks run after loop ends, i === 3. Prints 3, 3, 3. Using 'let' creates per-iteration block binding printing 0, 1, 2.", "answer": "var prints 3,3,3; let prints 0,1,2"}
        ],
        "common_mistakes": [
            "Using Promise.all when one rejected API call shouldn't discard other successful results (use Promise.allSettled instead)."
        ],
        "shortcuts_tips": [
            "Trace async JS puzzles in 3 passes: Sync Call Stack -> ALL Microtasks -> One Macrotask."
        ],
        "practice_questions": [
            {"question": "Which queue executes FIRST once the synchronous call stack empties?", "options": ["setTimeout callback queue", "Microtask queue (Promise callbacks)", "setInterval queue", "DOM animation frame"], "answer": "Microtask queue (Promise callbacks)", "explanation": "Event loop drains all microtasks completely before next macrotask."},
            {"question": "Accessing a `let` variable inside its block before declaration throws:", "options": ["undefined", "null", "ReferenceError (TDZ)", "TypeError"], "answer": "ReferenceError (TDZ)", "explanation": "Variables in the Temporal Dead Zone throw ReferenceError if read before initialization."}
        ],
        "revision_summary": [
            "Sync -> Microtasks -> Macrotask.",
            "Closures retain reference to outer lexical variables even after outer return."
        ],
        "references": ["MDN Web Docs JavaScript Guide - https://developer.mozilla.org/", "Testora Quiz Web Notes - https://testoraquiz.com"]
    },
    {
        "slug": "prog_06_oop_solid_design",
        "title": "Object-Oriented Programming (OOP) & SOLID Design Principles",
        "category": "programming_coding",
        "category_display": "Programming & Coding",
        "subcategory": "Software Architecture",
        "exam_name": "All Tech Interviews, Accenture, Zoho & System Design",
        "subject": "Programming & Coding",
        "topic": "OOP & SOLID",
        "difficulty": "Intermediate",
        "description": "Master the 4 OOP pillars (Encapsulation, Abstraction, Inheritance, Polymorphism), static vs runtime dispatch, composition vs inheritance, and all 5 SOLID principles with real code.",
        "prerequisites": "Familiarity with classes in Python/Java/C++.",
        "syllabus_weightage": "Top technical HR/F2F interview question across every software company.",
        "diagram_nodes": ["Single Responsibility", "Open/Closed", "Liskov Substitution", "Interface Segregation", "Dependency Inversion"],
        "diagram_title": "The 5 SOLID Engineering Principles",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 31,
        "learning_objectives": [
            "Explain compile-time overloading vs runtime method overriding (virtual/vtable dispatch).",
            "Favor composition over deep fragile inheritance hierarchies.",
            "Apply all 5 SOLID principles cleanly to decouple payments/notifications/storage code."
        ],
        "concepts": [
            {
                "heading": "The Four Pillars & SOLID Breakdown",
                "paragraphs": [
                    "Encapsulation bundles state with methods while restricting direct field corruption via visibility modifiers/properties. Abstraction exposes WHAT an interface does while hiding HOW it executes internally. Polymorphism enables one interface to dispatch behavior dynamically based on runtime object type.",
                    "Favor Composition ('has-a') over Inheritance ('is-a') whenever behavior varies orthogonally, preventing the fragile base class problem."
                ],
                "table": {
                    "headers": ["SOLID Letter", "Principle Name", "Core Rule"],
                    "rows": [
                        ["S", "Single Responsibility", "A class should have one reason to change (e.g., InvoiceCalc != InvoicePrinter)"],
                        ["O", "Open / Closed", "Open for extension via interfaces/plugins, closed to editing tested core logic"],
                        ["L", "Liskov Substitution", "Subclass must honor parent behavioral contract without throwing surprises"],
                        ["I", "Interface Segregation", "Small focused client interfaces instead of fat monolithic interfaces"],
                        ["D", "Dependency Inversion", "High-level logic depends on abstractions (PaymentGateway), not concrete Razorpay class"]
                    ]
                }
            }
        ],
        "code_examples": [
            {
                "title": "Dependency Inversion & Open/Closed Strategy Pattern (Python)",
                "explanation": "Adding UPI/Stripe requires creating one new class without altering CheckoutService.",
                "code": "from abc import ABC, abstractmethod\n\nclass PaymentProcessor(ABC):\n    @abstractmethod\n    def pay(self, amount: int) -> bool: ...\n\nclass RazorpayProcessor(PaymentProcessor):\n    def pay(self, amount: int) -> bool:\n        return amount > 0\n\nclass CheckoutService:\n    def __init__(self, gateway: PaymentProcessor):\n        self.gateway = gateway\n    def process(self, amount: int) -> bool:\n        return self.gateway.pay(amount)",
                "complexity": "Decouples business checkout logic from specific SDKs."
            }
        ],
        "solved_examples": [
            {"problem": "Can private methods be overridden in Java/C++ OOP?", "solution": "No, private methods are bound statically at compile time and hidden from subclasses; declaring the same signature in a subclass creates an unrelated method.", "answer": "No (compile-time hiding, not runtime overriding)"}
        ],
        "common_mistakes": [
            "Confusing Abstraction (designing minimal public contracts) with Encapsulation (access control / data hiding)."
        ],
        "shortcuts_tips": [
            "Always prepare one concrete real-world example of Method Overriding + Dependency Inversion from your own project."
        ],
        "practice_questions": [
            {"question": "Runtime polymorphism in OOP is typically implemented through:", "options": ["Method Overloading", "Method Overriding (Dynamic Dispatch)", "Constructor Chaining", "Static Methods"], "answer": "Method Overriding (Dynamic Dispatch)", "explanation": "Concrete object type at runtime determines overridden method via vtable."},
            {"question": "Splitting one giant Worker interface into Workable and Feedable so robots aren't forced to implement eat() demonstrates:", "options": ["Single Responsibility", "Interface Segregation", "Liskov Substitution", "Open/Closed"], "answer": "Interface Segregation", "explanation": "Clients should not depend on methods they do not use."}
        ],
        "revision_summary": [
            "Overloading = Compile-time same name diff params; Overriding = Runtime same signature in subclass.",
            "SOLID = Single Resp, Open/Closed, Liskov, Interface Segregation, Dependency Inversion."
        ],
        "references": ["Testora Quiz OOP & Design Architecture - https://testoraquiz.com"]
    },
    {
        "slug": "prog_07_linear_ds_arrays_stacks_queues",
        "title": "Data Structures I: Arrays, Sliding Window, Linked Lists, Stacks & Queues",
        "category": "programming_coding",
        "category_display": "Programming & Coding",
        "subcategory": "Data Structures",
        "exam_name": "Coding Rounds (Amazon, Zoho, TCS Digital, GATE)",
        "subject": "Programming & Coding",
        "topic": "Arrays, Linked Lists, Stacks & Queues",
        "difficulty": "Intermediate",
        "description": "Solve 80% of linear coding rounds cleanly using Two Pointers, Sliding Window, Prefix Sums, Kadane's Max Subarray, Floyd Cycle Detection, and Monotonic Stacks.",
        "prerequisites": "Arrays, pointers/references, Big-O basics.",
        "syllabus_weightage": "Core 50%+ of all SDE-1 coding interviews.",
        "diagram_nodes": ["Two Pointers", "Sliding Window", "Prefix / Kadane", "Fast & Slow Pointers", "Monotonic Stack"],
        "diagram_title": "Linear Coding Pattern Playbook",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "HOT",
        "badge_color": "amber",
        "display_order": 32,
        "learning_objectives": [
            "Reduce O(N^2) subarray/pair problems to O(N) via Sliding Window & Prefix HashMaps.",
            "Reverse linked lists in-place and detect/locate cycles in O(1) space using Floyd's Tortoise-Hare.",
            "Solve Next Greater Element and Largest Histogram cleanly in O(N) with a Monotonic Stack."
        ],
        "concepts": [
            {
                "heading": "Linear Algorithmic Patterns & Complexity Cheat Sheet",
                "paragraphs": [
                    "Whenever a subarray problem has ALL non-negative numbers and asks for longest/shortest window meeting a sum target, expand Right pointer and shrink Left pointer cleanly in O(N). If negative numbers exist, switch to PrefixSum HashMap storing earliest index of (prefix_sum - target).",
                    "For Linked Lists, a dummy sentinel head node eliminates empty/head-deletion edge-case bugs completely!"
                ],
                "table": {
                    "headers": ["Pattern", "Time & Space", "Canonical Problems"],
                    "rows": [
                        ["Kadane's Algorithm", "O(N) / O(1)", "Maximum Subarray Sum"],
                        ["Prefix Sum + HashMap", "O(N) / O(N)", "Subarray Sum Equals K (with negatives)"],
                        ["Floyd Tortoise-Hare", "O(N) / O(1)", "Middle Node, Cycle Detection & Entry"],
                        ["Monotonic Decreasing Stack", "O(N) / O(N)", "Next Greater Element, Daily Temperatures"]
                    ]
                }
            }
        ],
        "code_examples": [
            {
                "title": "Kadane Max Subarray + Next Greater Element (Monotonic Stack)",
                "explanation": "Classic O(N) solutions frequently asked verbatim in coding tests.",
                "code": "def max_subarray(nums: list[int]) -> int:\n    best = cur = nums[0]\n    for x in nums[1:]:\n        cur = max(x, cur + x)\n        best = max(best, cur)\n    return best\n\ndef next_greater(arr: list[int]) -> list[int]:\n    res = [-1] * len(arr)\n    stack = []  # stores indices\n    for i, val in enumerate(arr):\n        while stack and arr[stack[-1]] < val:\n            res[stack.pop()] = val\n        stack.append(i)\n    return res",
                "complexity": "Time: O(N) each index pushed & popped at most once; Space: O(N)."
            }
        ],
        "solved_examples": [
            {"problem": "Convert infix `A + B * C` to postfix using operator precedence stack.", "solution": "`*` binds tighter than `+` -> `B C *`, then `+` -> `A B C * +`.", "answer": "A B C * +"}
        ],
        "common_mistakes": [
            "Using Two-Pointer sliding window directly on arrays containing negative numbers (fails monotonicity of shrinking!)."
        ],
        "shortcuts_tips": [
            "Circular queue of capacity K with array indices uses `(rear + 1) % K` and tracks count or leaves 1 empty sentinel slot."
        ],
        "practice_questions": [
            {"question": "Best worst-case time to insert at head of a Singly Linked List (given head pointer):", "options": ["O(1)", "O(log N)", "O(N)", "O(N^2)"], "answer": "O(1)", "explanation": "newNode->next = head; head = newNode; executes in constant time."},
            {"question": "Minimum queues needed to implement a Stack:", "options": ["1 (or 2)", "3", "4", "Impossible"], "answer": "1 (or 2)", "explanation": "Even 1 queue works by rotating N-1 elements on push/pop, or 2 queues cleanly."},
            {"question": "Postfix form of `(A + B) * (C - D)` is:", "options": ["AB+CD-*", "AB+CD*-", "ABC+D-*", "AB*CD+-"], "answer": "AB+CD-*", "explanation": "Evaluate groups AB+ and CD-, then multiply."}
        ],
        "revision_summary": [
            "Two-Pointer requires sorted/monotonic window property.",
            "Sentinel dummy head makes Linked List mutations bug-free."
        ],
        "references": ["Testora Quiz DSA Mastery - https://testoraquiz.com"]
    },
    {
        "slug": "prog_08_nonlinear_ds_trees_heaps_graphs",
        "title": "Data Structures II: Binary Trees, BST, Heaps, Tries & Graphs (BFS/DFS/Dijkstra)",
        "category": "programming_coding",
        "category_display": "Programming & Coding",
        "subcategory": "Trees & Graphs",
        "exam_name": "Amazon, Microsoft, Google, GATE CS & Infosys SP",
        "subject": "Programming & Coding",
        "topic": "Trees, Heaps & Graphs",
        "difficulty": "Hard",
        "description": "Master Pre/In/Postorder traversals, Level Order BFS, BST validation & LCA, Heapify O(N), Topological Sort (Kahn's), Disjoint Set Union (DSU), and Dijkstra shortest paths.",
        "prerequisites": "Recursion, queues, and adjacency lists.",
        "syllabus_weightage": "Essential for 2nd/3rd technical interviews and GATE CS.",
        "diagram_nodes": ["Tree Traversals", "BST Validation", "Priority Heap O(log N)", "BFS Shortest Unweighted", "Dijkstra / Topo Sort"],
        "diagram_title": "Non-Linear Graph & Tree Toolkit",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "PREMIUM",
        "badge_color": "purple",
        "display_order": 33,
        "learning_objectives": [
            "Pass (low, high) range bounds recursively to validate a BST cleanly (never just local child comparison!).",
            "Select BFS (unweighted shortest path), DFS (cycles/components), Kahn's BFS (DAG ordering), or Dijkstra (non-negative weights).",
            "Implement Union-Find (DSU) with path compression + union by rank in near-O(1) amortized time."
        ],
        "concepts": [
            {
                "heading": "Trees, Heaps & Graph Shortest Path Matrix",
                "paragraphs": [
                    "Inorder traversal of a valid Binary Search Tree yields elements in strictly ascending sorted order. To validate a BST, every node must obey strict interval bounds inherited from ALL ancestors—simply verifying left < root < right fails if a deeper node breaks its grandparent bound!",
                    "Building a Binary Heap bottom-up via Floyd's sift-down takes O(N) linear time—NOT O(N log N)—because half the nodes sit at leaves needing zero swaps."
                ],
                "table": {
                    "headers": ["Graph Algorithm", "Graph Requirement", "Time Complexity"],
                    "rows": [
                        ["BFS (Queue)", "Unweighted shortest path / Level order", "O(V + E)"],
                        ["DFS (Recursion/Stack)", "Cycle detection, Topological sort, SCC", "O(V + E)"],
                        ["Dijkstra (Min-Heap)", "Non-negative edge weights ONLY", "O((V + E) log V)"],
                        ["Bellman-Ford", "Handles negative edges / detects neg cycles", "O(V * E)"]
                    ]
                }
            }
        ],
        "code_examples": [
            {
                "title": "BST Validation + Topological Sort (Kahn's BFS) in Python",
                "explanation": "Detects DAG cycles automatically if popped count < V.",
                "code": "from collections import deque\n\ndef is_valid_bst(node, low=float('-inf'), high=float('inf')):\n    if not node:\n        return True\n    if not (low < node.val < high):\n        return False\n    return is_valid_bst(node.left, low, node.val) and is_valid_bst(node.right, node.val, high)\n\ndef topo_sort(n: int, edges: list[tuple[int, int]]) -> list[int]:\n    adj = [[] for _ in range(n)]\n    indeg = [0] * n\n    for u, v in edges:\n        adj[u].append(v); indeg[v] += 1\n    q = deque(i for i in range(n) if indeg[i] == 0)\n    order = []\n    while q:\n        u = q.popleft(); order.append(u)\n        for v in adj[u]:\n            indeg[v] -= 1\n            if indeg[v] == 0: q.append(v)\n    return order if len(order) == n else []",
                "complexity": "Topological Sort: O(V + E) Time & Space."
            }
        ],
        "solved_examples": [
            {"problem": "Why does Dijkstra fail on negative edge weights?", "solution": "Dijkstra greedily finalizes the closest unvisited vertex assuming distance never shrinks later via another branch; negative edges break that invariant.", "answer": "Greedy shortest-distance invariant fails with negative edges."}
        ],
        "common_mistakes": [
            "Using greedy Dijkstra on negative-weight edges instead of Bellman-Ford.",
            "Checking only node.left.val < node.val < node.right.val for BST validation."
        ],
        "shortcuts_tips": [
            "For undirected graph cycle check -> DSU or parent-tracked DFS. For directed graph cycle check -> 3-color DFS (Unvisited / Visiting / Visited) OR Kahn's in-degree < N."
        ],
        "practice_questions": [
            {"question": "Which tree traversal prints a Binary Search Tree in ascending sorted order?", "options": ["Preorder", "Inorder", "Postorder", "Level Order"], "answer": "Inorder", "explanation": "Left -> Root -> Right visits smaller keys then root then larger keys."},
            {"question": "Exact time complexity to build a binary heap from an unsorted array of N numbers using bottom-up heapify:", "options": ["O(N)", "O(N log N)", "O(log N)", "O(N^2)"], "answer": "O(N)", "explanation": "Sum(h=0..logN) (N/2^(h+1)) * h converges linearly to O(N)."},
            {"question": "Minimum edges in a connected undirected graph with V vertices:", "options": ["V", "V - 1", "V + 1", "V*(V-1)/2"], "answer": "V - 1", "explanation": "A spanning tree connects V vertices using strictly V - 1 edges."}
        ],
        "revision_summary": [
            "BuildHeap is O(N); HeapSort is O(N log N) worst case, O(1) space.",
            "BFS for unweighted shortest path; Dijkstra for weighted non-negative."
        ],
        "references": ["CLRS Introduction to Algorithms Reference", "Testora Quiz DSA Track - https://testoraquiz.com"]
    },
    {
        "slug": "prog_09_searching_sorting_recursion_backtracking",
        "title": "Algorithms I: Binary Search on Answer, Sorting & Backtracking",
        "category": "programming_coding",
        "category_display": "Programming & Coding",
        "subcategory": "Algorithms",
        "exam_name": "Placements, Amazon, Zoho, GATE CS & LeetCode",
        "subject": "Programming & Coding",
        "topic": "Searching, Sorting & Backtracking",
        "difficulty": "Intermediate",
        "description": "Master Binary Search boundary variants (first/last, Binary Search on Answer), MergeSort/QuickSort stability & pivot complexity, and recursion tree backtracking (Subsets, Permutations, N-Queens).",
        "prerequisites": "Functions and recursion call stack.",
        "syllabus_weightage": "Top algorithmic topic in online coding assessments.",
        "diagram_nodes": ["Monotonic Predicate?", "Binary Search O(log N)", "Divide & Conquer O(N log N)", "Choose-Explore-Unchoose", "Prune Invalid Paths"],
        "diagram_title": "Search, Sort & Backtracking Workflow",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 34,
        "learning_objectives": [
            "Write bug-free Binary Search on monotonic search spaces (Allocate Books / Koko Bananas pattern).",
            "Compare QuickSort vs MergeSort vs CountingSort across Time, Space, and Stability.",
            "Design clean Backtracking state trees using Pick/Unpick with constraint pruning."
        ],
        "concepts": [
            {
                "heading": "Sorting Matrix & Binary Search on Answer",
                "paragraphs": [
                    "Binary Search applies not just to sorted arrays, but to ANY monotonic boolean feasibility space ('minimum possible max-load such that feasible(mid) is True'). Compute mid = lo + (hi - lo) // 2 to prevent 32-bit integer overflow!",
                    "A sort is STABLE if equal-key records retain original relative input order (critical in multi-column table sorting)."
                ],
                "table": {
                    "headers": ["Sort", "Avg Time", "Worst Time", "Extra Space", "Stable?"],
                    "rows": [
                        ["Merge Sort", "O(N log N)", "O(N log N)", "O(N)", "Yes"],
                        ["Quick Sort", "O(N log N)", "O(N^2)", "O(log N) stack", "No"],
                        ["Heap Sort", "O(N log N)", "O(N log N)", "O(1)", "No"],
                        ["Insertion Sort", "O(N^2)", "O(N^2) (O(N) nearly sorted)", "O(1)", "Yes"]
                    ]
                }
            }
        ],
        "code_examples": [
            {
                "title": "Binary Search on Answer + Subsets Backtracking (Python)",
                "explanation": "Template solving monotonic feasibility & power-set backtracking.",
                "code": "def first_true(lo: int, hi: int, feasible) -> int:\n    ans = hi\n    while lo <= hi:\n        mid = lo + (hi - lo) // 2\n        if feasible(mid):\n            ans = mid\n            hi = mid - 1\n        else:\n            lo = mid + 1\n    return ans\n\ndef subsets(nums: list[int]) -> list[list[int]]:\n    res, path = [], []\n    def dfs(idx: int):\n        res.append(path[:])\n        for i in range(idx, len(nums)):\n            path.append(nums[i])\n            dfs(i + 1)\n            path.pop()\n    dfs(0)\n    return res",
                "complexity": "Binary Search O(F * log(Range)); Subsets O(N * 2^N)."
            }
        ],
        "solved_examples": [
            {"problem": "When does QuickSort degrade to O(N^2) if picking first element as pivot?", "solution": "Already sorted or reverse-sorted arrays create highly unbalanced partitions (0 and N-1 elements) across N levels -> O(N^2).", "answer": "Already sorted / reverse sorted input without random pivot"}
        ],
        "common_mistakes": [
            "Appending `path` reference directly instead of `path[:]` copy in backtracking -> ends with empty lists `[[], []]`!"
        ],
        "shortcuts_tips": [
            "Insertion Sort beats Merge/Quick Sort on tiny subarrays (N <= 16) or nearly sorted streams—why Python Timsort merges both!"
        ],
        "practice_questions": [
            {"question": "Which O(N log N) worst-case sort is STABLE?", "options": ["Quick Sort", "Heap Sort", "Merge Sort", "Selection Sort"], "answer": "Merge Sort", "explanation": "Merge Sort guarantees O(N log N) worst case and preserves tie order when taking left <= right."},
            {"question": "Best-case time complexity of Insertion Sort on an already sorted array:", "options": ["O(1)", "O(N)", "O(N log N)", "O(N^2)"], "answer": "O(N)", "explanation": "Inner while loop triggers 0 shifts per step -> linear pass."}
        ],
        "revision_summary": [
            "Always copy backtracking snapshot: res.append(list(path)).",
            "Use mid = lo + (hi - lo) // 2 safely."
        ],
        "references": ["CLRS Sorting & Order Statistics Reference", "Testora Quiz Algorithms - https://testoraquiz.com"]
    },
    {
        "slug": "prog_10_dp_greedy_interview",
        "title": "Algorithms II: Greedy Choice vs Dynamic Programming (Knapsack, LCS & Grids)",
        "category": "programming_coding",
        "category_display": "Programming & Coding",
        "subcategory": "Dynamic Programming",
        "exam_name": "TCS Digital, Amazon, Microsoft, Google & GATE CS",
        "subject": "Programming & Coding",
        "topic": "Dynamic Programming & Greedy",
        "difficulty": "Hard",
        "description": "Distinguish Greedy choice property from overlapping subproblems in DP, master Memoization vs Bottom-Up Tabulation, 0/1 Knapsack, Coin Change, LCS, and Space Optimization.",
        "prerequisites": "Recursion, 2D arrays, and complexity analysis.",
        "syllabus_weightage": "Deciding round topic for top product/Digital packages.",
        "diagram_nodes": ["Define State dp[i]", "Write Recurrence Transition", "Set Base Cases", "Memoize or Tabulate", "Compress 2D->1D Space"],
        "diagram_title": "5-Step Dynamic Programming Blueprint",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "PREMIUM",
        "badge_color": "purple",
        "display_order": 35,
        "learning_objectives": [
            "Formulate clean state definitions dp[i][j] before writing a single loop.",
            "Solve 0/1 Knapsack (1D reverse loop) vs Unbounded Coin Change (1D forward loop).",
            "Distinguish Activity Selection / Fractional Knapsack (Greedy) from 0/1 Knapsack (DP)."
        ],
        "concepts": [
            {
                "heading": "DP Foundations & Greedy Counterexamples",
                "paragraphs": [
                    "Dynamic Programming applies when a problem exhibits BOTH Optimal Substructure and Overlapping Subproblems. If a local choice never breaks future optimal choices (e.g., earliest-finishing interval in Activity Selection, Fractional Knapsack by value/weight), Greedy succeeds in O(N log N).",
                    "In 0/1 Knapsack compressed to 1D `dp[W+1]`, iterating capacity backward (`w` from `W` down to `wt[i]`) guarantees each item is picked at most once; iterating forward allows infinite item reuse (Unbounded Knapsack / Coin Change!)."
                ],
                "table": {
                    "headers": ["Classic Problem", "Strategy", "State / Complexity"],
                    "rows": [
                        ["Fractional Knapsack", "Greedy (sort by val/wt desc)", "O(N log N) Time, O(1) Space"],
                        ["0/1 Knapsack", "DP (max val weight <= W)", "O(N * W) Time, O(W) Space"],
                        ["Longest Common Subsequence", "2D DP over prefixes i, j", "O(M * N) Time, O(min(M,N)) Space"],
                        ["Edit Distance (Levenshtein)", "2D DP (insert/del/replace)", "O(M * N) Time"]
                    ]
                }
            }
        ],
        "code_examples": [
            {
                "title": "0/1 Knapsack (1D Space-Optimized) & LCS in Python",
                "explanation": "Notice reverse capacity iteration prevents reusing the current item.",
                "code": "def knapsack_01(weights: list[int], values: list[int], W: int) -> int:\n    dp = [0] * (W + 1)\n    for wt, val in zip(weights, values):\n        for cap in range(W, wt - 1, -1):  # backward for 0/1 constraint\n            dp[cap] = max(dp[cap], val + dp[cap - wt])\n    return dp[W]\n\ndef lcs_length(s1: str, s2: str) -> int:\n    m, n = len(s1), len(s2)\n    dp = [[0] * (n + 1) for _ in range(m + 1)]\n    for i in range(1, m + 1):\n        for j in range(1, n + 1):\n            if s1[i - 1] == s2[j - 1]:\n                dp[i][j] = 1 + dp[i - 1][j - 1]\n            else:\n                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])\n    return dp[m][n]",
                "complexity": "Knapsack O(N*W) time O(W) space; LCS O(M*N) time."
            }
        ],
        "solved_examples": [
            {"problem": "Why does greedy coin change fail on coins [1, 3, 4] for target 6?", "solution": "Greedy picks 4 + 1 + 1 (3 coins), whereas optimal DP picks 3 + 3 (2 coins).", "answer": "Greedy gives 3 coins; optimal DP gives 2 coins (3+3)"}
        ],
        "common_mistakes": [
            "Iterating 0/1 Knapsack 1D DP weight loop forward (turns into Unbounded Knapsack!)."
        ],
        "shortcuts_tips": [
            "Start with Top-Down Recursion + @lru_cache(None) to nail recurrence first, then convert to Bottom-Up table if stack depth exceeds 1000."
        ],
        "practice_questions": [
            {"question": "Which problem CANNOT always be solved optimally by a Greedy algorithm?", "options": ["Fractional Knapsack", "Huffman Coding", "0/1 Knapsack", "Kruskal MST"], "answer": "0/1 Knapsack", "explanation": "Discrete whole-item constraint violates greedy-choice property."},
            {"question": "Time complexity of Longest Common Subsequence (LCS) for strings of length M and N:", "options": ["O(M + N)", "O(M * N)", "O(2^M)", "O(M log N)"], "answer": "O(M * N)", "explanation": "Fills an (M+1) x (N+1) DP table once per state."}
        ],
        "revision_summary": [
            "Define DP state meaning in words before coding transitions.",
            "0/1 Knapsack 1D loop runs backward; Unbounded runs forward."
        ],
        "references": ["CLRS Dynamic Programming Chapter", "Testora Quiz Coding Prep - https://testoraquiz.com"]
    }
]
