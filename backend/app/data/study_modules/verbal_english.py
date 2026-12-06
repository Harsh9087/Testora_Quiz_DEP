"""Verbal Ability & English Study Notes (7 Complete Modules)."""

NOTES = [
    {
        "slug": "va_01_grammar_subject_verb_tenses",
        "title": "Verbal Ability: Core English Grammar, Subject-Verb Agreement & Tenses",
        "category": "verbal_ability",
        "category_display": "Verbal Ability & English",
        "subcategory": "Grammar & Usage",
        "exam_name": "Placements, SSC, Banking, CAT & IELTS",
        "subject": "Verbal Ability",
        "topic": "Grammar & Agreement",
        "difficulty": "Beginner",
        "description": "Master subject-verb agreement traps, conditional sentences, subjunctive mood, preposition collocations, and active-passive tense consistency.",
        "prerequisites": "Basic parts of speech (noun, pronoun, verb, adjective, adverb).",
        "syllabus_weightage": "3-6 questions in TCS, Accenture, Infosys, SSC, and Banking English sections.",
        "diagram_nodes": ["Find True Subject", "Strip Prepositional Phrases", "Match Number/Person", "Check Tense Consistency", "Confirm Modifiers"],
        "diagram_title": "5-Step Grammar Verification Loop",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 19,
        "learning_objectives": [
            "Identify the grammatical subject hidden behind 'along with', 'as well as', and 'neither-nor'.",
            "Distinguish Countable vs Uncountable quantifiers ('fewer' vs 'less', 'many' vs 'much').",
            "Construct 0, 1st, 2nd, and 3rd Conditional tenses accurately."
        ],
        "concepts": [
            {
                "heading": "High-Frequency Agreement & Conditional Rules",
                "paragraphs": [
                    "When two subjects join via 'as well as', 'along with', or 'in addition to', the verb agrees strictly with the FIRST subject. In 'Either A or B' and 'Neither A nor B', the verb agrees strictly with the NEARER subject (B).",
                    "Indefinite pronouns like Each, Everyone, Either, Neither, Someone, and 'One of the + plural noun' ALWAYS take a singular verb."
                ],
                "table": {
                    "headers": ["Construction", "Verb Rule", "Correct Sentence"],
                    "rows": [
                        ["A along with B / as well as B", "Matches A (First)", "The captain, along with his players, IS ready."],
                        ["Neither A nor B", "Matches B (Nearest)", "Neither the manager nor the interns WERE late."],
                        ["A number of / The number of", "A number -> Plural; The number -> Singular", "The number of applicants IS growing."],
                        ["3rd Conditional (Past unreal)", "If + Had + V3 -> Would have + V3", "If she had studied, she would have passed."]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Spot error: Neither of the two candidates (A) / were selected (B) / for the internship (C).", "solution": "'Neither of' takes a singular verb -> change 'were selected' to 'was selected'.", "answer": "Part (B): 'was selected'"},
            {"problem": "Correct: 'The quality of the mangoes were not good.'", "solution": "True subject is 'The quality' (singular), not 'mangoes'. Change 'were' to 'was'.", "answer": "The quality of the mangoes was not good."}
        ],
        "common_mistakes": [
            "Allowing a plural object of 'of' ('One of my friends') to pull the verb into plural ('are' instead of 'is').",
            "Using 'will' inside the 'If' clause of Type-1 conditionals."
        ],
        "shortcuts_tips": [
            "Mentally cross out every prepositional phrase ('of ...', 'along with ...') to see the bare subject-verb pair."
        ],
        "practice_questions": [
            {"question": "Each of the students ____ given a certificate.", "options": ["were", "was", "have", "are"], "answer": "was", "explanation": "'Each' always governs a singular verb."},
            {"question": "Scarcely had he reached the station ____ the train departed.", "options": ["than", "when", "then", "since"], "answer": "when", "explanation": "'Hardly / Scarcely ... when', whereas 'No sooner ... than'."},
            {"question": "She prefers coffee ____ tea.", "options": ["than", "over", "to", "against"], "answer": "to", "explanation": "Latin comparatives prefer, senior, junior, prior take preposition 'to'."}
        ],
        "revision_summary": [
            "Strip prepositional distractors to find true subject.",
            "No sooner...than; Hardly/Scarcely...when."
        ],
        "references": ["Testora Quiz Verbal Curriculum - https://testoraquiz.com"]
    },
    {
        "slug": "va_02_vocabulary_roots_synonyms_antonyms",
        "title": "Verbal Ability: Root Words, Prefixes, Idioms, Synonyms & Antonyms",
        "category": "verbal_ability",
        "category_display": "Verbal Ability & English",
        "subcategory": "Lexical Mastery",
        "exam_name": "Placements, CAT, SSC, Banking & GRE",
        "subject": "Verbal Ability",
        "topic": "Vocabulary & Etymology",
        "difficulty": "Intermediate",
        "description": "Expand placement & exam vocabulary through Latin/Greek root families, contextual tone clues, high-frequency corporate idioms, and tricky confusable pairs.",
        "prerequisites": "Intermediate reading fluency.",
        "syllabus_weightage": "2-4 questions in Infosys, Cognizant, SSC CGL, and GRE/CAT.",
        "diagram_nodes": ["Identify Prefix", "Isolate Core Root", "Check Suffix POS", "Verify Sentence Tone", "Match Exact Synonym"],
        "diagram_title": "Morphological Vocabulary Decoder",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 20,
        "learning_objectives": [
            "Decode unfamiliar words rapidly via 25+ high-yield Greek/Latin roots.",
            "Distinguish commonly confused word pairs (affect/effect, principal/principle, stationary/stationery).",
            "Predict positive/negative charge and part-of-speech constraints cleanly."
        ],
        "concepts": [
            {
                "heading": "High-Yield Etymology Roots & Confusables",
                "paragraphs": [
                    "Learning root families multiplies retention exponentially: one Latin root like 'bene' (good/well) unlocks benevolent, benefactor, benign, and benediction simultaneously. Similarly 'mal' (bad), 'cred' (believe), 'loqu/loc' (speak), and 'chrono' (time) cover hundreds of test words."
                ],
                "table": {
                    "headers": ["Root / Prefix", "Core Meaning", "Academic Derivatives"],
                    "rows": [
                        ["bene / mal", "Good / Bad", "Benevolent, Malevolent, Malign, Benign"],
                        ["loqu / loc", "Speak / Talk", "Eloquent, Loquacious, Circumlocution"],
                        ["cred", "Believe / Trust", "Credible, Credulous, Incredulity"],
                        ["eu / dys", "Good / Difficult or Bad", "Euphemism, Eulogy, Dysfunctional"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Identify closest synonym for 'Loquacious' using its root.", "solution": "Root 'loqu' = speak -> Talkative / Garrulous.", "answer": "Talkative"},
            {"problem": "Choose correct word: 'The policy will ____ (affect/effect) positive ____ (affect/effect).'", "solution": "'Affect' is primarily verb (to influence); 'effect' as noun means result.", "answer": "affect ... effect"}
        ],
        "common_mistakes": [
            "Picking an antonym option that belongs to a different part of speech (e.g., noun vs adjective) than the prompt word."
        ],
        "shortcuts_tips": [
            "Match POS first (verb->verb, noun->noun, adj->adj) before comparing meanings!"
        ],
        "practice_questions": [
            {"question": "Antonym of 'Ephemeral' (short-lived):", "options": ["Permanent", "Transient", "Fragile", "Brief"], "answer": "Permanent", "explanation": "Ephemeral means fleeting/short-lived; opposite is enduring/permanent."},
            {"question": "Meaning of idiom 'To spill the beans':", "options": ["Make a mess", "Reveal a secret", "Waste money", "Start an argument"], "answer": "Reveal a secret", "explanation": "Idiom means accidentally or prematurely disclosing confidential info."},
            {"question": "Word meaning 'one who speaks many languages':", "options": ["Polyglot", "Monologue", "Pedant", "Skeptic"], "answer": "Polyglot", "explanation": "Poly (many) + glot (tongue/language)."}
        ],
        "revision_summary": [
            "Check Part of Speech + Positive/Negative tone first.",
            "Master Greek/Latin root clusters rather than isolated lists."
        ],
        "references": ["Testora Quiz Vocabulary Bank - https://testoraquiz.com"]
    },
    {
        "slug": "va_03_reading_comprehension_inference",
        "title": "Verbal Ability: Reading Comprehension, Main Idea & Inference Strategy",
        "category": "verbal_ability",
        "category_display": "Verbal Ability & English",
        "subcategory": "Comprehension",
        "exam_name": "CAT VARC, Placements, Banking & UGC NET",
        "subject": "Verbal Ability",
        "topic": "Reading Comprehension",
        "difficulty": "Intermediate",
        "description": "Read dense passages structurally via paragraph mapping, contrast-marker tracking ('however', 'despite'), and 4-trap option elimination (Extreme, Out-of-Scope, Opposite, Distortion).",
        "prerequisites": "Active sentence parsing.",
        "syllabus_weightage": "Largest weighted section in CAT (65% of VARC) and Bank Mains.",
        "diagram_nodes": ["Skim Structure First", "Track Shift Words", "Summarize Author Tone", "Eliminate Extremes", "Verify Passage Evidence"],
        "diagram_title": "Structural RC Comprehension Method",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 21,
        "learning_objectives": [
            "Identify the author's primary purpose and tone (neutral, critical, analytical, laudatory).",
            "Distinguish valid logical inference strictly from unsupported real-world assumptions.",
            "Eliminate 'Extreme Word' traps (always, never, solely, completely) instantaneously."
        ],
        "concepts": [
            {
                "heading": "Passage Structural Mapping & The 4 Wrong-Option Traps",
                "paragraphs": [
                    "Avoid speed-reading every syllable blindly. Pause briefly after each paragraph to note its functional role (background, counter-argument, author's thesis, empirical evidence). Pivot markers like 'However', 'Nevertheless', 'Yet', and 'Although' almost always guard the exam question answer!",
                    "Four standard distractor traps govern 90% of incorrect MCQ choices: (1) Out of Scope, (2) Too Extreme, (3) Scope Distortion/Half-Truth, and (4) Reversed Cause-Effect."
                ],
                "table": {
                    "headers": ["Distractor Type", "Warning Words / Clues", "Action"],
                    "rows": [
                        ["Extreme Claim", "always, never, must, entirely, impossible", "Reject unless explicitly mirrored verbatim"],
                        ["Half-True / Twisted", "True detail paired with false reason", "Read second half of option carefully"],
                        ["Out of Scope", "Introduces new concepts/comparisons absent in text", "Reject immediately"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Passage argues remote work improves productivity in focused coding tasks, YET slows junior mentorship. Which captures main idea?", "solution": "Must reflect BOTH sides symmetrically (nuanced trade-off), not purely praise or condemn remote work.", "answer": "Remote work presents a trade-off between individual focus and team mentorship."}
        ],
        "common_mistakes": [
            "Picking an answer that is factually true in real life even though the passage never mentioned or even opposed it."
        ],
        "shortcuts_tips": [
            "Valid main-idea titles always cover all major paragraphs cleanly—not just an illustration in paragraph 2."
        ],
        "practice_questions": [
            {"question": "When an author writes 'While early models predicted collapse, recent field data suggests resilience', the author's main shift introduces:", "options": ["Empirical refutation/nuance", "Sarcastic dismissal", "Historical biography", "Mathematical proof"], "answer": "Empirical refutation/nuance", "explanation": "'While ... recent data suggests' contrasts earlier predictions against fresh evidence."},
            {"question": "Which word makes an RC option easiest to distrust unless directly proven in text?", "options": ["May", "Often", "Exclusively", "Suggests"], "answer": "Exclusively", "explanation": "Absolute qualifiers ('exclusively', 'always', 'only') are classic exam traps."}
        ],
        "revision_summary": [
            "Pivot markers ('but', 'however', 'yet') signal main thesis shifts.",
            "Never bring outside opinions into RC truth evaluation."
        ],
        "references": ["Testora Quiz VARC Playbook - https://testoraquiz.com"]
    },
    {
        "slug": "va_04_sentence_correction_error_spotting",
        "title": "Verbal Ability: Sentence Correction, Modifiers, Parallelism & Pronouns",
        "category": "verbal_ability",
        "category_display": "Verbal Ability & English",
        "subcategory": "Syntax & Precision",
        "exam_name": "Placements, CAT, GMAT, SSC & Banking",
        "subject": "Verbal Ability",
        "topic": "Sentence Correction & Error Detection",
        "difficulty": "Intermediate",
        "description": "Eliminate dangling/misplaced modifiers, faulty parallelism, pronoun ambiguity, tense sequence errors, and invalid comparisons.",
        "prerequisites": "Clause identification (subject + finite verb).",
        "syllabus_weightage": "3-5 questions across Accenture, TCS, Capgemini, and GMAT/Banking.",
        "diagram_nodes": ["Check Modifier Target", "Verify Parallel Form", "Match Comparison Items", "Check Pronoun Antecedent", "Read Cleanly"],
        "diagram_title": "4-Pillar Sentence Correction Checklist",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 22,
        "learning_objectives": [
            "Repair dangling opening participle modifiers cleanly.",
            "Enforce identical grammatical structure across 'and', 'or', 'not only...but also' lists.",
            "Fix apples-to-oranges comparisons using 'that of' / 'those of'."
        ],
        "concepts": [
            {
                "heading": "Modifiers, Parallelism & Logical Comparisons",
                "paragraphs": [
                    "An introductory modifying phrase ('Walking down the hall, ...') MUST be followed immediately after the comma by the noun performing that action—otherwise it dangles absurdly ('Walking down the hall, the statue caught his eye' implies the statue was walking!).",
                    "Comparisons require strict entity equivalence: compare 'The population of Tokyo' to 'THAT of Delhi' ('than Delhi' wrongly compares a population to a city)."
                ],
                "points": [
                    "Parallel markers: 'not only X but also Y', 'both X and Y', 'either X or Y', 'from X to Y'."
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Correct: 'Running across the street, a car nearly hit the pedestrian.'", "solution": "Car wasn't running! Rewrite subject immediately after comma: 'Running across the street, the pedestrian was nearly hit by a car.'", "answer": "Running across the street, the pedestrian was nearly hit by a car."},
            {"problem": "Correct: 'She likes reading, writing, and to paint.'", "solution": "Parallelism requires matching gerunds: 'reading, writing, and painting'.", "answer": "She likes reading, writing, and painting."}
        ],
        "common_mistakes": [
            "Accepting 'between you and I' (correct object form after preposition 'between' is 'between you and ME')."
        ],
        "shortcuts_tips": [
            "Always look at underlined splits in Sentence Correction—identical differences across choices pinpoint the exact tested grammar rule in 5 seconds."
        ],
        "practice_questions": [
            {"question": "Choose the grammatically parallel sentence:", "options": ["He is clever, hardworking, and has patience.", "He is clever, hardworking, and patient.", "He is clever, works hard, and patient.", "He has cleverness, hardworking, and patient."], "answer": "He is clever, hardworking, and patient.", "explanation": "Three matching adjectives ensure parallel balance."},
            {"question": "Compare correctly: 'The climate of Pune is milder than ____ Mumbai.'", "options": ["none needed", "that of", "those of", "the one"], "answer": "that of", "explanation": "'that of' stands for singular noun 'the climate'."}
        ],
        "revision_summary": [
            "Opening participial phrase must describe the immediate post-comma noun.",
            "Compare apples to apples using 'that of' (singular) or 'those of' (plural)."
        ],
        "references": ["Testora Quiz Sentence Correction Guide - https://testoraquiz.com"]
    },
    {
        "slug": "va_05_para_jumbles_coherence",
        "title": "Verbal Ability: Para Jumbles, Mandatory Pairs & Logical Coherence",
        "category": "verbal_ability",
        "category_display": "Verbal Ability & English",
        "subcategory": "Discourse Structure",
        "exam_name": "Placements, CAT TITA, Banking & SSC",
        "subject": "Verbal Ability",
        "topic": "Para Jumbles",
        "difficulty": "Intermediate",
        "description": "Solve 4-to-6 sentence para jumbles (both MCQ and TITA non-MCQ) using Noun->Pronoun chains, Acronym expansion, chronological markers, and mandatory pairs.",
        "prerequisites": "Basic English syntax and transition words.",
        "syllabus_weightage": "3-5 questions across CAT, IBPS/SBI PO, TCS, and Infosys.",
        "diagram_nodes": ["Find General Opening", "Link Noun->Pronoun", "Expand Acronym First", "Bind Transition Pairs", "Read Sequence Aloud"],
        "diagram_title": "Para Jumble Linking Strategy",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 23,
        "learning_objectives": [
            "Identify independent opening sentences cleanly (no hanging pronouns/contrast connectors).",
            "Spot mandatory AB pairs via Noun->Pronoun, Full Name->Acronym, and Cause->Effect links.",
            "Eliminate broken MCQ permutations rapidly and validate cohesive flow."
        ],
        "concepts": [
            {
                "heading": "Mandatory Pair Linking Rules",
                "paragraphs": [
                    "Never read a para jumble from top to bottom trying all 24 or 120 permutations blindly. Instead lock 2-sentence Mandatory Pairs first: (1) Full Organization Name precedes its Acronym, (2) Full Noun precedes 'he/she/they/this/such', (3) General rule precedes 'For example', and (4) Past date precedes present date."
                ],
                "table": {
                    "headers": ["Link Signal", "Rule", "Example"],
                    "rows": [
                        ["Pronoun / Determiner", "'This approach', 'These findings', 'Such policies'", "Cannot open; follows noun sentence"],
                        ["Addition / Contrast", "'However', 'Moreover', 'Therefore'", "Needs prior claim to contrast/extend"],
                        ["Definite Article 'The'", "Often follows first mention with 'A / An'", "'A startup...' -> 'The startup...'"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Order: (A) Consequently, soil erosion accelerated. (B) Deforestation stripped hillsides bare. (C) Reforestation programs now reverse this loss. (D) Heavy monsoon rains easily washed away topsoil.", "solution": "Cause: Deforestation (B) -> Rains washed topsoil (D) -> Consequently erosion accelerated (A) -> Present fix (C). Order: BDAC.", "answer": "B - D - A - C"}
        ],
        "common_mistakes": [
            "Placing a concluding 'Thus/Hence/Overall' summary sentence in the middle instead of at the end."
        ],
        "shortcuts_tips": [
            "Once you lock even ONE solid 2-sentence pair (e.g., B-D), check which MCQ choices preserve BD adjacently!"
        ],
        "practice_questions": [
            {"question": "Which sentence is LEAST likely to open a paragraph?", "options": ["Solar adoption grew globally in 2024.", "However, battery storage remains expensive.", "Clean energy lowers long-term costs.", "Engineers continue improving grid design."], "answer": "However, battery storage remains expensive.", "explanation": "'However' requires a preceding claim to contrast against."}
        ],
        "revision_summary": [
            "Introduces full noun before pronoun; expands acronym before short form.",
            "Lock mandatory pairs before arranging full order."
        ],
        "references": ["Testora Quiz VARC Series - https://testoraquiz.com"]
    },
    {
        "slug": "va_06_business_communication_email_writing",
        "title": "Verbal Ability: Business Communication & Professional Email Writing",
        "category": "verbal_ability",
        "category_display": "Verbal Ability & English",
        "subcategory": "Corporate Communication",
        "exam_name": "Wipro, Accenture, Capgemini & Workplace Readiness",
        "subject": "Verbal Ability",
        "topic": "Business Communication & Email",
        "difficulty": "Beginner",
        "description": "Write crisp, executive-ready business emails using BLUF (Bottom Line Up Front), proper To/CC/BCC etiquette, polite escalation templates, and Wipro/TCS essay writing structure.",
        "prerequisites": "Core sentence clarity.",
        "syllabus_weightage": "Assessed directly in TCS/Wipro Email Writing tests, Versant/SVAR rounds, and HR onboarding.",
        "diagram_nodes": ["Actionable Subject", "Courteous Salutation", "BLUF Main Point", "Bullet Action Items", "Clear Deadline Sign-off"],
        "diagram_title": "BLUF Executive Email Blueprint",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 24,
        "learning_objectives": [
            "Structure emails with clear subject lines and zero-fluff Bottom-Line-Up-Front clarity.",
            "Choose correctly between To (action owners), CC (stakeholders), and BCC (privacy).",
            "Write diplomatic follow-up, status report, and internship inquiry emails."
        ],
        "concepts": [
            {
                "heading": "The 7 Cs & BLUF Structure",
                "paragraphs": [
                    "Business writing follows Clear, Concise, Concrete, Correct, Coherent, Complete, and Courteous principles. Never bury the actual request in paragraph 4; state your purpose in sentence 1–2 (BLUF), list required actions or deadlines as numbered bullets, and close professionally."
                ],
                "table": {
                    "headers": ["Weak Phrasing", "Professional Replacement", "Reason"],
                    "rows": [
                        ["'Urgent!!! Plz reply fast'", "'[Action Required] API Schema Sign-Off by Thursday 4 PM'", "Informative + clear deadline"],
                        ["'As per my last email...'", "'Following up briefly on the onboarding schedule below:'", "Non-confrontational professionalism"],
                        ["'PFA the file.' (no context)", "'Attached is the Q3 audit summary highlighting 3 action items.'", "Adds immediate reader context"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Draft a concise campus interview availability confirmation email.", "solution": "Subject: Interview Availability Confirmation - [Full Name] | Software Engineer Intern. Greeting -> Confirm Thursday 2 PM IST slot -> Attach updated resume PDF -> Thank recruiter + contact phone.", "answer": "Structured 80-word BLUF confirmation email."}
        ],
        "common_mistakes": [
            "Using SMS abbreviations ('pls', 'u', 'thx') or ALL CAPS inside formal business correspondence.",
            "Hitting Reply-All unnecessarily on company-wide announcements."
        ],
        "shortcuts_tips": [
            "Keep placement writing / email test responses between 80 and 120 crisp words using ALL mandatory keywords supplied in the prompt."
        ],
        "practice_questions": [
            {"question": "When emailing 40 external college coordinators who shouldn't see each other's emails, put addresses in:", "options": ["To", "CC", "BCC", "Subject"], "answer": "BCC", "explanation": "BCC protects recipient email privacy across bulk announcements."}
        ],
        "revision_summary": [
            "Specific Subject + BLUF + Action Bullets + Courteous Sign-Off.",
            "Include every prompt keyword naturally in automated placement email rounds."
        ],
        "references": ["Testora Quiz Career Communication Guide - https://testoraquiz.com"]
    },
    {
        "slug": "va_07_spoken_english_fluency_presentations",
        "title": "Verbal Ability: Spoken English Fluency, Pronunciation & Presentation Skills",
        "category": "verbal_ability",
        "category_display": "Verbal Ability & English",
        "subcategory": "Spoken & Versant Prep",
        "exam_name": "Accenture, Capgemini SVAR/Versant, Cognizant & Interviews",
        "subject": "Verbal Ability",
        "topic": "Spoken Fluency & Presentations",
        "difficulty": "Beginner",
        "description": "Ace automated voice assessments (SVAR, Versant, AMCAT Speak) and live presentations with clarity on sentence stress, pausing, filler elimination, and MTI reduction.",
        "prerequisites": "Basic spoken English comfort.",
        "syllabus_weightage": "Elimination stage in Accenture Communication Assessment, Capgemini SVAR, and HR/GD rounds.",
        "diagram_nodes": ["Steady Pacing (130 wpm)", "Clean Enunciation", "Pause Over Fillers", "Stress Key Nouns/Verbs", "Zero Background Noise"],
        "diagram_title": "Automated Spoken Assessment Scoring Pillars",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 25,
        "learning_objectives": [
            "Eliminate verbal fillers ('uh', 'like', 'basically', 'you know') through silent micro-pauses.",
            "Master automated spoken test tasks: Sentence Repeat, Jumbled Speech, and 45s Open Topic.",
            "Handle common pronunciation pairs cleanly (w/v, s/sh, past -ed endings)."
        ],
        "concepts": [
            {
                "heading": "How Automated Spoken Assessments Score Candidates",
                "paragraphs": [
                    "Voice-AI rounds grade four dimensions equally: Pronunciation intelligibility, Fluency (consistent rhythm without stalling >1.5s), Sentence Mastery (retaining exact plural -s and past -ed markers), and Vocabulary richness.",
                    "During 45-second open prompts, apply the PREP formula: Point (state thesis in 1 sentence) -> Reason (why) -> Example (concrete illustration) -> Point (concise wrap-up)."
                ],
                "table": {
                    "headers": ["Spoken Round Task", "Winning Technique", "Trap to Avoid"],
                    "rows": [
                        ["Sentence Repeat", "Chunk clauses mentally; preserve exact verb tense", "Dropping final -s / -ed sounds"],
                        ["Reading Aloud", "Pause slightly at commas & periods (~130 wpm)", "Rushing robotically like a sprint"],
                        ["45s Open Speaking", "Use PREP framework cleanly for 30-35 seconds", "Saying 'that's it' awkwardly early"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Respond in 45s to: 'Should freshers work in startups or MNCs?'", "solution": "Point: Both offer unique growth depending on learning priorities. Reason: Startups grant broad ownership early, while MNCs teach enterprise process discipline. Example: A startup intern ships end-to-end features quickly. Close: I value structured engineering mentorship paired with hands-on ownership.", "answer": "Balanced 35-second PREP delivery"}
        ],
        "common_mistakes": [
            "Speaking fast in panic—automated speech engines penalize dropped syllables and garbled clusters far harder than slightly deliberate pacing."
        ],
        "shortcuts_tips": [
            "Record yourself speaking for 60 seconds daily on smartphone voice memos and count 'um/uh' fillers to drive them to zero."
        ],
        "practice_questions": [
            {"question": "Which speaking habit most harms Automated Spoken Test scores?", "options": ["Taking 0.4s breath at punctuation", "Rushing rapidly and dropping -ed/-s endings", "Using simple clear words", "Speaking at conversational volume"], "answer": "Rushing rapidly and dropping -ed/-s endings", "explanation": "Dropped inflectional endings directly lower Sentence Mastery and Pronunciation clarity."}
        ],
        "revision_summary": [
            "Clarity beats speed; micro-pauses beat 'um/uh' fillers.",
            "Use PREP for spontaneous 45-second speaking prompts."
        ],
        "references": ["Testora Quiz Communication Readiness - https://testoraquiz.com"]
    }
]
