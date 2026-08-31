"""
Medical Diagnosis Inference Engine
===================================
Experiment 2 — Develop a program for knowledge resolution to see
instantiated decision-making in the chosen problem area (Experiment 1).

This program takes the static knowledge base built in Experiment 1
(knowledge_base.py) and adds the missing piece: REASONING.

How it works:
  1. Take a set of symptoms reported by the patient (input).
  2. For every rule in the knowledge base, check how many of that
     rule's key_symptoms and common_symptoms are present.
  3. If the rule's min_key_matches threshold is satisfied, the
     disease becomes a CANDIDATE diagnosis.
  4. Each candidate gets a computed match_score, combining:
       - how many key symptoms matched (strong evidence)
       - how many common symptoms matched (supporting evidence)
       - the rule's base confidence_weight (severity-based prior)
  5. Candidates are ranked by match_score -> this ranking/tie-breaking
     step is the "resolution" part of knowledge resolution: deciding
     between multiple diseases that could explain the same symptoms.
  6. The top diagnosis (and any close alternatives) is printed with
     an explanation of WHY it was chosen (which symptoms matched).

Run:
    python inference_engine.py
Then type symptoms separated by commas when prompted, e.g.:
    fever, chills, night_sweats
"""

from knowledge_base import SYMPTOMS, DISEASES, RULES


# ---------------------------------------------------------------------
# CORE INFERENCE LOGIC
# ---------------------------------------------------------------------
def evaluate_rule(rule, reported_symptoms):
    """
    Check a single rule against the reported symptoms.
    Returns a result dict if the rule fires (min_key_matches met),
    otherwise returns None.
    """
    key_matched = [s for s in rule["if_key_symptoms"] if s in reported_symptoms]
    common_matched = [s for s in rule["if_common_symptoms"] if s in reported_symptoms]

    if len(key_matched) < rule["min_key_matches"]:
        return None  # rule does not fire — not enough key evidence

    # --- match_score: this is the resolution / decision heuristic ---
    # Key symptom matches are weighted more heavily than common ones,
    # then scaled by the rule's base confidence (severity prior).
    key_ratio = len(key_matched) / len(rule["if_key_symptoms"])
    common_ratio = (
        len(common_matched) / len(rule["if_common_symptoms"])
        if rule["if_common_symptoms"] else 0
    )
    raw_score = (0.7 * key_ratio) + (0.3 * common_ratio)
    match_score = round(raw_score * rule["confidence_weight"], 3)

    return {
        "rule_id": rule["rule_id"],
        "disease": rule["then_diagnosis"],
        "disease_id": rule["disease"],
        "key_matched": key_matched,
        "common_matched": common_matched,
        "match_score": match_score,
    }


def diagnose(reported_symptoms):
    """
    Run every rule against the reported symptoms and return
    a ranked list of candidate diagnoses (highest match_score first).
    """
    reported_symptoms = set(reported_symptoms)
    candidates = []

    for rule in RULES:
        result = evaluate_rule(rule, reported_symptoms)
        if result:
            candidates.append(result)

    candidates.sort(key=lambda c: c["match_score"], reverse=True)
    return candidates


# ---------------------------------------------------------------------
# EXPLANATION / OUTPUT
# ---------------------------------------------------------------------
def explain(candidates, reported_symptoms):
    if not candidates:
        print("\nNo matching diagnosis found in the knowledge base.")
        print("Reported symptoms:", ", ".join(sorted(reported_symptoms)))
        print("Try reporting more symptoms, or check spelling against the")
        print("symptom list (see knowledge_base.SYMPTOMS).")
        return

    print("\n" + "=" * 60)
    print("DIAGNOSTIC REASONING TRACE")
    print("=" * 60)
    print(f"Reported symptoms: {', '.join(sorted(reported_symptoms))}\n")

    for rank, c in enumerate(candidates, start=1):
        disease_info = DISEASES[c["disease_id"]]
        print(f"[{rank}] {c['disease']}  (rule {c['rule_id']}, "
              f"match_score={c['match_score']})")
        print(f"    Key symptoms matched   : {c['key_matched']}")
        print(f"    Common symptoms matched: {c['common_matched']}")
        print(f"    Severity   : {disease_info['severity']}")
        print(f"    Advice     : {disease_info['recommendation']}")
        print()

    top = candidates[0]
    print("-" * 60)
    print(f"FINAL DIAGNOSIS: {top['disease']}  "
          f"(confidence score: {top['match_score']})")

    # Flag close alternatives to show the "resolution" step explicitly
    close_alternatives = [
        c["disease"] for c in candidates[1:]
        if top["match_score"] - c["match_score"] <= 0.1
    ]
    if close_alternatives:
        print(f"Note: close alternative diagnoses to also consider: "
              f"{', '.join(close_alternatives)}")
    print("-" * 60)


# ---------------------------------------------------------------------
# DEMO CASES (used if the user just presses Enter without typing input)
# ---------------------------------------------------------------------
DEMO_CASES = {
    "1": ["fever", "chills", "night_sweats", "headache"],
    "2": ["runny_nose", "sneezing", "sore_throat", "cough"],
    "3": ["severe_headache", "sensitivity_to_light", "nausea", "blurred_vision"],
    "4": ["excessive_thirst", "frequent_urination", "increased_hunger", "fatigue"],
}


def run_demo():
    print("\nRunning built-in demo cases (no input given):\n")
    for case_id, symptoms in DEMO_CASES.items():
        print(f"\n### DEMO CASE {case_id} ###")
        candidates = diagnose(symptoms)
        explain(candidates, symptoms)


# ---------------------------------------------------------------------
# MAIN / CLI
# ---------------------------------------------------------------------
def main():
    print("=" * 60)
    print("MEDICAL DIAGNOSIS INFERENCE ENGINE (Experiment 2)")
    print("=" * 60)
    print(f"Knowledge base loaded: {len(SYMPTOMS)} symptoms, "
          f"{len(DISEASES)} diseases, {len(RULES)} rules.\n")
    print("Enter symptoms separated by commas (use underscore_case,")
    print("e.g. fever, chills, night_sweats).")
    print("Press Enter with no input to run built-in demo cases instead.")

    user_input = input("\nYour symptoms: ").strip()

    if not user_input:
        run_demo()
        return

    reported = [s.strip().lower().replace(" ", "_") for s in user_input.split(",")]
    reported = [s for s in reported if s]

    unknown = [s for s in reported if s not in SYMPTOMS]
    if unknown:
        print(f"\nWarning: these symptoms are not in the knowledge base "
              f"and will be ignored: {unknown}")
        reported = [s for s in reported if s in SYMPTOMS]

    if not reported:
        print("No valid symptoms recognized. Exiting.")
        return

    candidates = diagnose(reported)
    explain(candidates, reported)


if __name__ == "__main__":
    main()
