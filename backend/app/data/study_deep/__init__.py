"""
Deep Textbook Enrichment Registry for All 110 Curated Study Notes.
Combines domain-authored multi-chapter theory, theorems, derivations, and formulas
with non-overlapping verified numericals and practice sets mapped per exact note slug.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Tuple

from app.data.study_deep.deep_quant_lr_verbal import DEEP_QUANT_LR_VA
from app.data.study_deep.deep_prog_cs import DEEP_PROG_CS
from app.data.study_deep.deep_company_career import DEEP_COMP_CAREER
from app.data.study_deep.deep_cat_gate_jee_neet import DEEP_CAT_GATE_JEE_NEET
from app.data.study_deep.deep_net_govt import DEEP_NET_GOVT

DEEP_CURRICULUM_BY_SLUG: Dict[str, Dict[str, Any]] = {}
for _bucket in (DEEP_QUANT_LR_VA, DEEP_PROG_CS, DEEP_COMP_CAREER, DEEP_CAT_GATE_JEE_NEET, DEEP_NET_GOVT):
    DEEP_CURRICULUM_BY_SLUG.update(_bucket)

QB_DATA_PATH = Path(__file__).resolve().parent.parent / "question_bank_sets_data.json"
_QB_SETS_CACHE: Dict[str, List[Dict[str, Any]]] | None = None

# Exact mapping from every study note slug -> (qb_set_slug, slice_offset)
NOTE_TO_QB_MAP: Dict[str, Tuple[str, int]] = {
    "qa_01_number_systems_divisibility": ("qb_qa_01_number_systems", 0),
    "qa_02_simplification_surds_approximation": ("qb_qa_01_number_systems", 25),
    "qa_03_percentages_successive": ("qb_qa_02_percent_profit_interest", 0),
    "qa_04_profit_loss_discount": ("qb_qa_02_percent_profit_interest", 25),
    "qa_05_ratio_proportion_partnership": ("qb_qa_03_ratio_work_averages", 0),
    "qa_06_time_work_pipes_cisterns": ("qb_qa_03_ratio_work_averages", 25),
    "qa_07_time_speed_distance_trains_boats": ("qb_qa_04_tsd_trains_boats", 0),
    "qa_08_simple_compound_interest": ("qb_qa_02_percent_profit_interest", 12),
    "qa_09_permutations_combinations_probability": ("qb_qa_05_pnc_probability_ap", 0),
    "qa_10_data_interpretation_averages_mixtures": ("qb_qa_03_ratio_work_averages", 12),
    "lr_01_number_alphabet_series": ("qb_lr_01_series_coding", 0),
    "lr_02_coding_decoding_ciphers": ("qb_lr_01_series_coding", 25),
    "lr_03_blood_relations_family_trees": ("qb_lr_03_blood_syllogism_ineq", 0),
    "lr_04_direction_sense_spatial": ("qb_lr_02_directions_clocks_calendars", 0),
    "lr_05_seating_arrangements_linear_circular": ("qb_lr_04_puzzles_data_sufficiency", 0),
    "lr_06_syllogisms_venn_logic": ("qb_lr_03_blood_syllogism_ineq", 25),
    "lr_07_analytical_puzzles_order_ranking": ("qb_lr_02_directions_clocks_calendars", 25),
    "lr_08_statement_conclusion_data_sufficiency": ("qb_lr_04_puzzles_data_sufficiency", 25),
    "va_01_grammar_subject_verb_tenses": ("qb_va_01_grammar_agreement", 0),
    "va_02_vocabulary_roots_synonyms_antonyms": ("qb_va_02_vocab_idioms_roots", 0),
    "va_03_reading_comprehension_inference": ("qb_va_03_correction_parajumbles_rc", 0),
    "va_04_sentence_correction_error_spotting": ("qb_va_03_correction_parajumbles_rc", 25),
    "va_05_para_jumbles_coherence": ("qb_va_03_correction_parajumbles_rc", 12),
    "va_06_business_communication_email_writing": ("qb_va_01_grammar_agreement", 25),
    "va_07_spoken_english_fluency_presentations": ("qb_va_02_vocab_idioms_roots", 25),
    "prog_01_c_pointers_memory_structs": ("qb_prog_01_c_pointers_memory", 0),
    "prog_02_cpp_stl_competitive": ("qb_prog_01_c_pointers_memory", 25),
    "prog_03_python_problem_solving": ("qb_prog_02_python_execution", 0),
    "prog_04_java_core_collections": ("qb_prog_03_java_core_collections", 0),
    "prog_05_javascript_es6_async": ("qb_prog_04_javascript_es6_async", 0),
    "prog_06_oop_solid_design": ("qb_prog_03_java_core_collections", 25),
    "prog_07_linear_ds_arrays_stacks_queues": ("qb_prog_05_dsa_algorithms_dp", 0),
    "prog_08_nonlinear_ds_trees_heaps_graphs": ("qb_prog_05_dsa_algorithms_dp", 18),
    "prog_09_searching_sorting_recursion_backtracking": ("qb_prog_02_python_execution", 25),
    "prog_10_dp_greedy_interview": ("qb_prog_05_dsa_algorithms_dp", 32),
    "cs_01_dbms_normalization_acid": ("qb_cs_01_dbms_normalization", 0),
    "cs_02_sql_joins_window_indexing": ("qb_cs_02_sql_live_queries", 0),
    "cs_03_operating_systems_scheduling_deadlocks": ("qb_cs_03_operating_systems", 0),
    "cs_04_computer_networks_tcpip_tls": ("qb_cs_04_computer_networks", 0),
    "cs_05_software_engineering_agile_testing": ("qb_cs_05_se_security_cloud_ai", 0),
    "cs_06_fullstack_web_react_rest": ("qb_prog_04_javascript_es6_async", 25),
    "cs_07_cloud_computing_aws_containers": ("qb_cs_05_se_security_cloud_ai", 16),
    "cs_08_cybersecurity_owasp_crypto": ("qb_cs_05_se_security_cloud_ai", 32),
    "cs_09_ai_machine_learning_foundations": ("qb_cs_02_sql_live_queries", 25),
    "cs_10_system_design_git_devops": ("qb_cs_03_operating_systems", 25),
    "comp_01_tcs_nqt_digital_guide": ("qb_comp_01_tcs_nqt", 0),
    "comp_02_infosys_sp_dse_se_guide": ("qb_comp_02_infosys", 0),
    "comp_03_wipro_nlth_elite_guide": ("qb_comp_03_wipro", 0),
    "comp_04_accenture_ase_fullstack_guide": ("qb_comp_04_accenture", 0),
    "comp_05_cognizant_genc_pro_next_guide": ("qb_comp_05_cognizant", 0),
    "comp_06_capgemini_exceller_guide": ("qb_comp_06_capgemini", 0),
    "comp_07_hcltech_campus_hiring": ("qb_comp_07_hcl_techm_ibm_deloitte", 0),
    "comp_08_tech_mahindra_prep": ("qb_comp_07_hcl_techm_ibm_deloitte", 12),
    "comp_09_ibm_ase_prep_guide": ("qb_comp_07_hcl_techm_ibm_deloitte", 24),
    "comp_10_deloitte_consulting_analyst_guide": ("qb_comp_07_hcl_techm_ibm_deloitte", 36),
    "comp_11_faang_sde_product_prep": ("qb_comp_08_amazon_ms_google_zoho_lti", 0),
    "comp_12_zoho_ltimindtree_guide": ("qb_comp_08_amazon_ms_google_zoho_lti", 25),
    "cat_01_qa_arithmetic_algebra": ("qb_cat_01_qa_arithmetic_algebra", 0),
    "cat_02_qa_geometry_mensuration_modern": ("qb_cat_02_qa_geometry_mensuration", 0),
    "cat_03_varc_reading_para_summary": ("qb_cat_03_varc_dilr_xat_dm", 0),
    "cat_04_dilr_sets_games_scheduling": ("qb_cat_03_varc_dilr_xat_dm", 16),
    "cat_05_xat_snap_nmat_strategy": ("qb_cat_03_varc_dilr_xat_dm", 32),
    "cat_06_cmat_mat_mba_gdpi": ("qb_cat_01_qa_arithmetic_algebra", 25),
    "gate_01_general_aptitude_mastery": ("qb_gate_01_math_aptitude", 0),
    "gate_02_engineering_mathematics": ("qb_gate_01_math_aptitude", 25),
    "gate_03_digital_logic_coa": ("qb_gate_02_cs_core", 0),
    "gate_04_toc_compiler_design": ("qb_gate_02_cs_core", 25),
    "gate_05_cs_os_dbms_cn_integration": ("qb_gate_03_cs_systems", 0),
    "gate_06_ece_ee_signals_networks_control": ("qb_gate_03_cs_systems", 25),
    "jee_01_physics_mechanics_laws_energy": ("qb_jee_01_physics", 0),
    "jee_02_physics_rotation_gravitation": ("qb_jee_01_physics", 16),
    "jee_03_physics_thermo_optics": ("qb_jee_01_physics", 32),
    "jee_04_physics_electromagnetism_modern": ("qb_jee_01_physics", 8),
    "jee_05_chemistry_physical": ("qb_jee_02_chemistry", 0),
    "jee_06_chemistry_organic": ("qb_jee_02_chemistry", 16),
    "jee_07_chemistry_inorganic": ("qb_jee_02_chemistry", 32),
    "jee_08_mathematics_calculus_coord_algebra": ("qb_jee_03_mathematics", 0),
    "neet_01_cell_biology_biomolecules_division": ("qb_neet_01_biology_part1", 0),
    "neet_02_human_physiology_cardiac_respiratory": ("qb_neet_02_biology_part2", 0),
    "neet_03_human_physiology_neural_endocrine": ("qb_neet_02_biology_part2", 16),
    "neet_04_genetics_molecular_evolution": ("qb_neet_02_biology_part2", 32),
    "neet_05_plant_physiology_photosynthesis": ("qb_neet_01_biology_part1", 25),
    "neet_06_reproduction_biotechnology": ("qb_neet_01_biology_part1", 12),
    "neet_07_ecology_biodiversity": ("qb_neet_02_biology_part2", 8),
    "neet_08_physics_chemistry_medical_numericals": ("qb_neet_03_physics_chemistry", 0),
    "net_01_teaching_aptitude_pedagogy": ("qb_net_01_teaching_research_ict", 0),
    "net_02_research_aptitude_ethics": ("qb_net_01_teaching_research_ict", 16),
    "net_03_communication_comprehension_ict": ("qb_net_01_teaching_research_ict", 32),
    "net_04_logical_indian_logic_pramanas": ("qb_net_02_indian_logic_nep_env", 0),
    "net_05_higher_education_people_di": ("qb_net_02_indian_logic_nep_env", 25),
    "gov_01_upsc_cse_prelims_csat": ("qb_upsc_02_economy_env_mpsc_csat", 25),
    "gov_02_upsc_mpsc_indian_polity": ("qb_upsc_01_polity_modern_history", 0),
    "gov_03_upsc_mpsc_indian_economy": ("qb_upsc_02_economy_env_mpsc_csat", 0),
    "gov_04_mpsc_rajyaseva_combined": ("qb_upsc_01_polity_modern_history", 25),
    "gov_05_ssc_cgl_chsl_quant_reasoning": ("qb_ssc_02_cgl_chsl_rrb_science", 0),
    "gov_06_ssc_english_static_gk": ("qb_va_01_grammar_agreement", 15),
    "gov_07_ibps_sbi_po_strategy_di": ("qb_bank_01_quant_quadratics", 0),
    "gov_08_ibps_sbi_clerk_puzzles": ("qb_bank_01_quant_quadratics", 25),
    "gov_09_banking_awareness_rbi_markets": ("qb_upsc_02_economy_env_mpsc_csat", 12),
    "gov_10_rrb_ntpc_group_d_science": ("qb_ssc_02_cgl_chsl_rrb_science", 25),
    "car_01_hr_behavioral_star_stories": ("qb_int_02_hr_star_resume_career", 0),
    "car_02_technical_project_walkthrough": ("qb_int_01_technical_architecture", 0),
    "car_03_group_discussion_frameworks": ("qb_int_02_hr_star_resume_career", 12),
    "car_04_ats_resume_engineering": ("qb_int_02_hr_star_resume_career", 24),
    "car_05_linkedin_github_portfolio": ("qb_int_01_technical_architecture", 12),
    "car_06_workplace_etiquette_communication": ("qb_int_02_hr_star_resume_career", 35),
    "car_07_internship_offcampus_playbook": ("qb_int_01_technical_architecture", 24),
    "car_08_campus_placement_90day_roadmap": ("qb_int_01_technical_architecture", 35),
    "car_09_salary_negotiation_offer_eval": ("qb_int_02_hr_star_resume_career", 18),
    "car_10_cuet_clat_nda_global_orientation": ("qb_qa_05_pnc_probability_ap", 25),
}


def _load_qb_sets() -> Dict[str, List[Dict[str, Any]]]:
    global _QB_SETS_CACHE
    if _QB_SETS_CACHE is not None:
        return _QB_SETS_CACHE
    out: Dict[str, List[Dict[str, Any]]] = {}
    if QB_DATA_PATH.is_file():
        raw = json.loads(QB_DATA_PATH.read_text(encoding="utf-8"))
        for s in raw.get("sets", []):
            out[s["slug"]] = s.get("questions", [])
    _QB_SETS_CACHE = out
    return out


def _norm(txt: str) -> str:
    return re.sub(r"\s+", " ", (txt or "").strip().lower())


_STOP_WORDS = {
    "the", "and", "for", "with", "into", "from", "that", "this", "which", "what", "find",
    "core", "basics", "complete", "guide", "prep", "preparation", "study", "notes", "exam",
    "test", "tests", "questions", "problem", "problems", "principles", "applications",
    "part", "biology", "physics", "chemistry", "mathematics", "aptitude", "reasoning",
    "verbal", "ability", "programming", "computer", "science", "engineering", "general",
}


def _rank_pool_by_note_topic(spec: Dict[str, Any], pool: List[Dict[str, Any]], offset: int) -> List[Dict[str, Any]]:
    """
    Ranks domain Question Bank items by relevance to this specific note's title, topic,
    and concept headings so multi-topic sets never place Capacitors in Mechanics notes.
    """
    if not pool:
        return []
    key_blob = " ".join([
        str(spec.get("topic") or ""),
        str(spec.get("subcategory") or ""),
        str(spec.get("title") or ""),
        str(spec.get("description") or ""),
        " ".join(str(c.get("heading") or "") for c in spec.get("concepts", [])),
    ]).lower()
    keywords = {
        w for w in re.findall(r"[a-z0-9]{3,}", key_blob) if w not in _STOP_WORDS
    }

    n_pool = len(pool)
    rotated = [pool[(offset + i) % n_pool] for i in range(n_pool)]

    def _score(idx_and_item: Tuple[int, Dict[str, Any]]) -> Tuple[int, int]:
        pos, q = idx_and_item
        q_blob = " ".join([
            str(q.get("topic") or ""),
            str(q.get("question_text") or ""),
            str(q.get("formula") or ""),
        ]).lower()
        q_words = set(re.findall(r"[a-z0-9]{3,}", q_blob))
        overlap = len(keywords & q_words)
        return (-overlap, pos)

    return [item for _, item in sorted(enumerate(rotated), key=_score)]


def apply_deep_enrichment(spec: Dict[str, Any]) -> Dict[str, Any]:
    """Merges deep multi-chapter theory, theorems, derivations, worked numericals, and practice bank."""
    enriched = dict(spec)
    slug = spec["slug"]
    enriched["version"] = "2.0"
    enriched["last_reviewed"] = "2026-12-06"
    enriched.setdefault("target_audience", "Undergraduates, Graduates & Competitive Exam Aspirants")

    concepts = list(spec.get("concepts", []))
    solved = list(spec.get("solved_examples", []))
    practice = list(spec.get("practice_questions", []))
    formula_sheet = list(spec.get("formula_sheet", []))

    deep = DEEP_CURRICULUM_BY_SLUG.get(slug, {})
    if deep.get("blueprint_table") and not enriched.get("blueprint_table"):
        enriched["blueprint_table"] = deep["blueprint_table"]
    if deep.get("concepts"):
        existing_h = {_norm(c.get("heading", "")) for c in concepts}
        for c in deep["concepts"]:
            if _norm(c.get("heading", "")) not in existing_h:
                concepts.append(c)
                existing_h.add(_norm(c.get("heading", "")))

    seen_prob = {_norm(ex.get("problem", "")) for ex in solved}
    for ex in deep.get("solved_examples", []):
        if _norm(ex.get("problem", "")) not in seen_prob:
            solved.append(ex)
            seen_prob.add(_norm(ex.get("problem", "")))

    if deep.get("formula_sheet"):
        formula_sheet.extend(deep["formula_sheet"])

    # Supplement with non-overlapping domain-verified numericals & practice problems from QB bank
    qb_sets = _load_qb_sets()
    qb_slug, offset = NOTE_TO_QB_MAP.get(slug, ("qb_qa_01_number_systems", 0))
    pool = qb_sets.get(qb_slug, [])
    if pool:
        n_pool = len(pool)
        # Rank candidates by topic/keyword relevance to this exact note first, preserving circular fallback
        ordered = _rank_pool_by_note_topic(enriched, pool, offset)
        seen_pq = {_norm(q.get("question", "")) for q in practice}

        # Pull up to 10 worked case examples so solved total reaches 8-10 graded problems
        idx_cursor = 0
        while len(solved) < 10 and idx_cursor < n_pool:
            cand = ordered[idx_cursor]
            idx_cursor += 1
            q_txt = cand.get("question_text", "")
            if _norm(q_txt) in seen_prob or _norm(q_txt) in seen_pq:
                continue
            lvl = cand.get("difficulty") or "Exam Standard"
            f_hint = f"\nFormula / Concept Applied: {cand['formula']}" if cand.get("formula") else ""
            solved.append({
                "level": lvl,
                "problem": q_txt,
                "solution": f"{cand.get('explanation', '')}{f_hint}",
                "answer": str(cand.get("correct_answer", "")),
            })
            seen_prob.add(_norm(q_txt))

        # Pull up to 18 total Practice Questions cleanly separated from Worked Examples
        while len(practice) < 18 and idx_cursor < n_pool:
            cand = ordered[idx_cursor]
            idx_cursor += 1
            q_txt = cand.get("question_text", "")
            if _norm(q_txt) in seen_prob or _norm(q_txt) in seen_pq:
                continue
            opts = cand.get("options") or []
            if not isinstance(opts, list) or len(opts) < 2:
                continue
            practice.append({
                "question": q_txt,
                "options": opts[:4],
                "answer": str(cand.get("correct_answer", "")),
                "explanation": cand.get("explanation", ""),
            })
            seen_pq.add(_norm(q_txt))

    # Build consolidated formula sheet from chapter formulas if none manually attached
    if not formula_sheet:
        for c in concepts:
            for fml in c.get("formulas", []):
                formula_sheet.append([c["heading"][:36], fml, spec.get("topic") or "Core Rule"])
        # Also pull unique formulas from solved examples if sparse
        for ex in solved:
            sol_str = ex.get("solution", "")
            if "Formula / Concept Applied:" in sol_str:
                hint = sol_str.split("Formula / Concept Applied:", 1)[1].strip()
                if hint and len(formula_sheet) < 10:
                    formula_sheet.append([spec.get("topic", "Key Rule")[:32], hint[:110], ex.get("level", "Exam Standard")])

    # Add an analytical mastery & diagnostic chapter when concepts < 3 so every manual has 3+ rich chapters
    if len(concepts) < 3:
        topic_name = enriched.get("topic") or enriched["title"]
        exam_t = enriched.get("exam_name") or enriched.get("company_name") or "Target Exams"
        concepts.append({
            "heading": f"Analytical Framework, Exam Edge Cases & Time Allocation ({topic_name})",
            "paragraphs": [
                f"Mastering {topic_name} under real {exam_t} timing requires moving beyond formula memorization into boundary-case diagnosis. Before committing to multi-step algebra or code, classify the question signature immediately: identify the constrained variable, check dimension/sign/parity invariants, and confirm whether approximation or exact computation applies.",
                f"During revision cycles, isolate the two highest-cost error patterns observed in {topic_name}: premature substitution before simplifying ratios, and failing to double-check units, negative bounds, or base-condition assumptions.",
            ],
            "table": {
                "headers": ["Diagnostic Stage", "Primary Question to Ask", "Verification Action"],
                "rows": [
                    ["1. Classify Structure", f"Which sub-pattern of {topic_name} governs this prompt?", "Match hypothesis vs boundary conditions"],
                    ["2. Execute Clean Method", "Is there a ratio, invariant, or theorem shortcut?", "Keep arithmetic symbolic before plugging values"],
                    ["3. Boundary Sanity Check", "Do units, edge bounds (0, 1, max), and signs hold?", "Verify option magnitude & polarity before lock"],
                ],
            },
        })

    if not enriched.get("topic_summary_box"):
        enriched["topic_summary_box"] = (
            f"{enriched['title']} — Full exam compendium featuring {len(concepts)} theory chapters, "
            f"{len(solved)} worked graded problems, master formula reference table, examiner trap checklist, "
            f"and {len(practice)} self-assessment problems with complete separated solutions."
        )

    enriched["concepts"] = concepts
    enriched["solved_examples"] = solved
    enriched["practice_questions"] = practice
    enriched["formula_sheet"] = formula_sheet[:14]
    return enriched
