"""NEET UG Medical Entrance Study Notes (8 Complete Modules)."""

_NEET_REF = [
    "NTA NEET UG Official Portal - https://neet.nta.nic.in (Verified 2026-12-05)",
    "NCERT Class 11 & 12 Biology / Chemistry / Physics - https://ncert.nic.in",
    "Testora Quiz NEET Medical Series - https://testoraquiz.com",
]

NOTES = [
    {
        "slug": "neet_01_cell_biology_biomolecules_division",
        "title": "NEET Biology: Cell Structure, Biomolecules, Enzymes & Mitosis/Meiosis",
        "category": "neet_prep",
        "category_display": "NEET Preparation",
        "subcategory": "Botany & Cell Biology",
        "exam_name": "NEET UG",
        "subject": "Biology",
        "topic": "Cell Biology & Biomolecules",
        "difficulty": "Intermediate",
        "description": "NCERT-aligned high-yield guide covering Prokaryotic vs Eukaryotic organelles, Fluid Mosaic Membrane, Amino Acids/Enzymes (Km & inhibitors), and Meiosis-I Prophase-I substages.",
        "prerequisites": "NCERT Class 11 Biology units.",
        "syllabus_weightage": "~12-15% of NEET Biology questions stem directly from Cell & Biomolecules.",
        "diagram_nodes": ["G1 Growth", "S (DNA 2C -> 4C)", "G2 Prep", "Prophase-I Crossing Over", "Meiosis II Equational"],
        "diagram_title": "Eukaryotic Cell Cycle & Meiotic Division Flow",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "NCERT CORE",
        "badge_color": "green",
        "display_order": 78,
        "learning_objectives": [
            "Differentiate S-phase DNA content doubling (2C -> 4C) from invariant chromosome number (2n -> 2n).",
            "Map all 5 Prophase-I substages accurately (Leptotene, Zygotene, Pachytene, Diplotene, Diakinesis).",
            "Distinguish Competitive Inhibition (Km rises, Vmax unchanged) from Non-Competitive Inhibition."
        ],
        "concepts": [
            {
                "heading": "Meiosis I Prophase-I Substages & Cell Organelle Matrix",
                "paragraphs": [
                    "During S phase of interphase, DNA doubles from 2C to 4C while Chromosome Number (ploidy 2n) does NOT double because sister chromatids share a single centromere. Only in Anaphase do chromatids split.",
                    "Prophase I sequences chronologically: Leptotene (chromatin condensation) -> Zygotene (synapsis / synaptonemal complex of homologs) -> Pachytene (Recombinase-mediated crossing over!) -> Diplotene (chiasmata X-structures visible) -> Diakinesis (terminalisation of chiasmata)."
                ],
                "table": {
                    "headers": ["Stage / Concept", "Key Structural Event", "NEET NCERT Trap"],
                    "rows": [
                        ["Zygotene", "Bivalent / Tetrad synapsis forms", "Visible clearly later at Pachytene"],
                        ["Pachytene", "Crossing over via Recombinase enzyme", "Exchange between NON-sister chromatids"],
                        ["Centromere Split", "Anaphase (Mitosis) / Anaphase-II (Meiosis)", "Homologs separate in Anaphase-I WITHOUT centromere split!"],
                        ["Competitive Enzyme Inhib.", "Malonate inhibiting Succinate Dehydrogenase", "Raises apparent Km cleanly; Vmax unaltered"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "A diploid somatic cell (2n = 24, DNA = 2C in G1) completes S phase. Find chromosome count and DNA content in G2.", "solution": "DNA replicates (2C -> 4C), but sister chromatids stay joined at 24 centromeres -> Chromosomes remain 24.", "answer": "24 chromosomes, 4C DNA"}
        ],
        "common_mistakes": [
            "Doubling chromosome count at S-phase—S-phase duplicates DNA (C) cleanly while Chromosome count equals Centromere count!"
        ],
        "shortcuts_tips": [
            "L-Z-P-D-D mnemonic: 'Lazy Zebra Pushes Donkey Down' -> Leptotene, Zygotene, Pachytene (Crossing Over), Diplotene (Chiasmata), Diakinesis."
        ],
        "practice_questions": [
            {"question": "Crossing over between non-sister chromatids of homologous chromosomes occurs during:", "options": ["Zygotene", "Pachytene", "Diplotene", "Leptotene"], "answer": "Pachytene", "explanation": "Recombination nodules & recombinase drive crossing over at Pachytene."},
            {"question": "In Anaphase I of Meiosis:", "options": ["Sister chromatids separate at centromere", "Homologous chromosomes separate cleanly", "Bivalents align equatorially", "Nuclear envelope reforms"], "answer": "Homologous chromosomes separate cleanly", "explanation": "Sister chromatids stay joined at centromere until Anaphase II."}
        ],
        "revision_summary": [
            "Ribosomes are non-membrane-bound (70S prokaryotic/mitochondrial/chloroplast vs 80S eukaryotic cytosol).",
            "Crossing over = Pachytene; Chiasmata dissolution = Diplotene."
        ],
        "references": _NEET_REF
    },
    {
        "slug": "neet_02_human_physiology_cardiac_respiratory",
        "title": "NEET Biology: Human Physiology I — Digestion, Breathing & Cardiac Circulation",
        "category": "neet_prep",
        "category_display": "NEET Preparation",
        "subcategory": "Human Physiology",
        "exam_name": "NEET UG",
        "subject": "Biology",
        "topic": "Respiration & Circulation",
        "difficulty": "Intermediate",
        "description": "Master respiratory lung volumes (TV, IRV, ERV, RV, Vital Capacity), Bohr Hb-O2 curve shifts, ECG P-QRS-T waves, SA node pacemaker, and Cardiac Cycle 0.8s events.",
        "prerequisites": "NCERT Class 11 Zoology fundamentals.",
        "syllabus_weightage": "High-yield Physiology block (~10-12% of NEET Zoology).",
        "diagram_nodes": ["SA Node Impulse", "Atrial Systole (P)", "AV Bundle His", "Ventricular Systole (QRS)", "Joint Diastole (T)"],
        "diagram_title": "Human Cardiac Conduction & ECG Correlates",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 79,
        "learning_objectives": [
            "Calculate Pulmonary Capacities (`VC = IRV + TV + ERV`; `FRC = ERV + RV`) from NCERT values cleanly.",
            "Interpret Oxyhaemoglobin Dissociation curve Right Shifts (high CO2, H+, Temp -> tissue O2 unloading).",
            "Correlate Lub (AV closure) & Dub (Semilunar closure) heart sounds with ECG P, QRS, and T waves."
        ],
        "concepts": [
            {
                "heading": "Respiratory Volumes & Cardiac Cycle Precision",
                "paragraphs": [
                    "Residual Volume (~1100-1200 mL) remains permanently inside lungs preventing alveolar collapse, meaning Total Lung Capacity = VC + RV. Spirometers measure all dynamic volumes EXCEPT Residual Volume directly.",
                    "In a healthy resting heart beating 72 times/min (0.8 sec per cycle), Stroke Volume ~70 mL yields Cardiac Output = 72 * 70 ~= 5,040 mL/min (~5 Liters/min)."
                ],
                "table": {
                    "headers": ["Cardiac Event / Wave", "Physiological Meaning", "Key Value / Valve Action"],
                    "rows": [
                        ["P Wave (ECG)", "Atrial Depolarization", "Triggers Atrial Systole"],
                        ["QRS Complex", "Ventricular Depolarization", "Marks start of Ventricular Systole; Lub follows AV close"],
                        ["T Wave", "Ventricular Repolarization", "End of T marks Ventricular Systole conclusion; Dub on semilunar close"],
                        ["Bicarbonate Transport", "~70% CO2 carried as HCO3- in plasma", "~20-25% carbamino-Hb; ~7% dissolved"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Compute Functional Residual Capacity (FRC) given ERV = 1000 mL and RV = 1200 mL.", "solution": "FRC = ERV + RV = 1000 + 1200 = 2200 mL (air remaining after normal passive expiration).", "answer": "2,200 mL"}
        ],
        "common_mistakes": [
            "Linking the T-wave strictly to Repolarization of ATRIA instead of Ventricular Repolarization!"
        ],
        "shortcuts_tips": [
            "Body Tissue = High CO2, High H+ (low pH), High Temp -> shifts Hb-O2 curve RIGHT -> promotes O2 release."
        ],
        "practice_questions": [
            {"question": "The first heart sound 'LUB' is produced due to closure of:", "options": ["Semilunar valves", "Tricuspid & Bicuspid (AV) valves", "SA Node", "Aortic arch"], "answer": "Tricuspid & Bicuspid (AV) valves", "explanation": "LUB = closure of AV valves at start of ventricular systole; DUB = closure of semilunar valves."},
            {"question": "Largest proportion (~70%) of CO2 is transported in human blood as:", "options": ["Dissolved gas in plasma", "Bicarbonate ions (HCO3-)", "Carbamino-haemoglobin", "Carbon monoxide"], "answer": "Bicarbonate ions (HCO3-)", "explanation": "RBC carbonic anhydrase converts CO2 + H2O <-> H2CO3 <-> H+ + HCO3-."}
        ],
        "revision_summary": [
            "Spirometer cannot measure Residual Volume directly.",
            "Right shift of Hb-O2 dissociation unloads oxygen in metabolically active tissues."
        ],
        "references": _NEET_REF
    },
    {
        "slug": "neet_03_human_physiology_neural_endocrine",
        "title": "NEET Biology: Human Physiology II — Excretion, Locomotion, Neural & Endocrine",
        "category": "neet_prep",
        "category_display": "NEET Preparation",
        "subcategory": "Human Physiology",
        "exam_name": "NEET UG",
        "subject": "Biology",
        "topic": "Excretion, Neural & Hormones",
        "difficulty": "Intermediate",
        "description": "Master Nephron counter-current concentration (Loop of Henle/Vasa recta, ADH & RAAS), Sarcomere Actin-Myosin sliding filaments, Action Potential Na+/K+ channels, and Endocrine mechanism (Peptide vs Steroid hormones).",
        "prerequisites": "NCERT Class 11 Zoology.",
        "syllabus_weightage": "~12% of NEET Biology.",
        "diagram_nodes": ["Bowman's Ultrafiltrate", "PCT Obligatory Reabs", "Loop Countercurrent", "DCT ADH / Aldosterone", "Collecting Duct Conc."],
        "diagram_title": "Nephron Urine Concentration Cascade",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 80,
        "learning_objectives": [
            "Trace Descending Limb (water-permeable, electrolyte-impermeable) vs Ascending Limb (electrolyte-permeable) of Loop of Henle.",
            "Distinguish Actin I-band shortening from invariant Myosin A-band length during sarcomere contraction.",
            "Classify Peptide membrane-receptor hormones (cAMP/IP3) vs Steroid/Thyroid intracellular nuclear hormones."
        ],
        "concepts": [
            {
                "heading": "Kidney Counter-Current, Sarcomere & Hormone Receptors",
                "paragraphs": [
                    "Healthy glomerular filtration produces ~180 Liters/day of filtrate, ~99% reabsorbed along tubules yielding ~1.5 Liters/day urine. Antidiuretic Hormone (ADH / Vasopressin) increases Collecting Duct & DCT water permeability cleanly.",
                    "During skeletal muscle contraction, Calcium binds Troponin C exposing Myosin-binding sites on Actin: thin filaments slide inward shortening I-band and H-zone while dark A-band length remains CONSTANT!"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "What distinguishes a Steroid hormone (Cortisol/Estrogen) mechanism from Insulin/Epinephrine?", "solution": "Lipid-soluble steroid/thyroid hormones cross plasma membrane to bind intracellular/nuclear receptors altering gene transcription directly; water-soluble peptide/catecholamine hormones bind cell-surface receptors generating 2nd messengers (cAMP, Ca2+, IP3).", "answer": "Intracellular gene regulation vs membrane 2nd messenger"}
        ],
        "common_mistakes": [
            "Claiming A-band shortens during muscle contraction—only I-band and H-zone shorten; A-band matches fixed myosin length!"
        ],
        "shortcuts_tips": [
            "RAAS lowers GFR loss; ANF (Atrial Natriuretic Factor) acts as exact negative check via vasodilation."
        ],
        "practice_questions": [
            {"question": "Which band in a sarcomere does NOT change length during muscle contraction?", "options": ["I-band", "H-zone", "A-band", "Z-to-Z distance"], "answer": "A-band", "explanation": "A-band spans thick myosin filaments whose length stays fixed while thin actin slides inward."},
            {"question": "Descending limb of Loop of Henle is selectively permeable to:", "options": ["Water", "Sodium chloride actively", "Proteins", "Urea only"], "answer": "Water", "explanation": "Descending limb allows water outward passively -> concentrates filtrate; ascending is impermeable to water."}
        ],
        "revision_summary": [
            "ADH acts on DCT & Collecting Duct water channels (aquaporins).",
            "A-band invariant during contraction; H-zone narrows."
        ],
        "references": _NEET_REF
    },
    {
        "slug": "neet_04_genetics_molecular_evolution",
        "title": "NEET Biology: Genetics, Molecular Basis of Inheritance (DNA/Lac Operon) & Evolution",
        "category": "neet_prep",
        "category_display": "NEET Preparation",
        "subcategory": "Genetics & Molecular Bio",
        "exam_name": "NEET UG",
        "subject": "Biology",
        "topic": "Genetics & DNA Replication",
        "difficulty": "Hard",
        "description": "Master Mendelian exceptions (Incomplete dominance vs Codominance), Linkage/Recombination mapping, Pedigree analysis shortcuts, Semi-conservative DNA replication, Lac Operon induction, and Hardy-Weinberg equilibrium.",
        "prerequisites": "NCERT Class 12 Genetics chapters.",
        "syllabus_weightage": "Largest single NEET Biology block (~18-22 marks every year!).",
        "diagram_nodes": ["3'->5' Template Strand", "DNA Pol III (5'->3')", "mRNA Splicing", "Lac Operon Inducer", "Hardy-Weinberg p+q=1"],
        "diagram_title": "Central Dogma & Lac Operon Control",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "HIGH YIELD",
        "badge_color": "purple",
        "display_order": 81,
        "learning_objectives": [
            "Compute linkage crossover frequency (1% recombination = 1 centiMorgan) and dihybrid ratios cleanly.",
            "Distinguish Coding Strand (same sequence as mRNA with T->U) cleanly from Template Strand (3'->5').",
            "Solve Hardy-Weinberg `p^2 + 2pq + q^2 = 1` heterozygote carrier calculations quickly."
        ],
        "concepts": [
            {
                "heading": "Molecular Transcription Polarity & Pedigree Shortcuts",
                "paragraphs": [
                    "RNA Polymerase synthesizes mRNA strictly in 5' -> 3' polarity reading the DNA Template strand in 3' -> 5' direction. Therefore the non-template DNA strand (5'->3') shares identical sequence with transcribed pre-mRNA except Thymine (T) replaces Uracil (U)!",
                    "In Human Pedigree analysis: if an unaffected couple produces an affected child, the trait MUST be RECESSIVE (skipping generation). If BOTH affected parents produce an unaffected child, the trait MUST be DOMINANT!"
                ],
                "formulas": [
                    "Hardy-Weinberg: p + q = 1; p^2 (AA) + 2pq (Aa) + q^2 (aa) = 1",
                    "Chargaff Rule (dsDNA): A = T, G = C, Purines (A+G) = Pyrimidines (T+C)"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "In a Hardy-Weinberg population, frequency of recessive allele q = 0.2. Find % of heterozygous carriers (Aa).", "solution": "p = 1 - 0.2 = 0.8 -> Heterozygote frequency 2pq = 2 * 0.8 * 0.2 = 0.32 = 32%.", "answer": "32%"}
        ],
        "common_mistakes": [
            "Confusing Template Strand with Coding Strand during transcription mRNA sequence questions."
        ],
        "shortcuts_tips": [
            "Lac Operon z, y, a genes: z = beta-galactosidase (lactose hydrolysis), y = permease (uptake), a = transacetylase."
        ],
        "practice_questions": [
            {"question": "DNA Pol III synthesizes new daughter strands strictly in which polarity?", "options": ["3' -> 5'", "5' -> 3'", "Both directions equally", "5' -> 5'"], "answer": "5' -> 3'", "explanation": "All DNA/RNA polymerases add nucleotides exclusively to the free 3'-OH end."},
            {"question": "Unaffected parents having an affected daughter rules out:", "options": ["Autosomal Recessive", "Autosomal Dominant & X-linked Recessive (unless father affected)", "Mendelian inheritance", "Alleles"], "answer": "Autosomal Dominant & X-linked Recessive (unless father affected)", "explanation": "Dominant trait cannot skip from two unaffected parents; X-linked recessive affected daughter requires affected father."}
        ],
        "revision_summary": [
            "Coding strand matches mRNA sequence (with T instead of U).",
            "Lac Operon acts via negative regulation (inducer allolactose removes repressor)."
        ],
        "references": _NEET_REF
    },
    {
        "slug": "neet_05_plant_physiology_photosynthesis",
        "title": "NEET Biology: Plant Physiology — Photosynthesis (C3/C4), Respiration & PGRs",
        "category": "neet_prep",
        "category_display": "NEET Preparation",
        "subcategory": "Plant Physiology",
        "exam_name": "NEET UG",
        "subject": "Botany",
        "topic": "Plant Physiology",
        "difficulty": "Intermediate",
        "description": "Master Z-scheme light reactions, Chemiosmotic ATP synthesis, Calvin C3 vs Hatch-Slack C4 Kranz anatomy, Glycolysis/Krebs/ETS ATP balance, and 5 Plant Growth Regulators (Auxin, GA, Cytokinin, ABA, Ethylene).",
        "prerequisites": "NCERT Class 11 Plant Physiology.",
        "syllabus_weightage": "~8-10% of NEET Botany marks.",
        "diagram_nodes": ["PS-II 680nm Water Split", "Cytochrome b6f H+", "PS-I 700nm NADPH", "Calvin RuBisCO Fixation", "Kranz C4 Concentrator"],
        "diagram_title": "Light Reactions & Carbon Fixation Flow",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 82,
        "learning_objectives": [
            "Differentiate Cyclic (PS-I only -> ATP only) vs Non-Cyclic Z-Scheme (PS-II + PS-I -> ATP + NADPH + O2).",
            "Compare C3 plants (Mesophyll RuBisCO + photorespiration) cleanly against C4 plants (PEPcase Mesophyll + RuBisCO Bundle Sheath, zero photorespiration).",
            "Map signature bioassays & physiological roles of all 5 NCERT PGR hormones cleanly."
        ],
        "concepts": [
            {
                "heading": "C3 vs C4 Cycles & Plant Hormones Matrix",
                "paragraphs": [
                    "C4 plants (Maize, Sorghum, Sugarcane) bypass wasteful Photorespiration via Kranz Anatomy: atmospheric CO2 is first fixed into Oxaloacetate (4C) by PEPcase in Mesophyll cells (zero O2 sensitivity!) and shuttled as Malate to thick-walled Bundle Sheath cells where concentrated CO2 feeds RuBisCO cleanly.",
                    "Per 1 Glucose molecule synthesized in Calvin Cycle: C3 uses 18 ATP + 12 NADPH, whereas C4 pays an extra 12 ATP regeneration cost totaling 30 ATP + 12 NADPH."
                ],
                "table": {
                    "headers": ["Hormone", "Nature", "Signature NEET Function"],
                    "rows": [
                        ["Auxin (IAA)", "Growth Promoter", "Apical dominance, Parthenocarpy in tomatoes, Xylem differentiation"],
                        ["Gibberellin (GA3)", "Growth Promoter", "Bolting in rosette plants, increases sugarcane stem length, malting"],
                        ["Cytokinin", "Growth Promoter", "Overcomes apical dominance, delays leaf senescence (Richmond-Lang)"],
                        ["Ethylene (Gaseous)", "Mostly Inhibitor", "Fruit ripening, Triple response, promotes female flowers in cucumber"],
                        ["Abscisic Acid (ABA)", "Stress Inhibitor", "Stomatal closure under drought stress, induces seed dormancy"]
                    ]
                }
            }
        ],
        "solved_examples": [
            {"problem": "Where does photolysis (splitting) of water take place inside chloroplasts?", "solution": "Water-splitting complex associates closely with Photosystem II (P680) on the INNER lumen side of the thylakoid membrane.", "answer": "Inner side of thylakoid membrane (PS-II)"}
        ],
        "common_mistakes": [
            "Mixing up primary CO2 acceptor in C3 (5-carbon RuBP) vs C4 (3-carbon PEP)!"
        ],
        "shortcuts_tips": [
            "High Cytokinin/Auxin ratio triggers Shoot regeneration; High Auxin/Cytokinin induces Roots in tissue culture!"
        ],
        "practice_questions": [
            {"question": "Primary CO2 acceptor molecule in mesophyll cells of C4 plants like Maize:", "options": ["RuBP (5C)", "PEP (Phosphoenolpyruvate, 3C)", "PGA (3C)", "OAA (4C)"], "answer": "PEP (Phosphoenolpyruvate, 3C)", "explanation": "PEP (3C) accepts HCO3- via PEPcase forming first stable product OAA (4C)."},
            {"question": "Which plant hormone acts primarily as a Stress Hormone triggering stomatal closure during drought?", "options": ["Auxin", "Cytokinin", "Abscisic Acid (ABA)", "Gibberellin"], "answer": "Abscisic Acid (ABA)", "explanation": "ABA mediates rapid stomatal guard cell closure."}
        ],
        "revision_summary": [
            "C3 = RuBP acceptor (3-PGA first); C4 = PEP acceptor (OAA first).",
            "ETS oxygen acts as terminal electron acceptor forming metabolic water."
        ],
        "references": _NEET_REF
    },
    {
        "slug": "neet_06_reproduction_biotechnology",
        "title": "NEET Biology: Plant & Human Reproduction + Biotechnology Principles & Applications",
        "category": "neet_prep",
        "category_display": "NEET Preparation",
        "subcategory": "Reproduction & Biotech",
        "exam_name": "NEET UG",
        "subject": "Biology",
        "topic": "Reproduction & Biotechnology",
        "difficulty": "Intermediate",
        "description": "Master Double Fertilization (Syngamy + Triple Fusion 3n), Spermatogenesis vs Oogenesis hormonal loops, Recombinant DNA tools (EcoRI, pBR322 selection), PCR steps, and Bt/RNAi/Gene Therapy.",
        "prerequisites": "NCERT Class 12 Biology Units I & IV.",
        "syllabus_weightage": "~16-20 marks every NEET paper (Biotech has crisp predictable NCERT wording).",
        "diagram_nodes": ["Restriction Cut (EcoRI)", "Ligase Vector pBR322", "Heat Shock Transform", "Blue-White Selection", "PCR Denature-Anneal-Extend"],
        "diagram_title": "Recombinant DNA Cloning & PCR Pipeline",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 83,
        "learning_objectives": [
            "Trace ploidy cleanly in Angiosperms: Nucellus (2n), Megaspore (n), Egg (n), Polar Nuclei (n+n -> Secondary 2n), Endosperm (3n).",
            "Trace pBR322 insertional inactivation (`ampR` / `tetR`) and `lacZ` chromogenic Blue-White screening.",
            "Describe PCR 3 thermal steps (Denaturation ~94C -> Annealing -> Taq Pol Extension ~72C)."
        ],
        "concepts": [
            {
                "heading": "Double Fertilization & pBR322 Selection Logic",
                "paragraphs": [
                    "In flowering plants, one haploid male gamete fuses with the egg (Syngamy -> Diploid Zygote 2n) while the second fuses with two polar nuclei in the central cell (Triple Fusion -> Triploid Primary Endosperm Nucleus 3n).",
                    "In Biotech, gel electrophoresis separates DNA fragments strictly by size toward the positive Anode (smaller pieces migrate farthest!). Cloning into the `BamHI` site inside `tetR` of pBR322 destroys tetracycline resistance—recombinants grow ONLY on Ampicillin and die when replica-plated onto Tetracycline!"
                ]
            }
        ],
        "solved_examples": [
            {"problem": "What DNA sequence does EcoRI recognize and cut?", "solution": "Palindromic 5'-GAATTC-3' / 3'-CTTAAG-5', cleaving between G and A on both strands generating sticky overhanging ends.", "answer": "5'-G|AATTC-3' sticky overhang"}
        ],
        "common_mistakes": [
            "Saying recombinant white colonies turn blue in X-gal screening—recombinants disrupt `lacZ` beta-galactosidase, staying WHITE cleanly!"
        ],
        "shortcuts_tips": [
            "Taq DNA Polymerase isolated from Thermus aquaticus survives 94 deg C PCR denaturation step without losing activity."
        ],
        "practice_questions": [
            {"question": "Ploidy level of Primary Endosperm Nucleus (PEN) in typical angiosperms:", "options": ["Haploid (n)", "Diploid (2n)", "Triploid (3n)", "Tetraploid (4n)"], "answer": "Triploid (3n)", "explanation": "One male gamete (n) + two haploid polar nuclei (n+n) = Triploid (3n)."},
            {"question": "Enzyme used to cut DNA at specific palindromic nucleotide sequences:", "options": ["DNA Ligase", "Restriction Endonuclease", "Reverse Transcriptase", "Exonuclease"], "answer": "Restriction Endonuclease", "explanation": "Type II restriction endonucleases cleave internal palindromic sites cleanly."}
        ],
        "revision_summary": [
            "DNA moves toward positive anode in agarose gel electrophoresis.",
            "PCR cycle: Denaturation -> Annealing -> Extension (Taq Pol)."
        ],
        "references": _NEET_REF
    },
    {
        "slug": "neet_07_ecology_biodiversity",
        "title": "NEET Biology: Ecology, Population Growth, Pyramids & Biodiversity Conservation",
        "category": "neet_prep",
        "category_display": "NEET Preparation",
        "subcategory": "Ecology",
        "exam_name": "NEET UG",
        "subject": "Biology",
        "topic": "Ecology & Environment",
        "difficulty": "Beginner",
        "description": "Master Exponential vs Verhulst-Pearl Logistic population growth (`dN/dt = rN(K-N)/K`), Species Interactions (+/+ Mutualism, +/- Parasitism, -/0 Amensalism), 10% Energy Law, Ecological Pyramids, and In-situ/Ex-situ Conservation.",
        "prerequisites": "NCERT Class 12 Unit V.",
        "syllabus_weightage": "~10-12 direct factual & graph questions in every NEET exam.",
        "diagram_nodes": ["Exponential J-Curve", "Carrying Cap K (S-Curve)", "10% Trophic Transfer", "Inverted Sea Biomass", "In-Situ Hotspots"],
        "diagram_title": "Population & Ecosystem Energy Map",
        "is_paid": False,
        "credit_cost": 0,
        "badge_text": "FREE",
        "badge_color": "green",
        "display_order": 84,
        "learning_objectives": [
            "Interpret Verhulst-Pearl logistic sigmoid curve & asymptote `N = K` cleanly.",
            "Recognize why Pyramid of Energy is ALWAYS upright while Marine Pyramid of Biomass is inverted.",
            "Classify Biodiversity Conservation accurately (In-situ: Biosphere Reserves/National Parks/Hotspots vs Ex-situ: Seed Banks/Cryopreservation)."
        ],
        "concepts": [
            {
                "heading": "Population Models, Trophic Pyramids & Interactions",
                "paragraphs": [
                    "Only ~10% of assimilated energy passes cleanly to the next trophic level (Lindeman's 10% Law), guaranteeing the Pyramid of Energy is strictly UPRIGHT without exception. In aquatic sea ecosystems, tiny fast-reproducing phytoplankton carry smaller standing biomass than fishes supporting them, inverting the Pyramid of Biomass!",
                    "David Tilman's Rivet Popper hypothesis explains ecosystem stability; Biodiversity hotspots exhibit ultra-high endemism + high species richness under habitat threat."
                ]
            }
        ],
        "solved_examples": [
            {"problem": "What type of population interaction is Penicillium fungus releasing penicillin killing neighboring bacteria while remaining unaffected?", "solution": "One species harmed (-), the other unaffected (0) -> Amensalism (-, 0).", "answer": "Amensalism (-, 0)"}
        ],
        "common_mistakes": [
            "Listing National Parks / Wildlife Sanctuaries under Ex-situ—ALL natural-habitat parks, sanctuaries, sacred groves, and biosphere reserves are In-situ!"
        ],
        "shortcuts_tips": [
            "Species-Area Relationship (Alexander von Humboldt): `S = C * A^Z` -> on log-log plot it becomes straight line with Z typically 0.1–0.2 (0.6–1.2 over whole continents)."
        ],
        "practice_questions": [
            {"question": "Which ecological pyramid is NEVER inverted in any stable natural ecosystem?", "options": ["Pyramid of Number", "Pyramid of Biomass", "Pyramid of Energy", "Aquatic Standing Crop"], "answer": "Pyramid of Energy", "explanation": "Second law of thermodynamics / ~10% transfer keeps energy decreasing upward unconditionally."},
            {"question": "Example of Ex-situ biodiversity conservation:", "options": ["Sacred Groves", "Biosphere Reserve", "Seed Bank / Cryopreservation", "National Park"], "answer": "Seed Bank / Cryopreservation", "explanation": "Protecting gametes/seeds outside natural wild habitat is Ex-situ conservation."}
        ],
        "revision_summary": [
            "Pyramid of Energy is strictly upright always.",
            "In-situ = on site (Parks/Hotspots); Ex-situ = off site (Zoos/Cryopreservation)."
        ],
        "references": _NEET_REF
    },
    {
        "slug": "neet_08_physics_chemistry_medical_numericals",
        "title": "NEET Physics & Chemistry High-Yield Formula Compendium & Numericals",
        "category": "neet_prep",
        "category_display": "NEET Preparation",
        "subcategory": "NEET Physics + Chem",
        "exam_name": "NEET UG",
        "subject": "Physics & Chemistry",
        "topic": "Medical Numericals",
        "difficulty": "Intermediate",
        "description": "High-yield single-step numerical mastery tailored for NEET time limits (~55 sec/question): Error % propagation, Logic Gates (NAND/NOR), Doppler/Organ pipes, Solution pH, Aldehydes, and Coordination Isomerism.",
        "prerequisites": "Class 11 & 12 Physics/Chemistry basics.",
        "syllabus_weightage": "Targets fast-track 140+/180 in both NEET Physics and NEET Chemistry.",
        "diagram_nodes": ["Dimensions & % Error", "Kirchhoff & Logic Gates", "Gas / pH Formula", "Organic Reagent Table", "60-Sec Check"],
        "diagram_title": "NEET 60-Second Quantitative Elimination Engine",
        "is_paid": True,
        "credit_cost": 49,
        "badge_text": "HIGH YIELD",
        "badge_color": "amber",
        "display_order": 85,
        "learning_objectives": [
            "Solve percentage error powers `Z = A^a B^b / C^c` immediately via `%Z = a*%A + b*%B + c*%C`.",
            "Evaluate Truth Tables for NAND/NOR universal gate combinations effortlessly.",
            "Distinguish Tollen's (Aldehydes + Alpha-hydroxy ketones), Fehling's (Aliphatic aldehydes only), and Iodoform (`CH3CO-` / `CH3CH(OH)-`) tests."
        ],
        "concepts": [
            {
                "heading": "NEET Error Analysis, Logic Gates & Organic Reagent Triggers",
                "paragraphs": [
                    "Even in a denominator `C^c`, maximum fractional/percentage errors ALWAYS ADD cleanly (`dZ/Z = a*dA/A + b*dB/B + c*dC/C`). Never subtract denominator error percentages!",
                    "In Semiconductor Logic Gates (always tested in NEET Physics): De Morgan's Laws state `(A + B)' = A' . B'` (bubbled AND = NOR) and `(A . B)' = A' + B'` (bubbled OR = NAND)."
                ]
            }
        ],
        "solved_examples": [
            {"problem": "Given X = A^2 * B^(1/2) / C^3 with % errors in A=1%, B=2%, C=1%, find max % error in X.", "solution": "Error = 2*(1%) + 0.5*(2%) + 3*(1%) = 2 + 1 + 3 = 6%.", "answer": "6%"}
        ],
        "common_mistakes": [
            "Subtracting denominator error % in `dZ/Z`."
        ],
        "shortcuts_tips": [
            "Dimensional homogeneity checks eliminate 2-3 NEET Physics distractors cleanly without integrating a line!"
        ],
        "practice_questions": [
            {"question": "Which compound gives a positive yellow precipitate Iodoform test with I2/NaOH?", "options": ["Propanal (CH3CH2CHO)", "Ethanal (CH3CHO)", "Methanol (CH3OH)", "Pentan-3-one"], "answer": "Ethanal (CH3CHO)", "explanation": "Requires CH3-CO- or CH3-CH(OH)- group; Ethanal is the ONLY aldehyde yielding positive iodoform."},
            {"question": "Gate outputting LOW (0) ONLY when ALL inputs are HIGH (1) is:", "options": ["NOR", "NAND", "XOR", "AND"], "answer": "NAND", "explanation": "NAND = NOT(A AND B) outputs 0 iff A=1 AND B=1."}
        ],
        "revision_summary": [
            "Errors always ADD with absolute power exponents.",
            "Ethanal & Ethanol are unique primary aldehyde/1-alcohol positive in Iodoform."
        ],
        "references": _NEET_REF
    }
]
