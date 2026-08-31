# Process Flows

This document describes how the Medical Diagnosis Knowledge-Based System processes a case, end-to-end, from raw symptom input to a final explained diagnosis.

---

## 1. Knowledge Base Initialization

1. `knowledge_base.py` is loaded, defining three layers:
   - **Layer 1 — Symptoms:** 35 atomic symptom facts, each tagged with a category (general, respiratory, gastro, neuro, skin, musculoskeletal, metabolic, cardio).
   - **Layer 2 — Diseases:** 15 disease frames, each with `key_symptoms`, `common_symptoms`, `risk_factors`, `severity`, `description`, and `recommendation` slots.
   - **Layer 3 — Rules:** 15 production rules, auto-generated from the disease frames, each specifying a `min_key_matches` threshold and a `confidence_weight` derived from severity.
2. A sanity check (`kb_summary()`) prints the counts (35 symptoms, 15 diseases, 15 rules) and lists every rule in IF/THEN form.

---

## 2. Symptom Input

1. The user runs `inference_engine.py`.
2. The system prompts for symptoms, entered as a comma-separated list (e.g. `fever, chills, night_sweats`).
3. Input is normalized: lowercased, spaces converted to underscores, split into a set.
4. Any symptom not present in the `SYMPTOMS` dictionary is flagged as **unknown** and discarded with a warning, so only recognized symptoms proceed.
5. If the user presses Enter with no input, the system falls back to **built-in demo cases** instead of live input.

---

## 3. Rule Evaluation (Forward Chaining)

1. Every one of the 15 rules is checked against the reported symptom set via `evaluate_rule()`.
2. For each rule:
   - `key_matched` = reported symptoms that overlap with the rule's `if_key_symptoms`.
   - The rule **fires** only if `len(key_matched) >= min_key_matches`; otherwise it returns `None` (not enough evidence).
3. This is a **data-driven** approach — reasoning starts from the known facts (symptoms) and moves forward to conclusions, rather than starting from a guessed diagnosis and working backward.

---

## 4. Scoring (Conflict Resolution)

For every rule that fires, a `match_score` is computed:

1. `key_ratio` = proportion of the disease's key symptoms that were matched.
2. `common_ratio` = proportion of common/supporting symptoms matched.
3. `raw_score = (0.7 × key_ratio) + (0.3 × common_ratio)` — key symptoms are weighted more heavily since they're stronger evidence.
4. `match_score = raw_score × confidence_weight` (the rule's severity-derived base confidence).
5. All firing rules become **candidates**, each carrying its disease, matched symptoms, and score.

---

## 5. Ranking and Diagnosis

1. `diagnose()` collects all candidates and sorts them by `match_score`, highest first.
2. The top-ranked candidate becomes the **final diagnosis**.
3. Any other candidate within **0.1** of the top score is flagged as a **close alternative** — mirroring a real differential diagnosis rather than committing to a single answer blindly.

---

## 6. Explanation Output

1. `explain()` prints a full **diagnostic reasoning trace**: for every candidate, which key and common symptoms matched, the disease's severity, and its recommendation.
2. The final diagnosis and confidence score are printed, along with any close alternatives.
3. If no rule fires at all, the system reports that no matching diagnosis was found and suggests reporting more symptoms or checking spelling against the known symptom list.

---

## 7. Demo Mode

1. If the user provides no input, `run_demo()` runs a set of pre-defined built-in cases (e.g., `fever, chills, night_sweats, headache` or `runny_nose, sneezing, sore_throat, cough`).
2. Each demo case is passed through the same `diagnose()` → `explain()` pipeline as live input, useful for testing and demonstration without needing manual entry.
